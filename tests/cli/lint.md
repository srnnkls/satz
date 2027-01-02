# satz lint

`satz lint [PATH…]` runs satz's std rules and the inline rules of `satz.toml` over Markdown files and prints findings on stdout. Exit status 0 is clean, 1 is findings (errors, or warnings under `--strict`), and 2 is a usage or config error on stderr (FR-7, AC-6, AC-17).

Only the config written into this file's working directory is read.

```scrut
$ export HOME="$PWD/home" XDG_CONFIG_HOME="$PWD/config" XDG_CACHE_HOME="$PWD/cache"
```

```scrut
$ mkdir -p docs && cat > docs/guide.md <<'EOF'
> # Guide
>
> ## Usage
>
> Run the gate.
>
> ## Usage
>
> Run it once more.
> EOF
```

```scrut
$ cat > docs/quiet.md <<'EOF'
> ---
> satz.lint.disable: duplicate-heading
> ---
>
> # Quiet
>
> ## Notes
>
> One.
>
> ## Notes
>
> Two.
> EOF
```

## Findings

Without paths, the current directory is linted. A warning alone exits cleanly; `docs/quiet.md` names `duplicate-heading` under the default disable key `satz.lint.disable`, so it stays silent there.

```scrut
$ satz lint
docs/guide.md:7:4: warning [duplicate-heading] heading repeated; first occurrence on line 3
```

`--strict` fails on warnings too.

```scrut
$ satz lint docs --strict
docs/guide.md:7:4: warning [duplicate-heading] heading repeated; first occurrence on line 3
[1]
```

`--format json` writes each finding as an object.

```scrut
$ satz lint docs --format json
[
  {
    "path": "docs/guide.md",
    "line": 7,
    "column": 4,
    "severity": "warning",
    "rule": "duplicate-heading",
    "message": "heading repeated; first occurrence on line 3",
    "related": [
      {
        "path": "docs/guide.md",
        "line": 3,
        "column": 4
      }
    ]
  }
]
```

`--disable` silences a rule.

```scrut
$ satz lint docs --strict --disable duplicate-heading
```

## Config

`[lint]` in `satz.toml` disables rules, raises their severity and renames the per-file disable key.

```scrut
$ cat > satz.toml <<'EOF'
> [lint]
> disable = ["duplicate-heading"]
> EOF
```

```scrut
$ satz lint docs --strict
```

```scrut
$ cat > satz.toml <<'EOF'
> [lint.config.duplicate-heading]
> severity = "error"
> EOF
```

```scrut
$ satz lint docs
docs/guide.md:7:4: error [duplicate-heading] heading repeated; first occurrence on line 3
[1]
```

With another disable key, `docs/quiet.md` no longer silences the rule.

```scrut
$ cat > satz.toml <<'EOF'
> [lint]
> disable_key = "lint.off"
> EOF
```

```scrut
$ satz lint docs
docs/guide.md:7:4: warning [duplicate-heading] heading repeated; first occurrence on line 3
docs/quiet.md:11:4: warning [duplicate-heading] heading repeated; first occurrence on line 7
```

An unknown key, an unknown rule and semantic rules without a model are config errors.

```scrut
$ printf '[lint]\nstage = "source"\n' > satz.toml && satz lint docs 2>&1 | tail -1
unknown field `stage`, expected one of `rules`, `config`, `data`, `disable`, `enable`, `disable_key`, `semantic`, `opacity`
```

```scrut
$ printf '[lint]\nstage = "source"\n' > satz.toml && satz lint docs 2>/dev/null
[2]
```

```scrut
$ printf '[lint]\ndisable = ["duplicate-headings"]\n' > satz.toml && satz lint docs 2>&1
satz: no rule duplicate-headings; did you mean duplicate-heading?
[2]
```

```scrut
$ printf '[lint.semantic]\nenabled = true\n' > satz.toml && satz lint docs 2>&1
satz: semantic rules are enabled but no model_path is set
[2]
```

A relative `model_path` resolves against the config file's directory, after `$VAR` and `~/` expand; a path that names no directory is a config error.

```scrut
$ mkdir -p conf && printf '[lint.semantic]\nenabled = true\nmodel_path = "models/potion"\n' > conf/lint.toml && satz lint docs --config conf/lint.toml 2>&1
satz: semantic model conf/models/potion: no such directory
[2]
```

```scrut
$ printf '[lint.semantic]\nenabled = true\nmodel_path = "$HOME/models/potion"\n' > satz.toml && satz lint docs 2>&1 | sed "s#$HOME#HOME#"
satz: semantic model HOME/models/potion: no such directory
```

A rule on opaque phrases needs the model that marks them: switched on, named, and there.

```scrut
$ printf '[lint]\nenable = ["std/opacity"]\n' > satz.toml && satz lint docs 2>&1
satz: rule opaque-phrase reads what a model marks as opaque; enable [lint.opacity]
[2]
```

```scrut
$ printf '[lint]\nenable = ["std/opacity"]\n[lint.opacity]\nenabled = true\n' > satz.toml && satz lint docs 2>&1
satz: opaque phrases need a model that marks them; set [lint.opacity] model_path
[2]
```

```scrut
$ printf '[lint]\nenable = ["std/opacity"]\n[lint.opacity]\nenabled = true\nmodel_path = "models/opaque"\n' > satz.toml && satz lint docs 2>&1
satz: opacity model models/opaque: no such directory
[2]
```

An inline rule whose query does not read points into its query.

```scrut
$ printf '[[lint.rules]]\nid = "bad"\nquery = "(heading) @h (headng) @x"\nmessage = "m"\n' > satz.toml && satz lint docs 2>&1
satz: module "satz.toml", rule bad: unknown type "headng"
  (heading) @h (headng) @x
                ^
  did you mean heading?
[2]
```

A config file named with `--config` must exist.

```scrut
$ satz lint docs --config other.toml 2>&1
satz: other.toml: no such file or directory
[2]
```

## Examples

`satz lint test` runs every rule's examples.

```scrut
$ : > satz.toml && satz lint test
233 lint examples passed
```

## Module layers

Lint modules in the project's `.satz/lint` and the user's `$XDG_CONFIG_HOME/satz/lint` join the std modules; their rules run and their examples are tested.

```scrut
$ mkdir -p .satz/lint config/satz/lint && cat > .satz/lint/build.md <<'EOF'
> ## no-make
>
> ```sq
> (rule no-make :message "use the mise task, not {@c.text}" (code :inline true :matches /^make\b/) @c)
> ```
>
> ### Matches
>
> ```md
> Run `make release`.
> ```
> EOF
```

```scrut
$ cat > config/satz/lint/notes.md <<'EOF'
> ## no-todo
>
> ```tq
> (rule no-todo :message "resolve the TODO" (paragraph :matches /TODO/) @p)
> ```
>
> ### Passes
>
> ```md
> Done.
> ```
> EOF
```

```scrut
$ printf 'Run `make release`.\n\nTODO: tidy.\n' > docs/build.md && satz lint docs/build.md
docs/build.md:1:5: warning [no-make] use the mise task, not make release
docs/build.md:3:1: warning [no-todo] resolve the TODO
```

```scrut
$ satz lint test
235 lint examples passed
```

## Fixes

A rule's fix may replace a `:::toc` block with a `join` of the level-2 sections after it (AC-10).

```scrut
$ mkdir -p fix && printf '# Guide\n\n:::toc\n:::\n\n## Install\n\n## Usage\n' > fix/toc.md && cat > satz.toml <<'EOF'
> [[lint.rules]]
> id = "toc"
> query = '(file (directive :name "toc") @m (section :level 2 :title ?t :id ?id) @s) (group @m (join @s "- [{?t}](#{?id})" @toc)) (replace @m ":::toc\n{@toc}\n:::")'
> message = "table of contents"
> EOF
```

```scrut
$ satz lint fix/toc.md --fix 2>&1 && cat fix/toc.md
fix/toc.md:3:1: warning [toc] table of contents
edited fix/toc.md
# Guide

:::toc
- [Install](#install)
- [Usage](#usage)
:::

## Install

## Usage
```

A grouped fix with a constant message, located at the file, prints one finding and applies the edits of every row behind it: both level-1 headings get their count (AC-14).

```scrut
$ printf '# One\n\n```sh\nmake\n```\n\n# Two\n\nText.\n' > fix/count.md && cat > satz.toml <<'EOF'
> [[lint.rules]]
> id = "code-count"
> query = '(file (heading :level 1) @h (code :inline false)? @c) @f (group @h (count @c @n)) (insert-after @h "\n\n{@n} code blocks")'
> message = "headings lack a code count"
> at = "@f"
> EOF
```

````scrut
$ satz lint fix/count.md --fix 2>&1 && cat fix/count.md
fix/count.md:1:1: warning [code-count] headings lack a code count
edited fix/count.md
# One

1 code blocks

```sh
make
```

# Two

0 code blocks

Text.
````

## Opt-in modules

A module with `default: off` runs only when `--enable` or `[lint] enable` names it or one of its rules; `--disable` still wins (FR-12, FR-13, AC-13).

```scrut
$ rm satz.toml && mkdir -p optin && cat > .satz/lint/opt.md <<'EOF'
> ---
> default: off
> ---
>
> ## salience
>
> ```sq
> (rule salience :message "states its importance" (sentence :prose /^This (matters|is important)\b/) @s)
> ```
>
> ### Matches
>
> ```md
> This matters.
> ```
>
> ## shout
>
> ```sq
> (rule shout :message "shouts" (heading :text /^[A-Z ]+$/) @h)
> ```
> EOF
```

```scrut
$ printf '# LOUD\n\nThis matters.\n' > optin/a.md && satz lint optin
```

```scrut
$ satz lint optin --enable opt
optin/a.md:1:3: warning [shout] shouts
optin/a.md:3:1: warning [salience] states its importance
```

```scrut
$ satz lint optin --enable salience
optin/a.md:3:1: warning [salience] states its importance
```

```scrut
$ satz lint optin --enable opt --disable shout
optin/a.md:3:1: warning [salience] states its importance
```

```scrut
$ satz lint optin --enable salinece 2>&1
satz: no module or rule salinece; did you mean salience?
[2]
```

A profile is a module with a `lint` key. Its settings apply once it is enabled, below those of `satz.toml` and the command line; a folder name enables the rules of the modules in it, and no profile.

```scrut
$ mkdir -p .satz/lint/team && cat > .satz/lint/team/loud.md <<'EOF'
> ---
> lint:
>   enable: [shout]
>   config:
>     shout: {severity: error}
> ---
> EOF
```

```scrut
$ satz lint optin --enable team/loud
optin/a.md:1:3: error [shout] shouts
[1]
```

```scrut
$ satz lint optin --enable team/loud,opt --disable shout
optin/a.md:3:1: warning [salience] states its importance
```

```scrut
$ satz lint optin --enable team 2>&1
satz: no module or rule team; did you mean team/loud?
[2]
```

Two profiles that set one key differently are an error until `satz.toml` sets it.

```scrut
$ printf -- '---\nlint:\n  config:\n    shout: {severity: warning}\n---\n' > .satz/lint/team/calm.md && satz lint optin --enable team/loud,team/calm 2>&1
satz: profiles "team/calm" and "team/loud" set severity of rule shout differently; set it yourself in [lint.config.shout]
[2]
```

```scrut
$ rm -r .satz/lint/team
```

`satz lint test` runs the examples of default-off modules too, over prose trees where the rule reads prose (FR-14).

```scrut
$ satz lint test
236 lint examples passed
```

## Stdin

`-` lints stdin as one file, shown under `--stdin-path` (default `stdin.md`), which also picks its frontend (FR-16, AC-17).

```scrut
$ printf 'This matters.\n' | satz lint - --enable salience --stdin-path reply.md --strict
reply.md:1:1: warning [salience] states its importance
[1]
```

```scrut
$ printf 'This matters.\n' | satz lint - optin --enable salience
optin/a.md:3:1: warning [salience] states its importance
stdin.md:1:1: warning [salience] states its importance
```

```scrut
$ printf 'x\n' | satz lint - --fix 2>&1
satz: --fix writes files, and stdin is no file
[2]
```

```scrut
$ printf 'x\n' | satz lint - optin --stdin-path optin/a.md 2>&1
satz: --stdin-path optin/a.md names a file that is linted too
[2]
```

```scrut
$ satz lint optin --stdin-path reply.md 2>&1
satz: --stdin-path names stdin, which only - reads
[2]
```
