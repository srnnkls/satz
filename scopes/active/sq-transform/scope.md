---
created: 2026-12-02
status: active
issue_type: Feature
---

# sq-transform

## Goal

sq computes new text as values: a node's verbatim source, arithmetic in templates and a `join` aggregate over a group's distinct items.
Edits may follow `(group …)`, and `satz query --raw` prints values and node sources verbatim.
Every origin holds the source its position indexes, so edits plan against the text the query read and refuse a file that changed on disk since.

## Non-Goals

- Input formats beyond Markdown and plain text (HTML, CSV, JSON, YAML).
- Turing-complete constructs: loops, mutable bindings, user functions over text.
- A `(construct …)` form or a Markdown renderer that builds node trees.
- Creating new files from a query; generated text reaches a new file through `--raw` and the shell.
- Template filters beyond `lower`, `upper`, `capitalize`, `trim` and `times`.
- A dedicated `(move …)` form; a move is `(delete @a)` plus an insert of `{@a.source}`.
- An order for `join` other than document order.
- File locking; a save landing between the preflight comparison and the rename is overwritten.
- Deriving `node.text` from the shared source to save memory.
- LSP, REPL, formatter or other tooling.

## Invariants

Existing design this change MUST preserve. Changing one requires a scope update.

| ID | Invariant | Check |
|----|-----------|-------|
| INV-1 | Every query terminates: values come only from the tree, params and literals | Review: no construct in template, join or edit evaluation iterates beyond rows and nodes |
| INV-2 | The core knows no markup: format-specific parsing lives in frontends | Review: no Markdown handling outside `markdown/` and `plain.rs` |
| INV-3 | The `satz` crate reads the filesystem only through `Layer::read_dir` and model loading; only `satz-cli` writes | `rg -n 'std::fs' crates/satz/src` lists no new call sites |
| INV-4 | An edit plan writes nothing when any file's plan or preflight fails | `mise run cli` (tests/cli/query.md, tests/cli/lint.md) |
| INV-5 | Queries and rules without the new constructs print what they print today, positions and file names included; the one exception is `{@c.source}` on a node with a `source` attribute (AD-12) | `mise run parity` |
| INV-6 | The reader rejects malformed queries and rules at read time with offset, message and hint | `cargo test -p satz query::tests lint::tests` |

## Conventions

Every axis resolves to a provider rule, a decision stated here, or `n/a`. The exemplar is the existing code new code mirrors.

| Axis | Resolution | Exemplar |
|------|------------|----------|
| Data & types | loqui rust types (`henia show loqui.languages.rust.types`); model the domain in types (`henia show 'loqui#model-the-domain-in-types'`): an origin's position always indexes the source it holds (AD-13) | `crates/satz/src/tree/position.rs` |
| Errors | loqui rust errors (`henia show loqui.languages.rust.errors`); read-time faults are `ReadError` with offset and hint, run-time faults `RunError` variants, edit faults `EditError`, origin faults `OriginError` | `crates/satz/src/query/read.rs` |
| Effects | Matching, rendering and edit planning stay pure in `satz`; `satz-cli` reads, compares and writes files (INV-3) | `crates/satz-cli/src/edits.rs` |
| State | No global mutable state; a source is immutable and shared through `Arc` | `crates/satz/src/tree/position.rs` |
| Dependencies & boundaries | No new crates; parse at the boundary (`henia show 'loqui#parse-at-boundaries'`): the CLI decodes bytes into a `Source` once; public surface per API Contract | `crates/satz-cli/src/input.rs` |
| Naming | Single lowercase nouns as in the crate; sq forms are lowercase words (`join`); CLI flags are words (`--raw`) | `crates/satz/src/query/group.rs` |
| Config & tooling | loqui rust quality (`henia show loqui.languages.rust.quality`) through `mise run loqui:check` | `hk.pkl` |
| Testing | loqui rust testing (`henia show loqui.languages.rust.test`); library behavior in `query/tests.rs` and `lint/tests/`, CLI contract in scrut files (`henia show scrut`) | `tests/cli/query.md` |
| Prose & output | Docs keep the voice of `docs/query.md`: present tense, examples with `console` output | `docs/query.md` |

## Decisions

- AD-1: `Origin` holds an `Arc<Source>` (name and text) in place of the file name, as rustc's and swc's spans resolve through a shared `SourceFile`; rejected callers registering sources on the tree and resolving sources at apply time: both allow a tree without its text ([design](design.md#sources-beside-the-tree)).
- AD-2: One coordinate system: every position indexes the source its origin holds. Frontends and the Markdown `Document` API take the file's `&Arc<Source>`, a document body with its offset in it; a generated document holds a source of its own text, and an item copied from a parsed file keeps that file's source; rejected body-relative document sources: two meanings of one position ([design](design.md#body-relative-document-sources)).
- AD-3: Nodes no file holds (corpus root, data rows) take an empty source named as today; their `.source` is empty and edits skip them as nodes without a position.
- AD-4: `Change` carries its node's `Arc<Source>`; `edit::plan` rejects two texts for one name and drops changes that replace bytes with the same bytes; the CLI compares every planned file with its disk bytes before writing any, then writes each through a temporary file and a rename; rejected a recheck before each rename: it narrows the window to a partly written batch ([design](design.md#per-file-recheck)).
- AD-5: Generated text is the value of a `join` aggregate; rejected an `(emit …)` form and a `--format` flag: printers cannot feed edits, lint messages or modules ([design](design.md#a-printer-form-or-flag)).
- AD-6: Edit forms may follow `(group …)` and act on the grouped rows' node captures; rejected keeping the restriction: generated text could not land in a document.
- AD-7: Placeholders take sq arithmetic, `{(+ ?l 1)|times:#}`, read by the sq reader in edit templates and lint messages alike; rejected arithmetic filters such as `|add:1`: a second grammar for one operation.
- AD-8: `--raw @name` prints a value capture's values, or each node's source for a node capture, verbatim; rejected `(construct …)`: it needs a renderer and a writable node model ([design](design.md#construct-trees)).
- AD-9: `join` takes the inputs `count` takes; its items are distinct nodes in document order or distinct values in first-seen order; its template reads only what the item determines; its output is text, never parsed as a number ([design](design.md#join-over-rows)).
- AD-10: Sources stay in memory for the run; rejected streaming and lazy re-reads: cross-file joins hold the corpus already, and container nodes already copy their source slice into `node.text`.
- AD-11: An edit after `(group …)` renders its template once per target node; the template reads group keys, aggregate outputs, params and its target capture; rejected rendering from the group's first row: a collected capture's other nodes would take the first node's text.
- AD-12: `source` is a built-in placeholder key like `text`, `line`, `column` and `lines`, and shadows an attribute of that name; rejected a second spelling: built-in keys already shadow attributes.
- AD-13: `Origin::new` and `Origin::with_position` return `OriginError` for a span outside the source or off a character boundary, so `NodeRef::source` slices without failing.

## Context

### Key Files

| File | Lines | Role |
|------|-------|------|
| `crates/satz/src/tree/position.rs` | 1-185 | `Position`, `Origin`: file name and byte span |
| `crates/satz/src/markdown/parse.rs` | 55-340 | `Markdown::document`, `empty_document`; frontend origins with `Origin::named`, shifted past frontmatter |
| `crates/satz/src/markdown.rs` | 90-300 | Public `Expansion`, `Item`, `Document::new`, `Document::parse`, `unwrap_directive` |
| `crates/satz/src/markdown/document.rs` | 19-30, 470-482 | Private body `Source { file, text }`; `locate` |
| `crates/satz/src/markdown/frontmatter.rs` | 50-60 | `Frontmatter::parse(file, text)` |
| `crates/satz/src/markdown/render.rs` | 80-95 | `unwrap`: a generated document from `doc.file` |
| `crates/satz/src/markdown/testing.rs` | 1-15 | Test items with a nameless origin |
| `crates/satz/src/markdown/builder.rs` | 793-830 | Container node text copied from the source span |
| `crates/satz/src/plain.rs` | 18-40 | Plain-text frontend origins |
| `crates/satz/src/frontend.rs` | 18-33 | `Frontend` trait; test frontends below |
| `crates/satz/src/query/view.rs` | 30-48 | Data-table rows with a nameless origin |
| `crates/satz/src/lint.rs` | 651-680 | `Corpus` root origin and grafting |
| `crates/satz/src/lint/module.rs` | 38-50, 140-165, 250-290 | Rule message placeholders: params, printed variables, checks |
| `crates/satz/src/lint/load.rs` | 155-245 | Inline rules and direct parse calls |
| `crates/satz/src/lint/run.rs` | 60-80, 225-245 | Diagnostic deduplication by file, position, rule, message |
| `crates/satz/src/template.rs` | 1-254 | Placeholder parsing, filters, rendering |
| `crates/satz/src/query.rs` | 525-680, 805-826 | `Query`, `EditForm`, `Query::changes`, `Row::value` |
| `crates/satz/src/query/read.rs` | 200-320 | Trailing `(group …)` and edit forms, `check_edits` |
| `crates/satz/src/query/check.rs` | 360-410 | Variable use and binder checks |
| `crates/satz/src/query/group.rs` | 1-439 | Group keys, aggregates `count`, `sum`, `min`, `max` |
| `crates/satz/src/query/rows.rs` | 150-210 | Grouped rows: kept captures, dropped variables, numeric outputs |
| `crates/satz/src/query/pattern.rs` | 273-330 | `Operand`, `Expr` and its evaluation |
| `crates/satz/src/edit.rs` | 1-160 | `Action`, `Change`, `apply`, `diff` |
| `crates/satz/src/lib.rs` | all | Public doctests calling parse APIs |
| `crates/satz-cli/src/input.rs` | 100-115 | Reads bytes, decodes lossily, parses |
| `crates/satz-cli/src/edits.rs` | 1-41 | Re-reads files and writes or diffs edits |
| `crates/satz-cli/src/query.rs` | 22-120 | Query flags and output modes |
| `crates/satz-cli/src/lint.rs` | 100-175 | `--fix` writes rule fixes; direct parse calls |
| `docs/query.md`, `docs/lint.md` | Edits, Grouping, Output, Rule keys | User documentation |

### Constraints

- satz is 0.x; the `Origin`, `Frontend`, `Change`, `Document` and `Frontmatter` changes ship as a breaking release. Henia's Rust port consumes `Frontends`, `markdown::Document` and `Frontmatter` (henia `scopes/active/henia-rust/design.md:70-74`) and implements no frontend (`:99`).
- A file decoded lossily as UTF-8 holds the decoded text: `{@c.source}` and `--raw` return replacement characters where the bytes were invalid, and writes to it refuse.

## Requirements

### Functional Requirements

- FR-1: `{@c.source}` MUST render the bytes of the capture's node in its source: the span `(replace @c …)` replaces, or the whole text for a node without a position.
- FR-2: A placeholder MUST accept an arithmetic expression `(+|-|*|/ operand…)` over variables, params, numbers and nested expressions, followed by filters.
- FR-3: `(join input ["template"] ["separator"] @out)` in `(group …)` MUST render the template once per distinct item of the input and bind the joined text to the output capture.
- FR-4: A query MUST accept edit forms after `(group …)`, each rendering its template once per target node of a grouped row.
- FR-5: `satz query --raw @name` MUST print, per row, the values of a value capture or the source of each node of a node capture, each followed by a line break.
- FR-6: `satz query --write` and `satz lint --fix` MUST compare every edited file's disk bytes with its source before writing any, and write none when one differs.
- FR-7: Lint messages and fixes MUST accept `{@c.source}`, expressions and `join` outputs as query templates do.
- FR-8: Edit planning MUST drop a change whose text equals the bytes it replaces; a file left unchanged is neither diffed nor written.
- FR-9: `satz lint --fix` MUST apply the changes of every row behind a diagnostic, including rows whose diagnostics deduplicate into one.

### Technical Requirements

- TR-1: Every node of one file MUST share one `Arc<Source>`; `Origin::file()` and positions MUST report as today.
- TR-2: A `join` template MUST read only the item: for a node capture, its keys and the variables that every pattern capturing it, in every alternative, binds through the same key; for a variable or value capture, the value; plus group keys and params. Its variables count as uses.
- TR-3: The reader MUST reject: a `join` template reading anything else; `join` with a filter; an expression naming an unbound variable or an unknown operator; and in an edit after `(group …)`, a template reading a variable other than a group key or a capture other than its target, a key or an aggregate output. Edit templates and lint messages take the same checks.
- TR-4: The CLI MUST reject `--raw` naming no capture of the query, and `--raw` with `--json`, `--text`, `--count` or edits.
- TR-5: Rendering failures MUST be `RunError` variants; none panics.
- TR-6: `join` output MUST publish as text: `"1.10"` stays `1.10` in listings, JSON, `--raw` and edits.

## Acceptance Criteria

- [x] AC-1 (FR-1): Given a captured section and a captured target, when `(delete @s) (insert-after @t "{@s.source}")` runs, then the section's bytes, markers included, appear after the target and nowhere else.
- [x] AC-2 (FR-1, AD-3): Given a file node and a data-table row, when a template reads their `source`, then the file renders its whole text and the row renders empty.
- [x] AC-3 (FR-2): Given headings of levels 2 and 3, when `(replace @h "{(- ?l 1)|times:#} {?t}")` runs, then each heading loses one `#`.
- [x] AC-4 (FR-3, FR-4, FR-8): Given a file with a `:::toc` block before three level-2 sections, when the TOC query of design.md runs, then the block holds three link lines in document order, and a second run prints no diff and writes no file.
- [x] AC-5 (FR-3): Given a group with no members, when `join` runs, then its output is the empty text.
- [x] AC-6 (FR-3, AD-9, TR-6): Given links whose `:url` binds a variable, when `(group (join ?u @urls))` runs, then the output lists each distinct URL once, in first-seen order, as written.
- [x] AC-7 (FR-4): Given `(file (heading :level 1) @h (code :inline false)? @c) (group @h (count @c @n)) (insert-after @h "\n\n{@n} code blocks")`, when the query runs, then each level-1 heading gets one insertion with its file's count, 0 included.
- [x] AC-8 (FR-5): Given `(section :title "Install") @s`, when `satz query … --raw @s` runs, then stdout is the section's source verbatim followed by a line break.
- [x] AC-9 (FR-6): Given two edited files, one changed on disk after `satz` read it, when `--write` runs, then it fails naming that file and neither file changes.
- [x] AC-10 (FR-7): Given a lint rule whose fix replaces a `:::toc` block with a `join` output, when `satz lint --fix` runs, then the block holds the generated list.
- [x] AC-11 (TR-3, TR-4): Given each rejected form, when the reader or CLI reads it, then it exits 2 with a message, caret and hint.
- [x] AC-12 (TR-2): Given `(file (heading :level ?l) @x (paragraph) @x)` or `[(heading :level ?x) @h (heading :text ?x) @h]`, when a `join` template over the capture reads the variable, then the reader rejects it.
- [x] AC-13 (TR-3): Given `(heading :level ?l) @h (group @h) (replace @h "{?l|times:#}")`, when the query is read, then the reader rejects `?l` as dropped by the group.
- [x] AC-14 (FR-9): Given a rule with a constant message, `:at @f` and a grouped fix inserting after two headings of one file, when `satz lint --fix` runs, then one diagnostic prints and both insertions apply.
- [x] AC-15 (AD-13): Given a source holding `é` and a position `1..2`, when an origin is built from them, then `Origin::new` returns `OriginError`.

## API Contract

| Item | Path | Purpose |
|------|------|---------|
| `Source::new(name, text)`, `Source::name`, `Source::text` | `satz::tree` | A file's or a generated document's text, immutable |
| `Origin::new(source: Arc<Source>, position: Option<Position>) -> Result<Origin, OriginError>`; `Origin::with_position -> Result<Origin, OriginError>`; `Origin::source`; `Origin::file` stays | `satz::tree` | Breaking: replaces the file-name constructor and `EmptyFile` |
| `Frontend::parse(&self, source: &Arc<Source>) -> Tree` | `satz::frontend` | Breaking |
| `Markdown::document(&self, source: &Arc<Source>, body: usize)`, `Document::parse(source: &Arc<Source>, body: usize)`, `Frontmatter::parse(source: &Arc<Source>)` | `satz::markdown` | Breaking: bodies are offsets into the file's source |
| `Document::new(name)`, `Markdown::empty_document(name)` | `satz::markdown` | A generated document over an empty source of its own |
| `NodeRef::source(&self) -> &str` | `satz::tree` | The node's span of its source, or the whole text without a position |
| `Change::new(source: Arc<Source>, span, text, action)`; `Change::file()` stays | `satz::edit` | Breaking constructor |
| `edit::plan(changes: &[Change]) -> Result<Vec<Rewrite>, EditError>`; `Rewrite { source: Arc<Source>, text: String }`; `EditError::ConflictingSources { file }` | `satz::edit` | Pure plan per file, no-op changes dropped |
| `(join input ["template"] ["separator"] @out)` | sq `(group …)` | Text aggregate |
| `{(op operand…)\|filter…}` | sq templates | Arithmetic placeholder |
| `satz query --raw @name` | CLI | Verbatim values or node sources |

## Verification

- `cargo test --workspace --all-targets --all-features --locked`: library behavior, AC-1 to AC-7, AC-11 to AC-15.
- `mise run cli`: CLI contract, AC-4, AC-8 to AC-11, AC-14, INV-4.
- `mise run parity`: unchanged output for existing queries, INV-5.
- `mise run loqui:check`: format, clippy pedantic and deny gate.
