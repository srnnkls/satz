# satz query

`satz query PATTERN` prints one row per match on stdout. Errors go to stderr with exit status 2; a run that matches nothing is still clean (FR-7, AC-17).

Only the config written into this file's working directory is read.

```scrut
$ export HOME="$PWD/home" XDG_CONFIG_HOME="$PWD/config" XDG_CACHE_HOME="$PWD/cache"
```

```scrut
$ mkdir -p docs .drafts && cat > docs/a.md <<'EOF'
> # Alpha
>
> ## Usage
>
> Run the gate.
>
> ## Usage
>
> Run it again.
> EOF
```

```scrut
$ cat > docs/b.md <<'EOF'
> # Beta
>
> Short.
> EOF
```

```scrut
$ printf '# Draft\n' > .drafts/c.md && printf 'first note\n\nsecond note\n' > notes.txt
```

## Files

Without `--path`, the current directory is walked: Markdown files in path order, hidden directories skipped, and `notes.txt` left out since no frontend claims `txt`.

```scrut
$ satz query '(file) @f'
@f  docs/a.md  file
@f  docs/b.md  file
```

A file named with `--path` that no frontend claims reads as plain text.

```scrut
$ satz query --path notes.txt '(paragraph) @p'
@p  notes.txt  L1  paragraph  first note
@p  notes.txt  L3  paragraph  second note
```

Overlapping paths read each file once, in either order.

```scrut
$ satz query --path docs --path docs/a.md '(file) @f'
@f  docs/a.md  file
@f  docs/b.md  file
```

```scrut
$ satz query --path docs/a.md --path docs '(file) @f'
@f  docs/a.md  file
@f  docs/b.md  file
```

A file that cannot be read is left out and reported on stderr; the query still runs.

```scrut
$ chmod 000 docs/b.md && satz query --path docs '(file) @f' 2>&1 >/dev/null; chmod 644 docs/b.md
satz: docs/b.md: omitted: permission denied
```

```scrut
$ chmod 000 docs/b.md && satz query --path docs '(file) @f' 2>/dev/null; chmod 644 docs/b.md
@f  docs/a.md  file
```

A missing path is an error.

```scrut
$ satz query --path missing '(file) @f' 2>&1
satz: missing: no such file or directory
[2]
```

## Output

The listing shows each capture's address, lines, type and first line.

```scrut
$ satz query '(heading :level 2) @h'
@h  docs/a.md#usage  L3  heading  Usage
@h  docs/a.md#usage-1  L7  heading  Usage
```

`--text` prints each node's whole text after its line.

```scrut
$ satz query --path docs/b.md '(paragraph) @p' --text
@p  docs/b.md#beta  L3  paragraph  Short.
Short.

```

`--count` prints the number of rows.

```scrut
$ satz query '(heading) @h' --count
4
```

`--limit` keeps the first rows and says on stderr how many it left out.

```scrut
$ satz query '(heading) @h' --limit 1 2>&1
@h  docs/a.md#alpha  L1  heading  Alpha
satz: 1 of 4 rows shown
```

`--sort` orders rows by a variable or capture, descending with a leading `-`; the listing shows the sort variable.

```scrut
$ satz query '(heading :level ?l) @h' --sort '-?l' --limit 2 2>/dev/null
?l=2
@h  docs/a.md#usage  L3  heading  Usage

?l=2
@h  docs/a.md#usage-1  L7  heading  Usage
```

`--json` prints rows as objects keyed by capture, with variables as `?name`.

```scrut
$ satz query --path docs/b.md '(heading :level ?l) @h' --sort ?l --json
[
  {
    "?l": "1",
    "h": {
      "address": "docs/b.md#beta",
      "attrs": {
        "level": "1"
      },
      "lines": [
        1,
        1
      ],
      "text": "Beta",
      "type": "heading"
    }
  }
]
```

A query without matches prints an empty JSON array, or nothing in a listing, and exits cleanly.

```scrut
$ satz query '(table) @t' --json
[]
```

```scrut
$ satz query '(table) @t' 2>&1
satz: no matches
```

The output flags exclude each other.

```scrut
$ satz query '(heading) @h' --json --count 2>/dev/null
[2]
```

## Errors

A query the reader rejects is explained on stderr, pointing at the offset, with exit status 2 and nothing on stdout.

```scrut
$ satz query '(headng) @h' 2>&1 >/dev/null
satz: unknown type "headng"
  (headng) @h
   ^
  did you mean heading?
[2]
```

```scrut
$ satz query '(headng) @h' 2>/dev/null
[2]
```

`satz query` registers no unit, so a relation does not read.

```scrut
$ satz query '(link (to (section) @t)) @l' 2>&1
satz: (to ...) relates units, and the schema has none
  (link (to (section) @t)) @l
         ^
  register a unit in the schema, or match links with (link :url ...)
[2]
```

`(similar …)` needs a model from `--model` or `[lint.semantic] model_path`.

```scrut
$ satz query '(paragraph :text ?t) @a (paragraph :text (similar ?t 0.5 @s)) @b' 2>&1
satz: (similar …) needs a semantic model; pass --model or set [lint.semantic] model_path
[2]
```

An unknown flag is a usage error.

```scrut
$ satz query '(file) @f' --colour 2>/dev/null
[2]
```

## Ignored files

Inside a Git repository, a walk skips what Git ignores; `node_modules` and `vendor` are skipped everywhere.

```scrut
$ mkdir -p vendor && printf '# Vendored\n' > vendor/v.md && git init -q && printf 'docs/b.md\n' > .gitignore && satz query '(file) @f'
@f  docs/a.md  file
```

## Edits

`--write` writes nothing when any file's edits overlap: here `edits/a.md` has one heading, and `edits/b.md` two that each replace the other.

```scrut
$ mkdir edits && printf '# One\n' > edits/a.md && printf '# Two\n\n# Three\n' > edits/b.md
```

```scrut
$ satz query --path edits '(file :path ?p (heading) @h) (file :path ?p (heading :text ?u) @g) (replace @h "# X {?u}")' --write 2>&1
satz: edits/b.md: * overlap (glob)
[2]
```

```scrut
$ cat edits/a.md
# One
```

A `times` count too large to repeat is an error.

```scrut
$ printf '# 18446744073709551615\n' > count.md && satz query --path count.md '(heading :text ?v) @h (replace @h "{?v|times:##}")' 2>/dev/null
[2]
```

A change that replaces bytes with the same bytes is dropped: the diff and `--write` leave out `same/a.md`, whose heading already reads `# One`.

```scrut
$ mkdir same && printf '# One\n' > same/a.md && printf '# Two\n' > same/b.md
```

```scrut
$ satz query --path same '(heading) @h (replace @h "# One")'
--- same/b.md
+++ same/b.md
@@ -1,1 +1,1 @@
-# Two
+# One
```

```scrut
$ satz query --path same '(heading) @h (replace @h "# One")' --write
edited same/b.md
```

A second run changes no byte, so it writes no file.

```scrut
$ satz query --path same '(heading) @h (replace @h "# One")' --write 2>&1
satz: no edits
```

`--write` compares every edited file with the text the query read before writing any. Reading the pipe `stale/hold.md` waits until `stale/b.md` is rewritten behind satz's back, after satz read it: the run fails naming `stale/b.md`, and neither file takes the edit.

```scrut
$ mkdir stale && printf '# One\n' > stale/a.md && printf '# Two\n' > stale/b.md && mkfifo stale/hold.md
```

```scrut
$ (exec 3>stale/hold.md; printf '# Changed\n' > stale/b.md; printf 'hold\n' >&3) >/dev/null 2>&1 & hold=$!; satz query --path stale/a.md --path stale/b.md --path stale/hold.md '(heading) @h (replace @h "# X")' --write 2>&1; code=$?; kill "$hold" 2>/dev/null; wait "$hold"; (exit "$code")
satz: *stale/b.md* (glob)
[2]
```

```scrut
$ cat stale/a.md stale/b.md
# One
# Changed
```

## Raw output

`--raw @name` prints the source of each node of a node capture verbatim, each followed by a line break: here the `Install` section, markers and list included.

```scrut
$ mkdir raw && printf '# Guide\n\n## Install\n\nRun `make`.\n\n- one\n- two\n\n## Usage\n\nUse it.\n' > raw/a.md
```

```scrut
$ satz query --path raw/a.md '(section :title "Install") @s' --raw @s
## Install

Run `make`.

- one
- two
```

`--raw` names a capture of the query.

```scrut
$ satz query --path raw/a.md '(section :title "Install") @s' --raw @x 2>&1
satz: *@x* (glob)
* (glob*)
[2]
```

A query with edits prints their diff, so it takes no `--raw`.

```scrut
$ satz query --path raw/a.md '(heading) @h (replace @h "# X")' --raw @h 2>&1
satz: *--raw* (glob)
* (glob*)
[2]
```

## Recipes

The recipes of the docs run over `recipes/`.

```scrut
$ mkdir recipes && printf '# Guide\n\n:::toc\n:::\n\n## Install\n\nRun [it](https://a.example).\n\n## Deprecated\n\nSee [a](https://a.example) and [b](https://b.example).\n\n## Appendix\n\nMore.\n' > recipes/guide.md && printf '# Notes\n\nSee [b](https://b.example).\n' > recipes/notes.md
```

A grouped edit fills the `:::toc` block with the level-2 sections after it, in document order (AC-4).

```scrut
$ satz query --path recipes/guide.md '(file (directive :name "toc") @m (section :level 2 :title ?t :id ?id) @s) (group @m (join @s "- [{?t}](#{?id})" @toc)) (replace @m ":::toc\n{@toc}\n:::")' --write
edited recipes/guide.md
```

```scrut
$ head -8 recipes/guide.md
# Guide

:::toc
- [Install](#install)
- [Deprecated](#deprecated)
- [Appendix](#appendix)
:::

```

A second run prints no diff and writes no file.

```scrut
$ satz query --path recipes/guide.md '(file (directive :name "toc") @m (section :level 2 :title ?t :id ?id) @s) (group @m (join @s "- [{?t}](#{?id})" @toc)) (replace @m ":::toc\n{@toc}\n:::")' 2>&1
satz: no edits
```

```scrut
$ satz query --path recipes/guide.md '(file (directive :name "toc") @m (section :level 2 :title ?t :id ?id) @s) (group @m (join @s "- [{?t}](#{?id})" @toc)) (replace @m ":::toc\n{@toc}\n:::")' --write 2>&1
satz: no edits
```

A move deletes a section and inserts its source after another.

```scrut
$ satz query --path recipes/guide.md '(file (section :title "Deprecated") @old (section :title "Appendix") @end) (delete @old) (insert-after @end "\n\n{@old.source}")' --write && cat recipes/guide.md
edited recipes/guide.md
# Guide

:::toc
- [Install](#install)
- [Deprecated](#deprecated)
- [Appendix](#appendix)
:::

## Install

Run [it](https://a.example).

## Appendix

More.

## Deprecated

See [a](https://a.example) and [b](https://b.example).
```

`--raw` extracts a section verbatim (AC-8).

```scrut
$ satz query --path recipes/guide.md '(section :title "Install") @s' --raw @s
## Install

Run [it](https://a.example).
```

Every distinct link URL, once, in the order it first appears: the TOC's anchors, then the two URLs that two links each point to.

```scrut
$ satz query --path recipes '(link :url ?u) (group (join ?u @urls))' --raw @urls
#install
#deprecated
#appendix
https://a.example
https://b.example
```

An index line per file: `?f` is a group key, `?t` an attribute of the item.

```scrut
$ satz query --path recipes '(file :path ?f (heading :level 1 :text ?t) @h) (group ?f (join @h "- [{?t}]({?f})" @line))' --raw @line
- [Guide](recipes/guide.md)
- [Notes](recipes/notes.md)
```

## Prose

A query naming a prose type or key reads prose trees: paragraphs hold their sentences, and emphasis and strong spans are nodes (AC-1, FR-17).

```scrut
$ mkdir -p prose && printf 'Run `go test ./...` first. Then e.g. check [v1.2](x.md) notes.\n\n**Recaps.** A closing summary repeats it.\n' > prose/a.md
```

```scrut
$ satz query --path prose '(paragraph (sentence) @s)' --text
@s  prose/a.md  L1  sentence  Run `go test ./...` first.
Run `go test ./...` first.

@s  prose/a.md  L1  sentence  Then e.g. check [v1.2](x.md) notes.
Then e.g. check [v1.2](x.md) notes.

@s  prose/a.md  L3  sentence  **Recaps.**
**Recaps.**

@s  prose/a.md  L3  sentence  A closing summary repeats it.
A closing summary repeats it.

```

`:prose` is what a reader reads, and `rate` counts nodes per 1,000 prose words of a group key: 4 sentences over 15 words, `e.g.` and `v1.2` two words each.

```scrut
$ satz query --path prose '(file (strong :lead "true" :prose ?p @p) @b) @f (group @f ?p (count @b @n))'
?p=Recaps.
@p  Recaps.
@b  1 node
@f  prose/a.md  file
@n  1
```

```scrut
$ satz query --path prose '(file (sentence) @s) @f (group @f (rate @s @f @r))'
@s  4 nodes
@f  prose/a.md  file
@r  266.6666666666667
```

A structural query keeps the tree without prose.

```scrut
$ satz query --path prose '(paragraph > (link)) @p'
@p  prose/a.md  L1  paragraph  Run `go test ./...` first. Then e.g. check [v1.2](x.md) notes.
```
