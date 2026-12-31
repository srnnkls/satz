# satz

*satz • sentence, proposition, typeset text*

> German *Satz* is a sentence, a proposition, and the setting of type: text
> given structure. satz reads that structure and what it says.

## About

satz queries and lints text as structure. A frontend parses a format into a
tree of nodes, sq patterns match that tree, and lint rules written in sq
report what they find. The core knows no markup: Markdown and plain text are
its first frontends.

satz is a Rust library and a CLI. [Henia](https://github.com/srnnkls/henia)
builds on it to lint agent skills.

## Install

```sh
curl --proto '=https' --tlsv1.2 -LsSf https://github.com/srnnkls/satz/releases/latest/download/satz-cli-installer.sh | sh
```

The installer fetches the `satz` binary for macOS or Linux from the latest
[release](https://github.com/srnnkls/satz/releases), with `sq`, short for
`satz query`. From source:

```sh
cargo install --locked --git https://github.com/srnnkls/satz satz-cli
```

The library is the `satz` crate in the same repository; depend on it by git tag:

```toml
satz = { git = "https://github.com/srnnkls/satz", tag = "v0.1.0" }
```

## Quickstart

````bash
cat > guide.md <<'EOF'
# Guide

## Install

```sh
cargo install satz-cli
```

## Install

Run `make release`.
EOF
````

Query the headings of level 2, and the code blocks by language:

```console
$ satz query '(heading :level 2) @h'
@h  guide.md#install  L3  heading  Install
@h  guide.md#install-1  L9  heading  Install
$ satz query '(code :inline false :lang ?l @lang) @c'
@lang  sh
@c  guide.md#install  L5-7  code  cargo install satz-cli
```

Lint the directory with the std rules:

```console
$ satz lint
guide.md:9:4: warning [duplicate-heading] heading repeated; first occurrence on line 3
```

Lint prose for the patterns LLMs overuse with the opt-in `std/prose` rules,
from a file or from stdin with `-`:

```console
$ printf 'This matters. The cache holds stale keys.\n' | satz lint - --enable std/prose
stdin.md:1:1: warning [salience-flag] the sentence declares its importance; state the consequence instead
```

Find passages that are hard to read with `std/clarity`, and the files that read
like unedited AI text with `slop`:

```console
$ printf 'It reads (row by row); it checks; it logs.\n' | satz lint - --enable std/clarity,slop
stdin.md:1:1: warning [packed-sentence] semicolons, colons, dashes and brackets hold this sentence together; make it several sentences or a list
```

## Documentation

- [satz query](docs/query.md): the sq language, its node types, prose trees,
  values, captures, grouping, edits and generated text, output and regular
  expressions.
- [satz lint](docs/lint.md): `satz.toml`, inline rules, rule modules and
  their layers, opt-in modules, stdin, similarity and JSON output.
- [Std rules](docs/rules.md): the rules satz ships, the prose rules among
  them.
- The library: `cargo doc -p satz --open --features prose` documents
  embedding satz, with frontends, prose trees, queries, lint plans and
  semantic models.

## Development

```sh
hk check --all          # rustfmt, Clippy, cargo tests, cargo deny, workflows, gens drift
mise run test           # every suite below
mise run test:cargo     # the Cargo workspace's tests
mise run test:cli       # the CLI contract, as scrut tests
mise run test:parity    # satz against the pinned henia, as scrut tests
```

## Status

0.1.0 is the first release. henia's Rust rewrite builds on it.
