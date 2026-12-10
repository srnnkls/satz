# Design: sq-transform

---

## Problem

| Metric | Current | Target |
|--------|---------|--------|
| Text an edit can insert | Template over trimmed node text, attributes, variables, params; five filters | Also a node's verbatim source, arithmetic, a group's items joined |
| Generated documents (TOC, index, extracted sections) | Not expressible | One query: `join` into a value, edited in place or printed with `--raw` |
| Grouped queries with edits | Rejected (`query/read.rs:231`) | Accepted |
| Moving or copying a node | Not expressible | `(delete @a)` plus `(insert-after @b "{@a.source}")` |
| File text at write time | Re-read from disk (`satz-cli/src/edits.rs:27`); spans from the parsed text applied to whatever is there now | The source the query read; a changed file refuses the whole write |

sq finds and relates structure, but stops short of producing text: a template sees a node's trimmed text and attributes, never its markup, and can't compute. A grouped query can't edit, so a table of contents or an index has no way into a document. mq covers that ground with a general-purpose language; sq gains it here without giving up termination (INV-1).

The tree drops each file's text after parsing. The frontend builds every origin from the file name alone (`markdown/parse.rs`, `plain.rs`), shifting positions past frontmatter, and the CLI re-reads the file to apply edits. The `markdown::Document` editor keeps a private body `Source` (`markdown/document.rs:22`) whose spans are relative to the body, a second coordinate system beside the frontend's file offsets.

---

## Alternatives

### Sources beside the tree

Callers register each file's text on the tree after parsing (`Tree::with_source`), or the CLI resolves span references when it reads files to apply edits.

Rejected: both separate a node from the text its position indexes. A tree can then exist without its sources, every reader of `.source` needs a `NoSource` error, and embedders must remember a second call. Resolving at apply time also confines sources to edits: `--raw`, lint messages and `join` render inside the library, which reads no files (INV-3).

### Body-relative document sources

`markdown::Document` keeps its body `Source` and body-relative spans; only the frontend's tree holds file sources.

Rejected: one `Origin` type would carry two kinds of position, and which one depends on who built it. rustc and swc keep one `SourceFile` per file and resolve every span through it; a sub-view is a range of that file, and generated code gets a source file of its own.

### Per-file recheck

Compare each file with its source again just before its rename, stopping on a mismatch.

Rejected: no check closes the window between comparison and rename without locking, and a stop midway leaves the batch partly written. Comparable tools take the preflight shape: LSP applies a workspace edit only when every document still has its expected version, editors compare a file's disk state before saving, sed -i writes through a temporary file, and cargo fix only refuses a dirty working tree.

### A printer form or flag

An `(emit "template")` form ending a query, or a `--format TEMPLATE` CLI flag, prints one rendered line per row.

Rejected: a printer produces output, not a value. Its text cannot feed an edit, a lint message or another module's rule, so a TOC still cannot land in its document. The flag also lives outside the language, where modules cannot reuse it.

### Construct trees

A `(construct …)` form builds Markdown nodes from rows, as SPARQL CONSTRUCT builds a graph and XSLT a document; satz renders the result.

Rejected: satz has no renderer and its nodes are read-only views of parsed text. Building both is larger than the rest of this scope, and text templates already express every recipe below.

### Join over rows

SQL's `string_agg(expr, sep)` and SPARQL's `GROUP_CONCAT(expr; separator=…)` evaluate an expression once per row of the group.

Rejected: sq rows multiply with every optional or repeated match, so a section holding three links appears in three rows and a per-row join repeats its line three times. sq's own aggregates already answer this: `count @c` counts distinct nodes, `count ?x` distinct values. `join` takes the same inputs. A template that read any row variable would then depend on which of an item's rows came first, so it reads only what the item determines.

### Arithmetic filters

`{?l|add:1}`, `{?w|div:2}` as further filters.

Rejected: sq already has arithmetic `(+ ?l 1)` with a reader, checks and evaluation (`query/pattern.rs:280`). A filter grammar would duplicate it with weaker checks.

### Selected: generated text is a value, sources travel with origins

Sources:

1. `tree::Source { name, text }` is immutable and shared. The CLI decodes a file into one `Arc<Source>`; `Frontend::parse` takes it, and every origin a frontend or `markdown::Document` builds holds it. A document body is an offset into the file's source, not a second text.
2. `Origin::new` and `with_position` check that the span lies in the source on character boundaries, so a positioned origin always indexes its own text. `NodeRef::source()` slices that span, the same span edits replace, and cannot fail.
3. A generated document (`Document::new`, `empty_document`, unwrapping a directive) holds a source of its own; items it copies from a parsed file keep that file's source. Nodes no file holds take an empty source.
4. `Change` carries the `Arc<Source>`. `edit::plan` rejects two texts under one name, drops changes that replace bytes with the same bytes, and rewrites each source without the tree or the disk. The CLI compares every planned file's disk bytes with its source before writing any, then writes each through a temporary file and a rename.

Pipeline: read and decode (CLI) → `Arc<Source>` → parse (frontend) → corpus → run → changes → plan (pure) → preflight, then write (CLI). Cross-file joins hold the whole corpus in memory already. Container nodes copy their source span into `node.text` (`markdown/builder.rs:823`), so the trees hold each byte once per nesting level; one shared source per file adds at most one more copy.

Generation:

1. Placeholders accept sq arithmetic, read and checked by the sq reader in edit templates and lint messages.
2. `(join input ["template"] ["separator"] @out)` is an aggregate with `count`'s inputs. Items are distinct nodes in document order, or distinct values in first-seen order. The template defaults to the item: `{@c.source}` for a node, the value for a variable. It may read the item's keys, the variables every pattern capturing the item, in every alternative, binds through the same key, group keys and params; its variables count as uses. The separator defaults to `"\n"`. The output is text and never parses as a number.
3. Edits may follow `(group …)`. Each renders once per target node, reading group keys, aggregate outputs, params and its target.
4. `--raw @name` prints values and node sources verbatim.

Generated text is an ordinary value: it prints, lands in an edit, fills a lint message and sorts. Nothing iterates beyond rows and nodes, so every query still terminates.

Recipes:

```
; TOC: a :::toc block before the level-2 sections it lists; a second run changes nothing
(file
  (directive :name "toc") @m
  (section :level 2 :title ?t :id ?id) @s)
(group @m
  (join @s "- [{?t}](#{?id})" @toc))
(replace @m ":::toc\n{@toc}\n:::")

; move a section
(file
  (section :title "Deprecated") @old
  (section :title "Appendix") @end)
(delete @old)
(insert-after @end "\n\n{@old.source}")

; extract a section verbatim
satz query '(section :title "Install") @s' --raw @s

; every distinct link URL, one per line
satz query '(link :url ?u) (group (join ?u @urls))' --raw @urls

; an index line per file: ?f is a group key, ?t an attribute of the item
satz query '(file :path ?f (heading :level 1 :text ?t) @h)
            (group ?f (join @h "- [{?t}]({?f})" @line))' --raw @line
```

---

## Complexity

| Dimension | Before | After | Delta |
|-----------|--------|-------|-------|
| Origin | File name, position | Shared source, checked position | One `Arc` per node, as the name was |
| Coordinate systems | File offsets in trees, body offsets in documents | File offsets everywhere | One fewer |
| Frontend and Document APIs | Take a file name and text | Take `&Arc<Source>` and a body offset | Breaking |
| sq trailing forms | `group` or edits | `group`, edits, or `group` then edits | One combination unblocked |
| Aggregates | 4 | 5 | `join` |
| Placeholder forms | `{@c[.key]}`, `{?v}`, `{$p}` | Also `{(op …)}`, key `source` | One form, one key |
| CLI output modes | listing, `--text`, `--json`, `--count` | Also `--raw @name` | One flag |
| Memory | Trees, node texts | Plus one text per file | At most one more copy of the corpus |

---

## Verification

### Test Cases

| Test | Validates | Expected |
|------|-----------|----------|
| No unbounded loop in template, join or plan code | INV-1 | Evaluation bounded by rows and nodes |
| Markdown handling stays in `markdown/` and `plain.rs` | INV-2 | Review clean |
| `rg -n 'std::fs' crates/satz/src` | INV-3 | No new call sites |
| Overlapping edits, and a stale file, across two files | INV-4 | Exit 2, neither file written |
| Parity suite | INV-5 | Unchanged |
| Rejected forms of TR-3 | INV-6 | `ReadError` with caret and hint |
| `(replace @a "{@a.source}")` | FR-1, FR-8 | No diff, no write |
| TOC recipe run twice | FR-3, FR-4, FR-8 | Second run: no diff |
| A section with three links joined by `@s` | AD-9 | One line for the section |
| Position splitting `é` | AD-13 | `OriginError` |

---

## Design Notes

- `{@c.source}` and `(replace @c …)` share one span, so a node's source and its edit target cannot drift; the whole-block spans of `4c882de` (markers, setext underlines) apply to both. `(delete @c)` widens past that span to the line break, so a move inserts its own line breaks.
- The stale guard compares disk bytes with the source text; a file decoded lossily never matches, so writes to it refuse rather than replace invalid bytes.
- Expression placeholders format integral results without a fraction, as `Value::Number` prints today.
