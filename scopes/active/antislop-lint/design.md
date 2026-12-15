# Design: antislop-lint

---

## Problem

| Metric | Current | Target |
|--------|---------|--------|
| Guide patterns expressible as sq rules | Phrase and paragraph regexps only | The rule catalogue below |
| Smallest prose node | `paragraph` | `sentence`, `emphasis`, `strong` |
| Density judgement | `count` against a fixed number | Rate per 1,000 prose words against a param |
| Quoted or code-span exemption | Paragraph-level `not` only | Per match, through `:prose` |
| Opt-in rules | Thresholds of 0 on two rules | `default: off` modules and `enable` |
| Lint input | Files and directories | Plus stdin |

Every pattern in the guide has legitimate human uses, and its mitigation goal is the human rate for the genre. A rule that fires on each "rather than" fails that, and so does one that sees `**` inside a code span.

---

## Alternatives

### Vale rule package

Vale gives a mature CLI with `existence`, `substitution`, `occurrence` and Tengo `script` checks.

Rejected: a second rule engine beside sq, no access to satz's trees or Model2Vec similarity, and a rule set kept outside the tool that already lints these files.

### Antislop sampler

Backtracking at decode time over phrase and regexp lists.

Rejected: it needs top-token logprobs, which closed models do not return, and it checks phrases, not document structure.

### Rules on today's sq

Inline `[[lint.rules]]` or a module with paragraph regexps, `:focus`, data tables and `count` thresholds. This covers antithesis, bold and participial tails.

Rejected: no sentence-level rhythm rules, density only as absolute counts, and no per-match quote exemption.

### LLM judge hook

A model reads the text and names patterns.

Rejected: network and a subprocess at lint time, and results that do not reproduce.

### Sentence splitting options

- UAX #29 sentence boundaries (`unicode-segmentation`) plus rules of our own. On ten probe paragraphs it split wrongly after `Dr.` and `vs.`, inside a quoted `"Stop. Now."` and at hard line wraps; each class would become code in satz.
- The `punkt` crate: last released in 2019, depends on `rustc-serialize`.
- sentencex 0.1.38 (Wikimedia, MIT): rule-based with per-language abbreviation lists, returns byte offsets, and split all ten probes correctly. It depends on clap, serde and strum.

Rejected: the first two. sentencex is taken behind a cargo feature, so a library user that needs no sentences compiles none of its dependencies. Two of its behaviors shape the masking below: after an ellipsis it splits only before an uppercase start, and it places a boundary between a period and a closing `**`.

### Sentences in every tree

Every Markdown parse yields sentence, emphasis and strong nodes.

Rejected: tree listings change, so parity with the pinned henia breaks; every `(paragraph > (link))` and `(paragraph . (link))` in existing rules changes meaning; and every parse pays for the splitter.

### One prose tree for every rule

When a prose rule is enabled, every rule runs over the prose tree.

Rejected: enabling `std/prose` would change what a project's structural rules match (AD-4), a coupling no rule author can see from their own rule.

### A separate rule package

An `antislop` repository of modules, installed into a lint layer.

Rejected for now: satz has no package layer, so nothing would work after `cargo install`. The rules' regexps and lexicons are original or CC BY 4.0 with credit, and fit an MIT crate. The over-representation baseline derives from wordfreq (CC BY-SA 4.0) and stays out: `overrep` ships with an empty table, as `outdated-reference` does.

### Sentence-crossing spans

`**This matters. This matters.**` holds two sentences and one strong span over both: two hierarchies that do not nest. Four models exist:

- Merge: the span is opaque to the splitter, as in textlint's sentence-splitter, which tokenises any non-text child whole. The second sentence disappears from every sentence rule, count and rhythm measure.
- Overhang: the span stays whole under the sentence where it starts and ends past it. `finish` grows a node to cover its children (`builder.rs`), so the first sentence would swallow the second.
- Fragment: one `strong` node per sentence, as TEI's `part` attribute and CSS box fragments split an element at a boundary. TEI notes that this yields more elements than instances; `inline-bold` would count one span twice.
- Marks: formatting as metadata on flat text, as ProseMirror models it. sq matches nodes, so `strong` would stop being a type.

Rejected: all four. The span attaches to the lowest node that contains it whole. Inside one sentence, the common case, that is the sentence; across a boundary it is the paragraph, after its sentences, so `.` still pairs adjacent sentences.

### Ranges on variables

Each variable keeps the range of the group that bound it, per node, and `:focus ?var` moves the finding there.

Rejected: a variable is a value, and equal values unify across nodes and files, so its range needs per-node bookkeeping and a rule for which occurrence a finding takes. Tools that locate findings inside a match take the location from the match: Semgrep's `focus-metavariable` narrows to the code region a metavariable matched, ast-grep labels need a metavariable with a matched node, and tree-sitter captures are nodes. sq already separates the two: variables unify, captures name what matched.

### Selected: prose as an opt-in tree, rules as default-off std modules

The patterns are properties of prose, and today's trees hold markup. One derived view carries everything the rules need: a prose tree, whose paragraphs split into sentences and whose inline-bearing nodes carry `:prose`, the text a reader reads, mapped back to source bytes. The rest follows from it. Density is a rate over prose words, so `rate` divides by `:prosewords`. Exemptions fall out of what `:prose` omits. Positions come from the map. Because the view changes paragraph structure, it is built only on request, and rules that do not ask keep their tree.

Every primitive is useful outside prose rules: `rate` and `cv` for any density check, filter expressions for any group, per-match regexp bindings for any lexical rule, `default: off` for any optional module.

---

## Prose trees

`Markdown::with_prose()` and `Plain::with_prose()` return frontends whose trees differ from today's in four ways:

1. Emphasis and strong spans become `emphasis` and `strong` nodes holding their inline children; today the builder flattens them (`builder.rs:609`).
2. Each paragraph's children are its `sentence` nodes, consecutive, followed by any span that crosses a sentence boundary; the sentences hold the paragraph's other inline nodes. This applies to every paragraph, those inside quotes, items and container directives included.
3. `paragraph`, `sentence`, `heading`, `cell`, `emphasis`, `strong` and `link` nodes carry `Node::prose`.
4. Nothing else moves: block structure, `:text`, positions and origins are equal (INV-8).

The schema names the prose types and keys in every build, so a query reads the same with and without the feature. `Query::prose` tells the caller which tree to build: it holds when the query names a prose type or key, uses `rate`, or measures `:prosewords`, in its own patterns or in a define it calls.

`satz query` builds prose trees when its query asks. `satz lint` builds the plain corpus as today and adds the prose tree through `Corpus::with_prose` when an enabled rule asks. `Plan::run` evaluates each rule over the tree it needs and sorts and deduplicates the findings of both together. `Plan::run_example` selects the tree the same way, and `satz lint test` builds an example's prose tree when its rule asks, whether or not the rule is enabled.

`Environment::typed` and `Environment::targets` are keyed by node ids of the plain tree. A prose rule is evaluated with both empty, and a rule that names a prose type or key together with a relation fails compilation, so no rule reads another node's typed value.

## Sentence splitting

1. Build the masked text of the paragraph, byte for byte as long as its source:
   - a code span, link, autolink, image or inline directive becomes a run of `x`, its first byte `X` when the span's first visible letter is uppercase;
   - the delimiters of emphasis and strong spans become spaces;
   - everything else stays.
2. Run `sentencex::get_sentence_boundaries("en", masked)`; it returns byte ranges that partition its input.
3. Each range, trimmed of source whitespace, is a `sentence` node with `:index`; its text, line and column come from the range as for any node.
4. An inline node becomes a child of the sentence that contains it whole. Sentences never merge. An emphasis or strong span that crosses a boundary becomes a child of the paragraph, after its sentences, and keeps its descendants, so a link inside it stays the span's child; a masked span never crosses one. Sentence, emphasis and strong nodes never change the extent of another node: `finish` grows a node over its children only for the node types today's trees hold, so a link around `*em*` keeps the text `em`.
5. A paragraph with no boundary yields one sentence. Plain-text paragraphs skip step 1.

A masked link is one word, so no boundary falls inside its text. The case rule keeps `Say less... [This matters](note.md).` at two sentences, as the unlinked text is. The space rule moves the boundary of `**Note.** This matters.` behind the closing `**`, where sentencex otherwise places it before them. A hard line break inside a paragraph is whitespace to sentencex and no boundary.

A sentence's `:prose` is the part of its paragraph's prose whose source lies in the sentence's range, so the second sentence of `**This matters. This matters.**` reads `This matters.` although the bold span over it is the paragraph's child.

## The `:prose` key

| Node | `:prose` |
|------|----------|
| `paragraph`, `heading`, `cell`, `emphasis`, `strong`, `link` | Built from Markdown's inline text nodes: emphasis markers dropped, link text kept and destination dropped, entities and backslash escapes decoded, a soft break as one space, code spans, images and inline directives removed, `"…"` and `“…”` spans removed within one sentence; an unmatched quote stays |
| `sentence` | The slice of its paragraph's prose that maps into the sentence's range |
| plain-text `paragraph`, `sentence` | The text with double-quoted spans removed |
| every other node | None; naming `:prose` on its type is a read error |

`:prosewords` counts `similarity::words` of `:prose`. On `file`, `section`, `list`, `item`, `quote`, `table` and `row` it is the sum over the paragraphs, headings and cells below the node. Code blocks, HTML, frontmatter and a directive's own name and attributes count nothing; a paragraph inside a container directive counts.

A `Prose` holds its text and a list of segments, each a prose byte range paired with a source byte range. A text run maps one to one; a decoded entity or escape is one segment whose source range covers the whole `&mdash;` or `\*`; a removed span leaves no segment, and the whitespace around it collapses to one space that maps to the first source space. `Prose::source` resolves a prose range to the source range from the start of its first segment's part to the end of its last, and a range that touches a decoded segment covers that segment's whole source.

## Aggregates

- `(rate @m @f @r)`: within each group, the distinct nodes of the first capture times 1,000 over the summed `:prosewords` of the distinct nodes of the second. The second must be a node capture among the group keys, else a read error with a hint. A sentence with two hits counts once, because rules capture sentences.
- `(cv measure @c @v)`: population standard deviation over mean of the measure across the capture's distinct nodes.
- `sum`, `min` and `max` take `:prosewords` beside their measures.
- A filter is `(comparison expr)`, where `expr` is what an attribute comparison takes: a number, a param, a `?variable` or arithmetic. A filter variable must be a group key, since other variables are dropped by the group. A value that is not a number fails the comparison, as it does on attributes.

## Match ranges

Today a regexp with named groups binds from its first match (`submatches` in `matcher.rs`), and a finding locates at a node, moved by `:focus` to the first place its text holds a variable's value (`focus` in `run.rs`). Both break lexical rules with exclusions. In `It isn't hard. You still need practice. It doesn't matter. You decide now.`, the first match of Appendix L pattern 1 binds `still`, an excluded restart, and the real hit after it is never seen. And a search for `isn't` lands on the first `isn't` of the paragraph, whichever match was meant.

- A regexp with named groups yields one binding per non-overlapping match, as `Regex::captures_iter` returns them. A regexp without named groups stays a test. A pattern under `*` or `+` keeps binding its first match, as today.
- A value capture after a regexp or `(word …)` on `:prose` records the node it matched on and the source range of its match: the binding's own match for a regexp with named groups, the first match otherwise. The range resolves through `Prose::source`. The capture's value stays the key's value, as today.
- `:at` and `:related` accept such a capture and locate at its range. In a grouped row a value capture holds its ranges in document order; `:at` takes the first and `:related` each, as for a collected node capture. A value capture without a range does not locate, and `:at` tries its next capture.
- Rows publish their ranges: two matches that bind equal values in one node are two rows, where today's row key would fold them.
- A zero-width match records the source offset where it occurs; a match in empty prose records nothing, so its capture does not locate.
- `:focus` keeps today's search and applies only when a finding locates at a node; a value capture's range is never moved.

No std rule, parity case, CLI test or henia std rule uses a named group today, so this changes no shipped output; a project rule with an unanchored named group gains a row per further match.

Findings deduplicate by file, position, rule and message, as today. Every clause of a rule carries the same message and locates at a value capture of its match, which opens with the negation, so several clauses that match one contrast report once. Two contrasts in one paragraph stay two findings.

## Rule catalogue

Presence rules report each match, at the sentence or at a value capture of the match. Density rules group per file, need `min-words` (default 300) `:prosewords`, and report when the rate passes `max`, or falls below `min` for `cv`.

| Rule | Kind | Match | Param default | Source |
|------|------|-------|---------------|--------|
| `salience-flag` | presence | sentences matching `^this (matters\|is important)\b` | | guide §4, 116x |
| `importance-frame` | presence | headings or sentences opening `Why .+ matters` | | guide §4, 92x |
| `signpost` | presence | `here's (the part\|what\|why)`, `the honest answer is` | | guide §4 |
| `recap-marker` | presence | sentence opening `in short\|in summary\|to sum up\|tl;dr` | | guide §4, Pangram |
| `stock-validator` | presence | `you're (absolutely\|completely) right`, `great question` | | guide §3 |
| `cleft-antithesis` | presence | `what matters is not .+ but` | | guide §1 |
| `fragment-antithesis` | presence | adjacent sentences `X.` then `Not Y.` | | guide §1 |
| `countdown` | presence | `No X. No Y. Just Z.` across adjacent sentences | | guide §1 |
| `corrective-antithesis` | density | paragraphs matching Appendix L patterns 1-4, exclusions from `data` | calibrated | guide §1; Paech et al. App. L |
| `additive-antithesis` | density | paragraphs matching Appendix L pattern 5 or `not only … but also` | calibrated | guide §1; Paech et al. App. L |
| `rather-than` | density | `rather than\|instead of` | calibrated | guide §1, Zamaraeva 2019 human papers |
| `postposed-negation` | density | `,\s+not\s+…` | calibrated | guide §1, Zamaraeva |
| `concessive-pivot` | density | sentence opening `While .+,` | calibrated | guide §1 |
| `caveat-marker` | density | lexicon `data.caveats` | calibrated | guide §5 |
| `bullet-density` | density | `item` nodes with a paragraph child | calibrated | guide §6 |
| `em-dash` | density | `—` in `:prose` | calibrated | guide §8 |
| `tricolon` | density | 3-item lists | calibrated | guide §6 |
| `sentence-rhythm` | density | `cv :prosewords` over sentences | calibrated `min`, min-sentences 8 | guide §6 |
| `overrep` | over-representation | each `data.baseline` word, `(word ?w)` per sentence | ratio 10, min-count 3 | Paech et al. §3 |

"Calibrated" means the `prose-baseline` pipeline sets the threshold from pre-2022 human text: Rust RFCs, Python PEPs, Go design docs, Kubernetes KEPs and the human texts of HAP-E, at a high percentile per source, so that few human documents are flagged. The defaults in the module are its output.

`tricolon` counts lists of exactly three: its first item is not preceded by a comma, so `green, blue, and gold` inside a four-item list does not match.

A density rule has this shape:

```sq
(rule rather-than
  :message "{@f.path} uses \"rather than\" {@r.2} times per 1,000 words; at most {$max}"
  :at @f
  :related @s
  (file :prosewords (>= $min-words)
    (sentence :prose /(?i)\b(?:rather than|instead of)\b/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

Adjacent-sentence rules use `.` between sentences, which a prose paragraph holds as consecutive children; a crossing span follows them, so `(paragraph (sentence) .)` does not pin the last sentence:

```sq
(rule countdown
  :message "a countdown of fragments; say what it offers"
  (paragraph
    (sentence :prose /(?i)^no\s/) @s
    . (sentence :prose /(?i)^no\s/)
    . (sentence :prose /(?i)^just\s/)))
```

## Appendix L port

Paech et al. Appendix L gives five regexps for the "not x, but y" family. The `regex` crate has no `(?!…)`, so each becomes a positive pattern with named groups plus `not` clauses over `data` tables. All run on paragraph `:prose`, since most cross a sentence boundary. Each opens with `\b(?<neg>…)`, the negation at a word boundary, where the clause's value capture and so its finding start; `cannot` therefore holds no `not`. Every clause of a rule carries the same message.

| # | Rule | Positive pattern after `\b(?<neg>head)` | Exclusions | Positive probe | Exclusion probe |
|---|------|-----------------------------------------|------------|----------------|-----------------|
| 1 | `corrective-antithesis` | head `\w+n['’]t\|not\s+(?:just\|only\|merely\|because)`, then `\s+[^.;:?!…]{1,100}?[.;:?!…]\s*(?:it\|they\|you)(?:['’](?:s\|re\|m))?\s+(?<next>[a-z]{2,}(?:[a-km-z][a-z]\|l[a-xz]))\b` | `next` in `restart-stops` or `restart-verbs`; `-ly` restarts fail the pattern itself | `It isn't a bug. It's deliberate design.` | `It isn't hard. You still need practice.` |
| 2 | `corrective-antithesis` | head `\w+n['’]t\|not`, then `\s+(?:just\|only\|merely)?\s*[^—–.?!…]{1,80}?(?:[—–]\|\s-{1,2}\s)\s*\w+(?:['’]\w+)?\s+` | none | `This isn't about speed — it's about trust.` | `It's not fast, and it is cheap.` |
| 3 | `corrective-antithesis` | head `wasn['’]t\|weren['’]t\|isn['’]t\|aren['’]t\|ain['’]t\|not`, then `\s+(?<after>[a-z]+\|[^a-z\s]\w*)\b[^.;:?!…]{0,120}?[.;:?!…]\s*(?:it\|they\|you\|that)(?:\s+(?:was\|were\|is\|are)\b\|['’](?:s\|re\|m)\b)` | `after` in `time-units`, or `with`, `even` | `It wasn't the rain. It was the silence.` | `It wasn't even close. It was over.` |
| 4 | `corrective-antithesis` | head `no\s+longer`, then `\s+(?:just\|only\|merely)?\s*[^.;:?!…]{1,120}[.;:?!…]\s*(?:it\|they\|you)\s+(?:is\|are\|was\|were)\b` | none | `It is no longer a tool. It is a teammate.` | `We no longer ship it.` |
| 5 | `additive-antithesis` | head `wasn['’]t\|weren['’]t\|isn['’]t\|aren['’]t\|ain['’]t\|not`, then `\s+(?:just\|only\|merely)?\s*[^.?!…]{1,80}?[,;:—–-]\s*but\s+(?<next>\w+)\b` | `next` is `I` | `The fix is not a patch, but a redesign.` | `I did not want to go, but I went.` |

The probe columns test one clause each, in the library. A module's `### Passes` examples must pass every clause of the rule: `It's not fast. It is cheap.` passes clause 2 and matches clause 3, as a corrective antithesis should.

The patterns are case-insensitive except for the groups an exclusion reads, which are case-sensitive:

- `next` in pattern 1 binds a lowercase word of four letters or more up to an apostrophe, so `aren't` binds `aren`. The table holds what the group can bind.
- `after` in pattern 3 binds a lowercase word, or a word that does not start in lowercase. `It wasn't Monday. It was Tuesday.` reports, and so does `It wasn't EVEN close. It was over.`, since the tables hold lowercase words and compare exactly.
- `next` in pattern 5 compares with `I` exactly.

Pattern 3 differs from the paper's in one more place: the span after `after` may be empty. Otherwise `not even. It was` matches with `after` bound to `eve`, and the `even` exclusion never sees its word.

Tables: `restart-verbs` (were, wasn, weren, aren; the shorter forms cannot fill a four-letter group); `restart-stops` (when, then, but, and, yet, right, normal, true, sure, only, still, rarely, already, wrong, want, just, couldn, could, saw, started, remember, struggled, watched, goal, took, kept, reminded, time, have, acted, smiled, think, give, grab, gave, turn, justify); `time-units` (minute, minutes, hour, hours, day, days, year, years, second, seconds).

## Appendix fixtures

Each fixture is the row's Original cell of the guide's appendix without the table's quotes; rules run with `min-words=0` and the threshold at 0.

| Row | Rule |
|-----|------|
| 1, 3, 8, 10, 20 | `rather-than` |
| 2, 4, 5, 9, 13, 30, 31 | `postposed-negation` |
| 11, 23 | `tricolon` |

Rows 6, 7, 12, 14-16, 18, 19, 21, 22, 24-29 and 32 have no lexical signal or are non-goals; 17 belonged to the dropped `animate-inanimate`; 33 and 34 are typesetting, `range-hyphen` and `bold-run-in-head` in `std/typeset`; 35 describes markup its cell does not contain.

## Over-representation

After Paech et al. §3: ρ(w) is the rate of `w` in the file over its human rate.

```sq
(rule overrep
  :message "\"{?w}\" appears in {@r.2} sentences per 1,000 words, over {$ratio}x its baseline of {?h}"
  :at @f
  :related @s
  (row :table baseline :key ?w :value ?h)
  (file :prosewords (>= $min-words) (sentence :prose (word ?w)) @s) @f
  (group ?w ?h @f
    (rate @s @f @r (> (* ?h $ratio)))
    (count @s @n (>= $min-count))))
```

The rule counts sentences that contain the word, and the baseline is a word frequency: occurrences per 1,000 words of human text. A word used twice in one sentence counts once, so the rule's rate never exceeds the word's frequency in the file and the comparison errs toward silence. `min-count` stands in for the paper's "at least 3 independent prompts". With the default empty table the rule matches no row. A project fills `[lint.config.overrep.baseline]` from a corpus of its genre.

## Per-rule params

`params` in module frontmatter holds scalars, which apply to every rule, and maps keyed by rule id, which layer over them for that rule, as `Header` already reads meta keys (`header.rs:19`). Density defaults live there, so `[lint.config.rather-than] max` overrides one rule.

## Semantic rules

```sq
(rule exemplar-echo
  :message "sentence is {@score.percent} similar to the exemplar \"{?e}\""
  :at @s
  :score @score
  :method cosine
  (row :table exemplars :value ?e)
  (sentence :prose (similar ?e $threshold @score)) @s)

(rule recap-echo
  :message "closing paragraph is {@score.percent} similar to {@earlier}"
  :at @last
  :related @earlier
  :score @score
  :method cosine
  (section
    > (paragraph :prose ?t :prosewords (>= $min-words)) @earlier
    > (paragraph :prose (similar ?t $threshold @score)) @last .))
```

`data.exemplars` is seeded from the appendix's Original column; `threshold` defaults to 0.8 for `exemplar-echo` and 0.85 for `recap-echo`, `min-words` to 12. Both rules name `:prose`, so they run over the prose tree and locate at a sentence or paragraph. Their module carries no Markdown examples, since `satz lint test` runs with semantic evaluation off; library tests run them with a test `Embed`, as `lint/tests.rs` does for `semantic-content`.

## Known hits on the guide

Over the guide's prose, `rather-than` hits lines 98, 132 and 244 and `postposed-negation` lines 222 and 292. These sourced-baseline rules report on the guide by design; AC-23 pins them, with `additive-antithesis` on the citation title at line 297 (`Not X, but When`).

---

## Complexity

| Dimension | Before | After | Delta |
|-----------|--------|-------|-------|
| sq node types | 18 | 21 | `sentence`, `emphasis`, `strong` |
| sq keys | 10 text keys | Plus `prose`, `prosewords`, `lead` | Three keys, typed per node |
| Aggregates | 5 with `join` | 7 | `rate`, `cv` |
| Aggregate filter operands | number, param | Any comparison expression over group keys | Reuses `Expr` |
| Value forms compared with a variable | `after`, `before`, `contains`, `covers`, `within`, `near`, `overlap`, `similar` | Plus `word`, which also takes a string | One form |
| Regexp group bindings | First match | Every non-overlapping match | Rows may multiply |
| Locatable captures | Node captures | Plus value captures on `:prose`, at their match | `:at`, `:related` |
| Trees per lint run | 1 | 1, or 2 with a prose rule enabled | A second parse on request |
| Optional crate dependencies | `model2vec-rs` | Plus `sentencex` | One, behind `prose` |
| Std modules | 4 | 6 | Two, default off |
| Module frontmatter keys | `description`, `params`, `data` | Plus `default` | One key |
| Lint inputs | Files, directories | Plus stdin | One |

---

## Verification

### Test Cases

| Test | Validates | Expected |
|------|-----------|----------|
| Parity and CLI suites, no prose rule enabled | INV-1 | Unchanged output but for the `satz lint test` totals |
| Existing std examples with no `enable` | INV-2 | All pass; no `std/prose` rule reports |
| `--enable std/prose-semantic`, semantic off | INV-3, AD-9 | Exit 2, no download |
| `rg -n 'sentencex\|markdown' crates/satz/src/query crates/satz/src/lint` | INV-4 | Only the module loader's Markdown use |
| `cargo tree -p satz -e normal --no-default-features` | INV-5 | No `sentencex` |
| `(rate @m @f @r (> ?x))` with `?x` outside the keys | INV-6 | `ReadError` naming `?x`, with caret and hint |
| Focus on a regexp group after `Ünïcode`, and on a decoded `&mdash;` | INV-7 | Byte column 33; the whole entity |
| Plain and prose trees of the CLI corpus | INV-8 | Equal text, position and origin per existing node |
| `**Note.** This matters.` and `**This matters. This matters.**` | AD-2, AD-21 | Two sentences each |
| `Say less... [This matters](note.md).` | AD-2 | Two sentences |
| Appendix rows of AC-22 | FR-18 | Originals report, Revised wordings pass |
| The guide with defaults | AD-11 | Only the recorded sourced-baseline and line-297 hits |

---

## Design Notes

- Quoted-span removal ignores single quotes, which double as apostrophes.
- `(word x)` treats a multi-word entry as a phrase: word boundaries at both ends, any whitespace between its words.
- A density finding points at line 1, column 1 of its file; its related locations carry the hits.
- A span that crosses a sentence boundary follows the paragraph's sentences among its children, so `(sentence (strong))` misses it and `(paragraph (strong))` finds it; its `:node` order follows the sentences, its `:position` is exact.
- sentencex's `en` rules also split text in other Latin-script languages, with English abbreviations; a `language` setting is left for the scope that adds non-English rules.

## Typeset

`std/typeset` holds conventions of setting text, American English after *The Chicago Manual of Style* (17th and 18th editions), cross-checked against Bringhurst, Tschichold's *Penguin Composition Rules* and Butterick's *Practical Typography*. A convention holds whoever writes, so each rule is a presence rule and none is calibrated; frequency questions stay in `std/prose`.

| Rule | Reports | Basis |
|------|---------|-------|
| `bold-emphasis` | `strong` in a paragraph, not leading, or in a table's body row | CMOS 7.50; Tschichold; Bringhurst 6.5.3 |
| `bold-run-in-head` | `(strong :lead "true")` in a paragraph | Tschichold and Bringhurst set run-in heads in italics |
| `stacked-emphasis` | `strong` in `emphasis` or the reverse | Butterick; Bringhurst 3.5.1 |
| `long-emphasis` | a span over a sentence of four or more words, or across sentences | CMOS 7.50 |
| `caps-emphasis` | a capitalized word of the `caps-words` table; RFC 2119 keywords are not in it | CMOS 7.48; Butterick |
| `range-hyphen` | a hyphen between two numbers, dates and three-part numbers aside | CMOS en dash; Tschichold |
| `dash-substitute` | ` - ` or `--` between words | CMOS em dash; Bringhurst |
| `spaced-em-dash` | an em dash beside a space | CMOS American style |
| `heading-period` | a heading ending in a period | CMOS |
| `stacked-marks` | `?!`, `!?`, `!!`, `??` | CMOS Q&A |
| `ellipsis` | three typed periods | CMOS; the single glyph `…` |

Left out: straight against curly quotes and two spaces between sentences, which renderers decide; underlining and small caps, which Markdown cannot express; and punctuation inside closing quotes, since technical prose quotes literal strings.

