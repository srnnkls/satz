# Std rules

satz embeds four lint modules whose rules run by default under
[`satz lint`](lint.md), and five opt-in modules: [`std/prose`](#prose) and `std/prose-semantic`
on LLM prose patterns, [`std/cohesion`](#cohesion) on sentences that do not
connect, [`std/typeset`](#typeset) on typesetting conventions, and
[`std/ai-text`](#ai-text), a learned score for wording that reads like AI text.
`[lint.config.<rule>]` in `satz.toml` sets their params and data,
`disable` turns rules off and `enable` turns opt-in ones on.

| Module | Rules | Params and data |
|---|---|---|
| `std/structure` | `duplicate-heading`; define `repeated-heading` | |
| `std/duplicates` | `duplicate-content` | `min-words` (12) |
| `std/similarity` | `similar-content`, `semantic-content`; define `paragraph-at` | `min-words` (12), `similarity` (0), `containment` (0), `threshold` (0) |
| `std/links` | `outdated-reference` | `outdated` table, empty |
| `std/prose`, off by default | see [Prose](#prose) | `min-words` (300), a threshold per density rule |
| `std/prose-semantic`, off by default | `exemplar-echo`, `recap-echo` | `threshold` per rule, `exemplars` table |
| `std/cohesion`, off by default | see [Cohesion](#cohesion) | `min-words` (300), a threshold per rule |
| `std/typeset`, off by default | see [Typeset](#typeset) | `caps-words` table |
| `std/ai-text`, off by default | `ai-wording` | `min-words` (100), `max` (40), `weights` table |

Every std rule reports a warning. None edits files. The modules live in the crate's `std/`
directory as ordinary [modules](lint.md#modules), each rule with its Matches
and Passes examples, which `satz lint test` runs.

## duplicate-heading

A heading repeated in one document makes its anchors ambiguous. The rule
reports each repeat at its heading, with the first heading of the same text
in the same file as the related location. Headings compare by `:norm`, so
case and spacing do not matter; empty headings are left out.

```bash
mkdir -p docs
cat > docs/setup.md <<'EOF'
# Setup

## Install

## install
EOF
```

```console
$ satz lint docs/setup.md
docs/setup.md:5:4: warning [duplicate-heading] heading repeated; first occurrence on line 3
```

`(import std/structure)` brings in its define,
`(repeated-heading @first @repeat ?text)`, which matches each repeat with
the first heading of its text.

## duplicate-content

A paragraph of at least `min-words` words copied verbatim elsewhere in the
files linted together, in the same file or another. The rule reports each
later copy at its paragraph, with the first occurrence as the related
location. Paragraphs compare by `:norm`, and the text is the Markdown as
written, so two links with equal labels and different destinations differ.
Text marked `:dynamic` is left out.

```bash
cat > docs/a.md <<'EOF'
Run the formatter, the linter and the tests before every commit to the main branch.
EOF
cat > docs/b.md <<'EOF'
Run the formatter, the linter and the tests before every commit to the main branch.
EOF
```

```console
$ satz lint docs/a.md docs/b.md
docs/b.md:1:1: warning [duplicate-content] paragraph duplicates docs/a.md:1
```

## similar-content

A paragraph that repeats an earlier one in other words, by word shingles.
The rule compares each paragraph of at least `min-words` words with the
earliest earlier paragraph that reaches a threshold and reports it there:

- `similarity` is the Jaccard share of three-word shingles the two
  paragraphs have in common, as `(near …)` in [sq](query.md#values);
- `containment` is the share of the shorter paragraph's shingles the other
  holds, as `(overlap …)`, which catches a paragraph copied into a longer
  one.

Both are 0, and the rule silent, until set. Exact copies are left to
`duplicate-content`, and a paragraph found by Jaccard is not reported again
for containment. A finding carries the score, its method and up to five
shared phrases.

```bash
cat > docs/review.md <<'EOF'
# Review

Inspect every changed function and report concrete failures with enough context to reproduce the problem.

## Checklist

Inspect every changed function and report each concrete failure with enough context to reproduce it.
EOF
cat > satz.toml <<'EOF'
[lint.config.similar-content]
similarity = 0.3
EOF
```

```console
$ satz lint docs/review.md
docs/review.md:7:1: warning [similar-content] paragraph has 36.8% word-shingle jaccard with docs/review.md:3; shared phrases: changed function and; context to reproduce; enough context to; every changed function; function and report
```

## semantic-content

A paragraph that may say what an earlier one says, by cosine similarity
under a local Model2Vec model. It compares each paragraph of at least
`min-words` words with the earliest earlier paragraph whose cosine reaches
`threshold`. It runs only with `[lint.semantic]` enabled and a
`model_path`, and stays silent while `threshold` is 0:

```toml
[lint.semantic]
enabled = true
model_path = "/path/to/potion-base-2M"

[lint.config.semantic-content]
threshold = 0.5
```

A paragraph `similar-content` reports under its own config is left out, so a
pair is reported by one rule; see [Similarity](lint.md#similarity). A
finding carries the cosine score and the model, and its message asks for a
review of meaning and constraints: embeddings lose word order, so a negated
sentence can score higher than a paraphrase.

## outdated-reference

Names listed in the `outdated` table, each mapped to its replacement. The
rule reports every paragraph, heading and table whose text contains an
outdated name, ignoring case, located at the name's first occurrence in
any case. The text is the Markdown as written, so code spans and link
destinations count; code blocks do not.

```bash
cat > docs/models.md <<'EOF'
# Models

Use `legacy-model` for drafts; see [the notes](legacy-model.md).
EOF
cat > satz.toml <<'EOF'
[lint.config.outdated-reference.outdated]
legacy-model = "current-model"
EOF
```

```console
$ satz lint docs/models.md
docs/models.md:3:6: warning [outdated-reference] "legacy-model" is marked outdated; use "current-model"
```

## Prose

`std/prose` flags the patterns of LLM prose that text alone shows, after
the field guide on LLM speech tics. It is off by default. Turn it on with
`--enable std/prose`, with `[lint] enable = ["std/prose"]` or rule by rule,
by id. Its rules read [prose trees](query.md#prose), so code spans, markup
and double-quoted text are no instance of a pattern.

Presence rules report each instance, at the sentence or the match:

| Rule | Pattern |
|---|---|
| `salience-flag` | a sentence opening "This matters" or "This is important" |
| `importance-frame` | a heading or sentence framed "Why … matters" |
| `signpost` | "here's the part", "here's what", "here's why", "the honest answer is" |
| `recap-marker` | a sentence opening "In short", "In summary", "To sum up" or "TL;DR" |
| `stock-validator` | "you're absolutely right", "great question" |
| `cleft-antithesis` | "What matters is not X but Y" |
| `fragment-antithesis` | a short fragment, then "Not Y." |
| `countdown` | "No X. No Y. Just Z." |
| `challenges-formula` | a sentence opening "Despite its …" that names challenges |

Density rules judge a file by its rate per 1,000 prose words. They skip
files shorter than `min-words`. A finding points at the file and lists every
hit as a related location. Each default up to `overrep` is the 99th
percentile of the rule's rate in pre-2022 human documents (Rust RFCs, Python
PEPs, Go design documents, Kubernetes KEPs), taking the loosest of the four;
together these rules flag 1–5% of those documents. The rules from
`copula-avoidance` on were calibrated later on six sources of pre-2022 human
documents (design documents, READMEs, blogs), at the loosest 99th percentile,
2nd for `paragraph-rhythm`:

| Rule | Counts | Default |
|---|---|---|
| `corrective-antithesis` | paragraphs with "It's not X. It's Y.", Appendix L patterns 1 to 4 of Paech et al., "Antislop" (ICLR 2026, CC BY 4.0) | `max` 5.17 |
| `additive-antithesis` | paragraphs with "not X, but Y" or "not only X but also Y", Appendix L pattern 5 | `max` 3.18 |
| `rather-than` | sentences with "rather than" or "instead of" | `max` 6.7 |
| `postposed-negation` | sentences with "Y, not X" | `max` 5.17 |
| `concessive-pivot` | sentences opening "While …," | `max` 2.98 |
| `caveat-marker` | sentences with a word of the `caveats` table | `max` 12.73 |
| `bullet-density` | list items | `max` 91.05 |
| `em-dash` | sentences with an em dash | `max` 8.23 |
| `tricolon` | lists of exactly three | `max` 3.26 |
| `sentence-rhythm` | variation of sentence lengths, at least `min-sentences` (8) | `min` 0.4 |
| `overrep` | each `baseline` word, in at least `min-count` (3) sentences | `ratio` 10 over its baseline rate |
| `copula-avoidance` | sentences with "serves as", "stands as", "functions as" or "boasts" | `max` 1.75 |
| `participle-tail` | sentences ending on an "-ing" gloss, as ", ensuring …" | `max` 1.53 |
| `significance-claim` | sentences with a phrase of the `significance` table | `max` 0.6 |
| `stock-vocabulary` | sentences with a word of the `stock-words` table | `max` 6.7 |
| `abstract-verb` | sentences with "keeps", "leaves", "matters" or "belongs" | `max` 2.56 |
| `paragraph-rhythm` | variation of paragraph lengths, at least `min-paragraphs` (6) | `min` 0.36 |

`overrep` follows §3 of Paech et al.: it reports a word the file uses in
more than `ratio` times as many sentences per 1,000 words as its `baseline`
rate. The `baseline` table, a word and its occurrences per 1,000 words of
human text, holds 60 words that LLMs over-use; a project sets its own:

```toml
[lint.config.overrep.baseline]
delve = 0.002
tapestry = 0.004
```

`std/prose-semantic` needs `[lint.semantic]`. Then `exemplar-echo` reports a
sentence whose cosine similarity to a sentence of the `exemplars` table
reaches `threshold` (0.8), and `recap-echo` a section's closing paragraph
that close to an earlier paragraph of the section (0.85).

These thresholds flag outliers among human documents. Text a model writes
when told to sound human tends to score worse than the human text it
imitates, yet stays inside the human range, so a single rule seldom flags it.
A finding marks prose to revise, whoever wrote it.

## Cohesion

`std/cohesion` measures what each sentence carries over from the one before:
a shared content word, or a term that returns before the reader forgets it.
It is off by default; enable it with `--enable std/cohesion`. Every rule
judges a whole file of at least `min-words` (300) prose words and reports at
the file. The rules build on [`:carry`](query.md#prose), the share of a
sentence's content words the previous sentence holds, across headings, and
on `(gap …)` and `mattr`. Each default is the loosest 96.5th percentile, or
3.5th for `weak-carry`, of six sources of pre-2022 human documents; each rule
flags 0.4–1.3% of them.

| Rule | Measures | Default |
|---|---|---|
| `disjoint-sentences` | share of sentences sharing no content word with the one before | `max` 0.84 |
| `weak-carry` | mean `:carry` of the file's sentences | `min` 0.03 |
| `term-drift` | median number of sentences before a word of six or more letters returns | `max` 15 |
| `word-variety` | moving-average type-token ratio over `window` (50) words | `max` 0.87 |

## Typeset

`std/typeset` holds conventions of setting text in American English, after
*The Chicago Manual of Style* and Bringhurst's *The Elements of Typographic
Style*. A convention holds whoever writes, so every rule reports each
instance; none is calibrated. Bold has no place in running text. Enable the
module with `--enable std/typeset`.

| Rule | Reports | Convention |
|---|---|---|
| `bold-emphasis` | bold in a sentence or a table's body | emphasis through phrasing, italics now and then (CMOS 7.50) |
| `bold-run-in-head` | a paragraph or list item opening with a bold label | run-in heads in italics |
| `stacked-emphasis` | bold and italics on one span | one emphasis at a time |
| `long-emphasis` | emphasis over a sentence of four or more words, or across sentences | seldom as much as a sentence (CMOS 7.50) |
| `caps-emphasis` | a word of the `caps-words` table in capitals | not capitals for emphasis (CMOS 7.48) |
| `range-hyphen` | a hyphen in a range of numbers, dates and versions aside | an en dash for ranges |
| `dash-substitute` | a spaced hyphen or a double hyphen between words | a closed em dash |
| `spaced-em-dash` | an em dash with a space beside it | closed em dashes in American style |
| `heading-period` | a heading that ends in a period | no period after a heading |
| `stacked-marks` | `?!`, `!?`, `!!`, `??` | one mark |
| `ellipsis` | three typed periods | `…` |

## AI text

`std/ai-text` holds one rule, `ai-wording`, that scores the wording of a whole
file. Its `weights` table lists 2,500 words and word pairs. Each entry that
the file's prose holds adds its weight once, however often it occurs: positive
where language models use the word more than people do and negative where
people use it more. The rule reports a file of at least `min-words` (100)
prose words whose sum is above `max` (40), and its message names the words
the file holds that weigh 4 or more, except words of one to three letters. Enable it with `--enable std/ai-text`.

```bash
cat > notes.md <<'EOF'
# Notes

Afterward the crew kept the whole plan. The harder part sits elsewhere, and nobody was honest about it.

Perhaps the plan was sound, however it reads.
EOF
cat > satz.toml <<'EOF'
[lint.config.ai-wording]
min-words = 10
EOF
```

```console
$ satz lint notes.md --enable std/ai-text
notes.md:1:1: warning [ai-wording] the wording scores 49.2, above 40, and reads like AI text: nobody, and nobody, afterward, honest
```

The weights come from a logistic regression over 26,123 texts by models of
six vendors, the 23,436 human texts they were rewritten from, 1,612 documents
from public repositories and 41,033 more human texts from before ChatGPT. None
of the texts below was used to fit them. `max` decides how many human files
are reported by mistake:

| `max` | Human texts reported | Repository documents credited to Claude | Pull requests by Claude Opus 4.6 and later, 300 words or more | The same, 100 to 300 words |
|---|---|---|---|---|
| 40 (default) | 0.085%, 1 in 1,200 | 92% | 97% | 68% |
| 50 | 0.029%, 1 in 3,400 | 91% | 94% | 47% |
| 65 | 0.009%, 1 in 12,000 | 87% | 85% | 25% |
| 70 | 0.001%, 1 in 81,000 | 84% | 81% | 17% |

The human column counts 81,369 texts of 100 words or more, all written before
December 2022: web pages, news, encyclopedia articles, books, papers, blogs,
reviews, forum posts, court opinions, patents, repository documents and essays
by students and learners of English. At 70 a single one is reported, so the
true rate can be as high as 0.007%. Keep the default for a hint to the writer,
and set 65 or 70 for a check that blocks a merge.

The share reported at the default differs by kind of text:

| Text | Files of 300 words or more | Reported | Files of 100 to 300 words | Reported |
|---|---|---|---|---|
| Human design documents and manuals | 1,714 | 0.2% | 237 | 0% |
| Repository documents from 2024 or earlier | 548 | 0.5% | | |
| Human pull request descriptions | 932 | 1.7% | 7,959 | 0.4% |
| Human articles, stories and forum posts | 1,583 | 0.4% | 2,707 | 0.3% |
| Repository documents credited to Claude Opus 5 and later | 250 | 96% | | |
| Repository documents credited to Claude Opus 4.5 to 4.8 | 164 | 93% | | |
| Repository documents credited to Codex, Copilot, Cursor or Gemini | 59 | 93% | | |
| Pull request descriptions by Claude Opus 5 and later | 256 | 96% | 201 | 76% |
| Essays by Claude Opus 5 and later | 434 | 98% | 106 | 50% |
| Essays by GPT 5.6 to 6.2 | 532 | 84% | 428 | 64% |
| Essays by Gemini 3.8 and 4 | 619 | 82% | 188 | 45% |

The credited repository documents were added by a commit whose co-author line
names the tool, so a person may have written or edited part of them. They come
from repositories that the fit never saw. Long human pull requests are
reported most among the human groups; at 65 one of the 932 is left.

AI text scores higher the longer it is, so short files are missed more often.
Opus 4.5 is missed most among the Claude versions: 11 of 16 repository
documents are reported.

The score holds when form is taken out. On 250 words of plain sentences
without lists, headings, code or emphasis, the rule reports 88% of the
documents credited to Claude and 0.4% of the human ones. Projects that ban AI
text mostly keep scoring like people: in 2026 their median text is above 40 in
2 of 24 projects, against 40 of 71 random projects without a ban.

A finding says that a file reads like AI text. It does not show who wrote it,
and it names no single phrase to fix. A project that wants other words sets
its own table:

```toml
[lint.config.ai-wording]
max = 10

[lint.config.ai-wording.weights]
roughly = 6
nobody = 5.7
perhaps = -4.7
```
