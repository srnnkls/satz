---
created: 2026-12-10
status: active
issue_type: Feature
---

# antislop-lint

## Goal

`satz lint --enable std/prose` flags the measured LLM prose patterns of the [field guide](resources/field-guide.md) in Markdown, plain text and piped text.
sq gains sentence, emphasis and strong nodes, a markup-free `:prose` key, a `word` value form, `rate` and `cv` aggregates and aggregate filters over group keys; the rules ship as the default-off std modules `std/prose` and `std/prose-semantic`.
A short list of forms is flagged on sight; the rest are judged per file by density against a human baseline or a calibrated threshold, each a param.

## Non-Goals

- Rewriting text or suggesting replacements; the rules carry no fixes.
- Calling a model at lint time beyond the local Model2Vec path of `[lint.semantic]`.
- Focus leakage, register, stance calibration, unsupported superlatives, aphoristic closers and unsourced claims.
- Languages other than English; the splitter runs sentencex's `en` rules.
- Lint packages and their management; a phora-based layer follows in a scope of its own.
- A default `baseline` table for `overrep` and a fiction lexicon; projects supply both through `[lint.config.overrep]`.
- Stdin for `satz query`, and `--fix` on stdin input.
- Sentence nodes in `markdown::Document`, its writer and its renderer.
- Paragraph-relative structure in prose trees: `(paragraph > (link))` and `.` between a paragraph's inline nodes read differently there (AD-4); trees without prose keep them.
- Typed attributes and relations in rules over the prose tree (AD-24).
- Match ranges on keys other than `:prose`, and `:focus` changes; `:focus` keeps today's search (AD-23).
- Case-insensitive exclusion tables: an excluded word written in capitals reports ([design](design.md#appendix-l-port)).
- A Claude Code hook, output-style changes or a decode-time sampler.
- A new severity level.
- Henia integration; henia enables the modules through `Settings::enable` after it moves to this release.

## Invariants

Existing design this change MUST preserve. Changing one requires a scope update.

| ID | Invariant | Check |
|----|-----------|-------|
| INV-1 | A query or rule that names no prose type or key reads the trees and prints the output it does today; the exceptions are a regexp with named groups, which binds per match (AD-14), and `:related` on a grouped row, which lists every node (AD-16) | `mise run parity`; `mise run cli`, whose `satz lint test` totals grow by the new examples |
| INV-2 | The rules that run by default are those of the four std modules and of the layers; a default-off rule reports only when enabled | `cargo test -p satz lint::tests`; `satz lint test` in `tests/cli/lint.md` |
| INV-3 | Linting makes no network call and loads no model beyond `[lint.semantic] model_path`; the sentence rules are compiled into the binary | Review: no new `std::fs`, `std::net` or download call sites in `crates/satz/src` |
| INV-4 | The query and lint engines know no markup: sentence splitting and prose derivation live in the frontends and `prose.rs`; the engines read `Node::prose` | Review: no Markdown or sentencex use under `query/` and `lint/` beyond the module loader |
| INV-5 | `satz` without the `prose` feature builds without sentencex | `cargo tree -p satz -e normal --no-default-features` lists no `sentencex`; `cargo check -p satz --no-default-features` |
| INV-6 | The reader rejects a malformed query or rule at read time with offset, message and hint | `cargo test -p satz query::tests lint::tests` |
| INV-7 | Every reported position indexes the source its origin holds, for nodes and for matches inside `:prose` | `cargo test -p satz` (prose offset tests, non-ASCII and entities included) |
| INV-8 | `:text`, position and origin of every node type that exists today are equal in a prose tree and in a tree without prose; only the parent of an inline node inside a paragraph, emphasis or strong span differs | Tree comparison test in `crates/satz/src/markdown/` |

## Conventions

Every axis resolves to a provider rule, a decision stated here, or `n/a`. The exemplar is the existing code new code mirrors.

| Axis | Resolution | Exemplar |
|------|------------|----------|
| Data & types | loqui rust types (`henia show loqui.languages.rust.types`); model the domain in types (`henia show 'loqui#model-the-domain-in-types'`): a prose text always carries the map back to its source | `crates/satz/src/tree/position.rs` |
| Errors | loqui rust errors (`henia show loqui.languages.rust.errors`); read-time faults are `ReadError` with offset and hint, compile faults `CompileError` variants with a `suggest` hint, run-time faults `RunError` variants | `crates/satz/src/query/group.rs` |
| Effects | Parsing, matching and rule evaluation stay pure in `satz`; `satz-cli` reads stdin and files | `crates/satz-cli/src/input.rs` |
| State | No global mutable state; a prose text is immutable once its node is built | `crates/satz/src/tree.rs` |
| Dependencies & boundaries | One new crate, `sentencex` 0.1.38, optional behind the feature `prose` and used only by `prose.rs`; parse at the boundary (`henia show 'loqui#parse-at-boundaries'`): the CLI turns `--enable` names into `Settings::enable` once | `crates/satz/Cargo.toml` (`semantic`) |
| Naming | Single lowercase nouns as in the crate; sq types, keys and forms are lowercase words (`sentence`, `prose`, `rate`); rule ids kebab-case; CLI flags are words | `crates/satz/src/query.rs` |
| Config & tooling | loqui rust quality (`henia show loqui.languages.rust.quality`) through `mise run loqui:check`; `[lint]` and `[lint.config.<id>]` in `satz.toml` | `hk.pkl`, `crates/satz-cli/src/config.rs` |
| Testing | loqui rust testing (`henia show loqui.languages.rust.test`); library behavior in `query/tests.rs` and `lint/tests/`; every std rule that runs without the semantic model carries Matches and Passes examples, and semantic rules are tested in the library with a test `Embed`; CLI contract in scrut files (`henia show scrut`) | `crates/satz/std/similarity.md`, `tests/cli/lint.md` |
| Prose & output | Docs keep the voice of `docs/lint.md`; the modules' prose and messages pass `std/prose` | `docs/lint.md` |

## Decisions

- AD-1: Extend sq, then write the rules as modules on it; rejected rules on today's sq ([design](design.md#rules-on-todays-sq)).
- AD-2: Sentences come from sentencex's English rules, run over the paragraph with code spans, links, images and inline directives masked as one word and emphasis delimiters as spaces, behind the cargo feature `prose`; rejected UAX #29 with rules of our own and the `punkt` crate ([design](design.md#sentence-splitting-options)).
- AD-3: Prose trees are opt-in per parse, through `Markdown::with_prose` and `Plain::with_prose`; a caller builds one when `Query::prose` or `RuleMeta::prose` asks; rejected sentences in every tree ([design](design.md#sentences-in-every-tree)).
- AD-4: In a prose tree, an inline node nests under the sentence that contains it whole, `paragraph > sentence > inline`; rejected sentences as siblings of inline nodes: `.` could not pair adjacent sentences.
- AD-5: `:prose` drops markup, code spans and double-quoted spans, so a quoted pattern is exempt; rejected per-rule exclusion patterns.
- AD-6: A lint corpus holds a prose tree beside its tree; `Plan::run` and `Plan::run_example` read the prose tree for rules that name prose types or keys and the plain tree for all others; rejected one prose tree for every rule ([design](design.md#one-prose-tree-for-every-rule)).
- AD-7: The rules ship as the std modules `std/prose` and `std/prose-semantic`, and `overrep` ships with an empty `baseline` table; rejected a separate package and shipped baseline rates ([design](design.md#a-separate-rule-package)).
- AD-8: A module opts out of the default run with `default: off` in its frontmatter; `--enable` and `[lint] enable` take module names and rule ids, and `disable` wins; default-off rules are registered, so their ids collide and `[lint.config.<id>]` and `--disable` resolve them; rejected a threshold of 0 as the off switch: presence rules have none.
- AD-9: An enabled default-off rule that compares texts under the semantic model fails compilation while `[lint.semantic]` is off; rejected a silent skip.
- AD-10: Rules split by justification. Presence rules flag phrases human writing rarely needs: importance flags, signposts, recap markers, stock validators and the cleft, fragment-pair and countdown antitheses. Density rules judge patterns that are fine once and a tic in excess, the corrective and additive antitheses among them, which 16-40% of pre-2022 human design docs use ([design](design.md#rule-catalogue)).
- AD-11: Density rules group per file and apply from `min-words` (300) prose words; their thresholds are calibrated on pre-2022 human text by the `prose-baseline` pipeline, every threshold and the floor are params.
- AD-12: The corrective-antithesis family ports the five Appendix L regexes of Paech et al. (CC BY 4.0, credited in the module); each lookahead exclusion becomes a `data` table checked with `not`, as the `regex` crate has no lookahead ([design](design.md#appendix-l-port)).
- AD-13: `overrep` reports a word that occurs in at least `min-count` sentences and whose rate of such sentences exceeds `ratio` times its baseline frequency, after Paech et al. §3 ([design](design.md#over-representation)).
- AD-14: A regexp with named groups binds once per non-overlapping match, each binding from its own match, and rows that differ only in a capture's range stay distinct; rejected first-match binding: an excluded first match hides later ones ([design](design.md#match-ranges)).
- AD-15: Aggregate filters take the expressions attribute comparisons take, their variables limited to group keys; rejected a `(op ?var $scale)` pair: sq already has arithmetic.
- AD-16: A density finding lists every hit as a related location: `:related` on a grouped row yields each node of its capture; rejected one finding per hit: the judgement is the rate.
- AD-17: `satz lint -` reads stdin as one file named by `--stdin-path` (default `stdin.md`), parsed by the frontend that name selects; rejected temp files at the caller.
- AD-18: Module `params` take a table keyed by rule id beside scalars, as meta keys do; rejected rule-prefixed param names: `[lint.config.rather-than] max` would read `max-rather-than`.
- AD-19: `:prose` exists on inline-bearing nodes; containers carry only `:prosewords`, the sum over their paragraphs, headings and cells; rejected joined container prose: no rule reads it and it has no single offset map.
- AD-20: Clauses of one rule carry the same message, so clauses that locate at the same offset report once through the existing deduplication; each antithesis clause locates at a value capture of its match, which opens with the negation; rejected one finding per node: two contrasts in one paragraph are two findings.
- AD-21: An emphasis or strong span that crosses a sentence boundary is a child of the paragraph, after its sentences, and keeps its descendants; every other inline node nests under the sentence that contains it whole, and sentences never merge; prose-only nodes never change the extent of another node; rejected merging the sentences (bold around two sentences hides the second), fragmenting the span (`inline-bold` counts one span twice) and letting it overhang its sentence (a child outside its parent's range) ([design](design.md#sentence-crossing-spans)).
- AD-22: `:prose` holds the text Markdown renders: entities and backslash escapes decoded, a soft break as one space; each prose segment maps to a source range with both ends; rejected raw source text: `&mdash;` would escape the em-dash rule.
- AD-23: A value capture after a regexp or `word` on `:prose` holds the source range of its match, and `:at` and `:related` locate at it; `:focus` keeps today's search; rejected ranges on variables: a variable is a value that unifies across nodes, so its range needs per-node bookkeeping and a rule for which occurrence wins ([design](design.md#ranges-on-variables)).
- AD-24: A rule over the prose tree runs with empty typed attributes and targets, and a prose rule naming a relation fails compilation; rejected sharing the environment: its node ids index the plain tree.
- AD-26: Typesetting conventions are a module of their own, `std/typeset`: American English after *The Chicago Manual of Style*, presence rules, not calibrated, off by default; bold has no place in running text, so `bold-lead-in` and `inline-bold` move there as `bold-run-in-head` and `bold-emphasis`, and `numeric-hyphen` becomes `range-hyphen` ([design](design.md#typeset)).
- AD-25: `repeated-opener` and `animate-inanimate` are dropped: on HAP-E neither separates human from LLM text (AUC 0.38 and 0.50); rejected keeping them at a calibrated threshold.

## Context

### Key Files

Line ranges index the tree before sq-transform lands.

| File | Lines | Role |
|------|-------|------|
| `crates/satz/src/markdown/builder.rs` | 293-410, 556-625, 793-835 | Block and inline elements, flattened emphasis and text nodes, `finish` |
| `crates/satz/src/markdown/parse.rs` | 55-120, 320-360 | `Markdown::new`, `with_inline_rule`, `Frontend::parse`, element grafting |
| `crates/satz/src/plain.rs` | 1-80 | Plain-text paragraphs |
| `crates/satz/src/tree.rs` | 20-60 | `Node` |
| `crates/satz/src/query.rs` | 48-80, 366-400, 525-600 | Text keys, numeric keys, core types, `Environment`, `Query` |
| `crates/satz/src/query/matcher.rs` | 340-360, 455-475, 530-590, 790-880, 1022-1045 | Regexp groups, quantified links, `unify`, key values, attribute tests, `submatches` |
| `crates/satz/src/query/pattern.rs` | 220-240, 273-330 | `Check`, `Test`, `Operand`, `Expr` |
| `crates/satz/src/query/check.rs` | 380-410 | Variable use counts |
| `crates/satz/src/query/group.rs` | 48-160, 248-320 | Aggregate ops, their keys, filters, key checks |
| `crates/satz/src/query/rows.rs` | 38-70, 150-250 | Row keys, grouped rows, aggregate evaluation |
| `crates/satz/src/similarity.rs` | 56-70 | `words` |
| `crates/satz/src/lint.rs` | 436-470, 566-585, 625-680, 795-824 | `Spec`, `Settings`, `RuleMeta`, `Selection`, `Corpus`, `Plan` |
| `crates/satz/src/lint/header.rs` | 1-95 | Module frontmatter: `params`, `data`, meta keys by rule |
| `crates/satz/src/lint/module.rs` | 140-160 | Rule keys and the variables a message prints |
| `crates/satz/src/lint/load.rs` | 15-21, 50-120 | The `STD` modules, rule groups, loader |
| `crates/satz/src/lint/compile.rs` | 24-120 | `Plan::compile`, id uniqueness, `disable` validation, `RuleMeta` |
| `crates/satz/src/lint/run.rs` | 20-110, 140-170, 225-245, 280-326 | `Plan::run`, `run_example`, `:related`, deduplication, `focus` |
| `crates/satz-cli/src/lint.rs` | 28-210 | Flags, settings, layers, corpus, `lint test` |
| `crates/satz-cli/src/config.rs` | 110-160 | `[lint]` table |
| `crates/satz-cli/src/input.rs` | 22-115 | Frontends, file collection, parsing |
| `crates/satz/std/similarity.md` | all | Module exemplar with params and examples |
| `resources/field-guide.md` | all | Pattern catalogue, baselines, appendix corpus |

### Constraints

- This scope builds on sq-transform's API contract: `Origin` holds an `Arc<Source>`, `Frontend::parse` takes one, and `join` and grouped edits exist.
- English only; sentencex's rules are compiled in and nothing loads at run time.
- Byte offsets into the source are the position currency; every derived text maps back to them, non-ASCII included.
- `Plain` gains a field, so `Plain` as a unit value becomes `Plain::new()`: a breaking change in a 0.x release.
- New std rule ids join the one id namespace of all layers; a project or embedder rule of the same id fails compilation with `DuplicateRule`.

### Data Model

| Entity | Purpose | Key Fields |
|--------|---------|------------|
| `sentence` | A sentence; child of `paragraph`, parent of the inline nodes it contains whole | standard keys, `:index` (0-based within the paragraph) |
| `emphasis` | `*x*` or `_x_` span, delimiters included | standard keys, `:lead` |
| `strong` | `**x**` or `__x__` span, delimiters included | standard keys, `:lead` |
| `:lead` | `true` when the span is the first non-whitespace inline of its paragraph, heading or cell | on `emphasis`, `strong` |
| `:prose` | The text a reader reads: markup dropped, entities and escapes decoded, code spans, inline directives and double-quoted spans removed; each segment maps to a source range | `paragraph`, `sentence`, `heading`, `cell`, `emphasis`, `strong`, `link` |
| `:prosewords` | Word count of `:prose` by `similarity::words`; on a container, the sum over the paragraphs, headings and cells below it, those inside quotes and container directives included | the `:prose` nodes, and `file`, `section`, `list`, `item`, `quote`, `table`, `row` |
| `word` | Value form: whole-word, case-insensitive match of a string or a bound variable in `:prose`; records the range of its first occurrence on that node | `:prose (word ?w)`, `:prose (word "delve")` |
| `rate` | Distinct nodes of its first capture per 1,000 prose words of its second, a group key | `(rate @m @f @r (> $max))` |
| `cv` | Population standard deviation over mean of a measure across distinct nodes | `(cv :prosewords @s @v (< $min))` |
| filter expression | An aggregate filter over numbers, params, group-key variables and arithmetic | `(rate @s @f @r (> (* ?h $ratio)))` |
| capture range | The node and source byte range of the match behind a value capture on `:prose` | `:prose /…/ @m`, `:prose (word "delve") @m`; read by `:at`, `:related`, `Row::spans` |
| `baseline` table | Occurrences per 1,000 words of human text per lowercase word; empty by default | `data.baseline: {word: rate}` |
| `default: off` | Module frontmatter for opt-in modules | module level |
| per-rule params | `params` entries that are maps keyed by rule id | `params: {rather-than: {max: 0.268}}` |

## Requirements

### Functional Requirements

- FR-1: A prose tree MUST give every paragraph `sentence` children that partition its text and hold the inline nodes they contain whole; an emphasis or strong span that crosses a sentence boundary is a child of the paragraph, after its sentences, with its descendants; a paragraph inside a quote, an item or a container directive is a paragraph; a plain-text paragraph gets sentences without masking.
- FR-2: A prose tree MUST hold `emphasis` and `strong` nodes with `:lead`, nested as written.
- FR-3: sq MUST expose `:prose` on the nodes the Data Model names; `/regexp/`, `(contains ?x)`, `(word …)`, `near`, `overlap` and `similar` MUST work on it.
- FR-4: sq MUST expose `:prosewords` as the Data Model defines it, as a numeric key and as a measure of `sum`, `min`, `max` and `cv`.
- FR-5: sq MUST provide `(rate @m @f @r filter?)`: the distinct nodes of its first capture times 1,000 over the summed `:prosewords` of the distinct nodes of its second, which MUST be a node-capture group key; zero prose words leave the result unbound.
- FR-6: sq MUST provide `(cv measure @c @v filter?)` over `:words`, `:lines`, `:chars` or `:prosewords`; fewer than two nodes or a mean of 0 leave the result unbound.
- FR-7: An aggregate filter MUST accept a number, a param, a `?variable` that is a group key, or arithmetic over them; a value that is not a number drops the group.
- FR-8: sq MUST provide `(word x)` on `:prose`, where `x` is a string or a bound variable, matching it case-insensitively between word boundaries, a phrase with any whitespace between its words.
- FR-9: A regexp with named groups MUST bind once per non-overlapping match, and rows that differ only in a capture's range MUST stay distinct; a pattern under `*` or `+` keeps binding its first match.
- FR-10: `:at` and `:related` MUST accept a value capture that holds a range and locate at the range; in a grouped row `:at` takes its first range and `:related` each; a value capture without a range does not locate, and `:at` tries its next capture; `:focus` applies only when the finding locates at a node.
- FR-11: `:related` on a grouped row MUST yield every node of the first related capture that matched, in document order.
- FR-12: Module frontmatter MUST accept `default: off`; such a module's rules run only when `enable` names the module or the rule, and never when `disable` names the rule.
- FR-13: `--enable` and `[lint] enable` MUST accept module names and rule ids; an unknown name is an error with the nearest name as hint.
- FR-14: `satz lint test` and `Plan::run_example` MUST run the examples of every module, default-off ones included, each over the tree its rule needs, with semantic evaluation off.
- FR-15: Module frontmatter `params` MUST accept scalar entries, which apply to every rule, beside map entries keyed by rule id, which layer over them for that rule; a rule id equal to a scalar param's name is a load error.
- FR-16: `satz lint -` MUST lint stdin as one file shown under `--stdin-path` (default `stdin.md`), beside any other paths; `-` with `--fix`, a second `-`, `--stdin-path` without `-`, and a `--stdin-path` equal to a collected file's path are usage errors.
- FR-17: `satz query` and `satz lint` MUST build prose trees when the query or an enabled rule names a prose type or key or uses `rate`, and only then.
- FR-18: `std/prose` MUST hold the presence and density rules of the [rule catalogue](design.md#rule-catalogue), each with Matches and Passes examples that hold for every clause of the rule.
- FR-23: `std/typeset` MUST hold the rules of the [typeset catalogue](design.md#typeset), each with Matches and Passes examples, off by default.
- FR-19: A density rule MUST report at its file, name the rate and the threshold in its message, and carry each hit as a related location; its threshold and word floor MUST be params.
- FR-20: The antithesis rules MUST implement the five ports and exclusion tables of [design](design.md#appendix-l-port), each clause reporting its positive probe there and not its exclusion probe.
- FR-21: `std/prose` MUST hold `overrep` with the params `ratio` (10), `min-count` (3) and `min-words` (300) over the `baseline` table, which `[lint.config.overrep.baseline]` fills.
- FR-22: `std/prose-semantic` MUST hold `exemplar-echo` and `recap-echo` as [design](design.md#semantic-rules) writes them, each locating at a prose node, with `threshold` as a param.

### Technical Requirements

- TR-1: Sentence splitting MUST be deterministic and offline, pinned to sentencex 0.1.38 with the language `en`.
- TR-2: A `Prose` value MUST map every segment of its text to a source byte range with both ends, and a match range MUST resolve to the source range from the start of its first segment to the end of its last, on character boundaries.
- TR-3: The reader MUST reject: `rate` whose second capture is not a node-capture group key; `rate` or `cv` over a value capture; a filter variable that is not a group key; `(word ?x)` with `?x` unbound; and `word` on a key other than `:prose`.
- TR-4: A sentence with several hits MUST count once in `rate`, and `Query::prose` MUST hold for a query that uses `rate` or a `:prosewords` measure.
- TR-5: A value capture after a regexp or `(word …)` on `:prose` MUST record the node and the source byte range of its match: the binding's own match for a regexp with named groups, else the first match; a zero-width match records the source offset where it occurs, and a match in empty prose records nothing; `Row::spans` exposes them.
- TR-6: `Plan::run` and `Plan::run_example` MUST fail with `RunError::MissingProse` naming the rule when a rule they evaluate needs a prose tree and the corpus holds none, and MUST evaluate prose rules with empty `typed` and `targets`.
- TR-7: `Plan::compile` MUST fail with `CompileError::UnknownEnable` for an unknown `enable` name, with `CompileError::SemanticDisabled` under AD-9, and with `CompileError::ProseRelation` for a rule that names a prose type or key and a relation.
- TR-8: Stdin MUST reach the frontend as an in-memory `Source`, with no temp file.
- TR-9: The Appendix L patterns MUST compile under the `regex` crate; every head starts at a word boundary; a group an exclusion reads ends at a word boundary and binds a lowercase word or a word that does not start in lowercase.
- TR-10: The public additions MUST follow the API Contract; the items that split sentences (`Markdown::with_prose`, `Plain::with_prose`) and the std modules `std/prose` and `std/prose-semantic` exist only under the feature `prose`.

## Acceptance Criteria

- [ ] AC-1 (FR-1, AD-4): Given ``Run `go test ./...` first. Then e.g. check [v1.2](x.md) notes.``, when its prose tree is built, then the paragraph holds two sentences, the second at byte column 28 and parent of the link; `satz query '(paragraph (sentence) @s)'` prints both.
- [ ] AC-2 (FR-1, TR-1): Given the fixture `sentences.md` (abbreviations, decimals, ellipses, quoted periods, hard-wrapped lines, links, code, directives, entities, non-ASCII, bold around a sentence end, a link after an ellipsis), when its prose tree is built, then the sentence offsets equal the fixture's expected table.
- [ ] AC-3 (FR-2, AD-2): Given `**Recaps.** A closing summary repeats it.` in a list item, when its prose tree is queried with `(strong :lead "true") @b`, then one node matches, at the column of the first `*`, and the paragraph holds two sentences, the second starting at `A`.
- [ ] AC-4 (FR-3, AD-5): Given `Patterns such as "not X, but Y" are common.`, when `corrective-antithesis` and `additive-antithesis` run, then nothing is reported.
- [ ] AC-5 (FR-4, AD-19): Given a file of 20 prose words, 5 of them in a paragraph inside a `:::note` directive, and a 330-word fenced code block, when `(file :prosewords ?n @n)` runs, then the captured count is 20, and `(file :prose ?p)` is a read error naming `prose` on `file`.
- [ ] AC-6 (FR-5, TR-4): Given a file of 500 prose words with 3 matching sentences, one of them holding two hits, when `(rate @s @f @r)` runs, then the rate is 6; given a file without prose words, then the rate is unbound and a filter drops the group.
- [ ] AC-7 (FR-6): Given sentences of 10, 10 and 10 prose words, when `(cv :prosewords @s @v)` runs, then the result is 0; given one sentence, then it is unbound.
- [ ] AC-8 (FR-7, TR-3): Given `(group ?w ?h @f (rate @s @f @r (> (* ?h 10))))` with `?h` 0.02 and a rate of 0.3, then the row passes; given `?h` bound to `n/a`, then the group is dropped; given `?h` outside the keys, then a read error names `?h`.
- [ ] AC-9 (FR-8): Given `Delve, delving and "delve".`, when `(sentence :prose (word "delve") @m)` runs, then it matches once, the capture holding the range of the first `Delve`, and not on `delving`.
- [ ] AC-10 (FR-9, FR-20): Given `It isn't hard. You still need practice. It doesn't matter. You decide now.`, when a rule holding only pattern 1 runs, then it reports once, at byte column 44 (`doesn't`).
- [ ] AC-11 (FR-10, TR-2, INV-7): Given the paragraph `Ünïcode "This matters" first. This matters.` and a rule located at a value capture of a regexp over `:prose`, then one finding points at the unquoted occurrence, byte column 33.
- [ ] AC-12 (FR-11, FR-19): Given a 400-word file with five `rather than` sentences, when `rather-than` runs, then one finding at the file names the rate 12.5 and the threshold 0.268, and its JSON holds five related locations in line order.
- [ ] AC-13 (FR-12, FR-13, INV-2): Given no `enable`, then no `std/prose` rule reports; given `--enable salience-flag`, then only that rule of `std/prose` runs; given `--enable std/prose --disable signpost`, then `signpost` is silent; given `--enable std/prosee`, then lint exits 2 hinting `std/prose`.
- [ ] AC-14 (AD-8): Given a project rule `signpost` and no `enable`, then lint fails with the duplicate-rule error naming `std/prose`.
- [ ] AC-15 (FR-14, TR-6): Given `satz lint test` with no `enable`, then the examples of `std/prose` pass over prose trees and count in the total, and `std/prose-semantic` contributes none; given `Plan::run_example` on a `salience-flag` example and a corpus without a prose tree, then it returns `RunError::MissingProse`.
- [ ] AC-16 (FR-15): Given `params: {min-words: 300, rather-than: {max: 0.268}, postposed-negation: {max: 0.098}}`, then each rule reads its own `max` and both read `min-words` 300; given a rule id `min-words` beside that scalar, then loading fails.
- [ ] AC-17 (FR-16, TR-8): Given `printf 'This matters.\n' | satz lint - --enable std/prose --stdin-path reply.md --strict`, then a `salience-flag` finding prints at `reply.md:1:1`, no density rule reports, and the exit status is 1; given `satz lint - --fix`, or `satz lint - reply.md --stdin-path reply.md`, then lint exits 2.
- [ ] AC-18 (FR-17, AD-3, INV-1): Given `satz query '(paragraph > (link)) @p'` and a lint run with no prose rule enabled, then no sentence node is built, and the parity suite and the existing CLI cases pass with only the `satz lint test` totals changed.
- [ ] AC-19 (AD-6): Given a project rule over `(paragraph > (link))`, then its findings are equal with and without `--enable std/prose`.
- [ ] AC-20 (TR-6, AD-24): Given a plan with `std/prose` enabled and a corpus without a prose tree, when `Plan::run` runs, then it returns `RunError::MissingProse` naming the first prose rule; given a typed attribute on a plain-tree node, then a prose rule reads no typed value.
- [ ] AC-21 (AD-9, TR-7, FR-22): Given `--enable std/prose-semantic` without `[lint.semantic] enabled`, then lint exits 2 naming `[lint.semantic]`; given a test `Embed` that scores `fix faulty code` 0.9 and `simmer vegetable soup` 0.1 against the exemplar `repair broken program`, then `exemplar-echo` reports at the first sentence and not at the second.
- [ ] AC-22 (FR-18): Given the fixture of each appendix row in [design](design.md#appendix-fixtures), when its mapped rule runs with `min-words=0` and its threshold at 0, then it reports; given the row's Revised wording, then it does not.
- [ ] AC-23 (FR-18, AD-11): Given the field guide, when `std/prose` runs with defaults, then nothing is reported; given `[lint.config.rather-than] max = 0.268` and `[lint.config.postposed-negation] max = 0.098`, then both report the hits recorded in `validation.yaml`.
- [ ] AC-24 (FR-20, AD-12, TR-9): Given `It wasn't the rain. It was the silence.` with `min-words=0` and `max=0`, then `corrective-antithesis` reports with the paragraph related; given `It wasn't even close. It was over.`, `It was not even. It was odd.`, `This isn't done. They aren't coming.` or `I cannot wait. It was lovely.`, then it does not.
- [ ] AC-25 (FR-21, AD-13): Given a 400-prose-word file using `meticulous` in 3 sentences and `baseline.meticulous = 0.01`, then `overrep` reports at the file with the rate 7.5 and the baseline 0.01 in its message; given 2 sentences, or the default empty table, then nothing.
- [ ] AC-26 (AD-20): Given two contrasts in one paragraph and one in another, when `corrective-antithesis` runs with `min-words=0` and `max=0`, then it reports once, relating the two paragraphs.
- [ ] AC-27 (INV-5): Given `cargo check -p satz --no-default-features`, then it builds, and the dependency tree holds no `sentencex`.
- [ ] AC-28 (INV-8): Given the CLI test corpus, when each file is parsed with and without prose, then every node of an existing type has equal `:text`, position and origin in both trees; the same holds for `[*em*](v)`, whose link keeps the text `em`.
- [ ] AC-29 (AD-21): Given `**This matters. This matters.**`, then the paragraph holds two sentences followed by the strong node, which spans both, and `salience-flag` reports twice; given `**Note.** This matters.`, then the strong node is a child of the first sentence; given `**See [Atlas](atlas.md). Continue now.**`, then the link stays a child of the strong node.
- [ ] AC-30 (AD-2): Given `Say less... [This matters](note.md).`, then the paragraph holds two sentences and `salience-flag` reports at the link.
- [ ] AC-31 (AD-22, TR-2): Given `Wait &mdash; continue.`, then the paragraph's `:prose` is `Wait — continue.`, and a regexp group matching the dash resolves to the source range of the whole entity, byte column 6.
- [ ] AC-32 (AD-23, FR-10): Given `Then it ran. Then it stopped.` and a rule over `(paragraph (sentence :prose /^(?<w>\w+)/) . (sentence :prose /^(?<w>\w+)/ @m))` located at that capture, then the finding points at the second `Then`, byte column 14.
- [ ] AC-33 (TR-7, AD-24): Given a module rule that names `(sentence)` and `(reaches …)`, then compilation fails with `CompileError::ProseRelation` naming the rule.
- [ ] AC-34 (FR-5, TR-4): Given `satz query '(file (item) @m) @f (group @f (rate @m @f @r))'`, then prose trees are built and each file's rate is bound.
- [ ] AC-35 (AD-26): Given `Some **bold** text.`, a header row cell `**Head**` and a body cell `**cell**`, when `bold-emphasis` runs, then it reports the paragraph and the body cell; given `Rates rose 2-9x.`, then `range-hyphen` reports, and given `2021-12-31`, `1-2-3` or `x86-64`, then it does not.
- [ ] AC-36 (FR-18): Given `We tested red, green, and blue.`, when `tricolon` runs with `min-words=0` and `max=0`, then it reports; given `We tested red, green, blue, and gold.`, then it does not.

## API Contract

| Item | Path | Purpose |
|------|------|---------|
| feature `prose` | `satz` crate | Gates sentencex, every item marked (prose) and the two prose std modules |
| `Markdown::with_prose(self) -> Self` (prose) | `satz::markdown` | Markdown trees with sentences, emphasis, strong and prose texts |
| `Plain::new()`, `Plain::with_prose(self) -> Self` (prose) | `satz::plain` | Breaking: `Plain` is no unit value |
| `Prose`, `Prose::text(&self) -> &str`, `Prose::source(&self, range) -> Option<Range<usize>>` | `satz::tree` | A node's prose text and its map to source ranges; `None` off a character boundary or on empty prose |
| `Node::prose: Option<Prose>` | `satz::tree` | Set by a prose parse |
| `Query::prose(&self) -> bool` | `satz::query` | Whether the query needs a prose tree |
| `Row::spans` field and `Row::spans(&self, capture: &str) -> &[(NodeId, Range<usize>)]` | `satz::query` | The node and source range of each match behind a value capture, in document order |
| `Corpus::with_prose(self, files) -> Result<Self, TreeError>`, `Corpus::prose` | `satz::lint` | The prose tree beside the tree |
| `RuleMeta::prose`, `RuleMeta::default_off` | `satz::lint` | What a caller needs to build trees and list rules |
| `Settings::enable: BTreeSet<String>` | `satz::lint` | Module names and rule ids to turn on |
| `CompileError::UnknownEnable { name, hint }`, `CompileError::SemanticDisabled { rule }`, `CompileError::ProseRelation { rule }`, `RunError::MissingProse { rule }` | `satz::lint` | New faults |
| `(sentence)`, `(emphasis)`, `(strong)` | sq types | Prose nodes |
| `:prose`, `:prosewords`, `:lead`, sentence `:index` | sq keys | Prose keys |
| `(word "text")`, `(word ?var)` | sq values | Whole-word match on `:prose` |
| `(rate @m @f @out filter?)`, `(cv measure @c @out filter?)` | sq `(group …)` | Density and variation aggregates |
| `filter := "(" comparison expr ")"` | sq `(group …)` | Filters over group keys and arithmetic |
| `default: off`, `params: {<rule-id>: {…}}` | module frontmatter | Opt-in modules, per-rule params |
| `satz lint -`, `--stdin-path <path>`, `--enable <module\|rule>[,…]` | CLI | Stdin and opt-in |
| `Diagnostic::values`, `Diagnostic::with_values`; `satz lint --format json --values` | `satz::lint`, CLI | The values a finding's message prints, by capture and variable, for tools that read findings without parsing messages |
| `[lint] enable = […]` | `satz.toml` | Opt-in in config |
| `std/prose`, `std/prose-semantic`, `std/typeset` | std modules | The rules |

## Verification

- `cargo test --workspace --all-targets --all-features --locked`: library behavior, AC-1 to AC-11, AC-16, AC-20, AC-22, AC-24 to AC-26, AC-28 to AC-33, AC-35, AC-36.
- `cargo check -p satz --no-default-features`: INV-5, AC-27.
- `mise run cli`: CLI contract, AC-1, AC-12 to AC-15, AC-17 to AC-19, AC-21, AC-23, AC-34.
- `mise run parity`: unchanged output without prose, INV-1.
- `satz lint test`: every module example, default-off modules included.
- `mise run loqui:check`: format, clippy pedantic and deny gate.
