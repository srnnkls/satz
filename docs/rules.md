# Std rules

satz embeds four lint modules whose rules run by default under
[`satz lint`](lint.md), and these opt-in modules on prose:

- [`std/prose`](#prose) and `std/prose-semantic` on the patterns of LLM prose
- [`std/cohesion`](#cohesion) on sentences that do not connect
- [`std/clarity`](#clarity) on sentences a reader has to unpack and words that
  say nothing
- [`std/terms`](#terms) on terms made up in the text, which a reader can't look up
- [`std/document`](#document) on the layout of a page: lists without an
  introduction, headings with a second part
- [`std/grammar`](#grammar) on who acts in a sentence, where it starts and what it
  takes as known
- [`std/typeset`](#typeset) on typesetting conventions
- [`std/ai-text`](#ai-text), a learned score for wording that reads like AI text
- [`std/vendor/gemini`](#vendor) on wording that only one vendor's models use

[Profiles](#profiles) turn on the rules for the habits of one model.

`[lint.config.<rule>]` in `satz.toml` sets their params and data,
`[lint.data]` adds words to their [tables](lint.md#dictionaries), `disable`
turns rules off and `enable` turns opt-in ones on.

| Module | Rules | Params and data |
|---|---|---|
| `std/structure` | `duplicate-heading`; define `repeated-heading` | |
| `std/duplicates` | `duplicate-content` | `min-words` (12) |
| `std/similarity` | `similar-content`, `semantic-content`; define `paragraph-at` | `min-words` (12), `similarity` (0), `containment` (0), `threshold` (0) |
| `std/links` | `outdated-reference` | `outdated` table, empty |
| `std/prose`, off by default | see [Prose](#prose) | `min-words` (300), a threshold per density rule |
| `std/prose-semantic`, off by default | `exemplar-echo`, `recap-echo` | `threshold` per rule, `exemplars` table |
| `std/cohesion`, off by default | see [Cohesion](#cohesion) | `min-words` (300), a threshold per rule |
| `std/clarity`, off by default | see [Clarity](#clarity); defines `packed`, `interrupted`, `packed-items`, `packed-cells`, `tailed`, `additive`, `bare`, `unnamed`, `hedged`, `eased`, `coloned`, `dashed`, `negated`, `denied`, `announced`, `semicoloned`, `bracketed`, `absolute`, `imaged` | `min-words` (300), a `max` for each rule on length or on a rate, `wordy`, `images` and `praise` tables, [phrase tables](#phrase-tables) |
| `std/terms`, off by default | `unexplained-term`, `padding-noun`, `coined-terms`; defines `coined` | `min-words` (300), `min-places` (2) and `max` (1) for `coined-terms`, `abstract`, `alone` and `established` tables, [phrase tables](#phrase-tables) |
| `std/opacity`, off by default | `opaque-phrase`, see [Opaque phrases](#opaque-phrases) | `min-score` (0.5) |
| `std/document`, off by default | see [Document](#document) | `min-words` (300), `max` for `bare-section` and `split-heading`, `plain` table |
| `std/grammar`, off by default | see [Grammar](#grammar); defines `acting`, `consequence`, `absent`, `unmet`, `joined`, `unchanging` | `min-words` (300), `min-places` (2), a `max` for each habit, `act`, `person`, `det`, `takes`, `unchanging` and `familiar` tables |
| `std/typeset`, off by default | see [Typeset](#typeset) | `caps-words` table |
| `std/vendor/gemini`, off by default | see [Vendor](#vendor) | `min-words` (300), `min-places` (2), a `max` for each habit, `ensured`, `emphatic` and `outlined` tables |
| `std/ai-text`, off by default | `ai-wording`, `slop` | `min-words` (100; 300 for `slop`), `max` (40), `marks` (11, `slop` only), `weights` table |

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

## Clarity

`std/clarity` finds passages that are hard to read or say little, and each of
its messages names one change. It is off by default; enable it with
`--enable std/clarity`. The two columns on the right give the share of
documents with at least one finding, among 214 repository documents from 2022
or earlier and 274 that Claude Opus 5 or Fable 5 and later helped write, one per
repository. The rules were written on other documents.

| Rule | Reports | Change | Human | Opus 5 |
|---|---|---|---|---|
| `packed-sentence` | four semicolons, colons, dashes or brackets in a sentence, or two semicolons | make it several sentences or a list | 5.1% | 46% |
| `interrupted-sentence` | 80 characters or more inserted into a sentence between dashes or brackets | finish the sentence first | 3.3% | 22% |
| `joined-colon` | a colon between two statements, in a file with more than 4.5 per 1,000 words | end the sentence there, or write how the two connect | 4.2% | 29% |
| `joined-dash` | a dash between two statements, above 2 per 1,000 words | end the sentence there, or cut what follows | 1.4% | 42% |
| `joined-semicolon` | a semicolon, above 5 per 1,000 words | make two sentences, or write how the two connect | 1.9% | 56% |
| `bracketed-remark` | a remark of three words or more in brackets, above 11.5 per 1,000 words | cut it, or give it a sentence of its own | 5.1% | 31% |
| `absolute-word` | a word of the `absolutes` table: "every", "never", "nothing", "exactly", above 4.5 per 1,000 words | keep it only where an exception would matter | 6.1% | 74% |
| `stock-image` | an image of the `images` table: "load-bearing", "lives in", "the gate", above 0.5 per 1,000 words and in two places | say what it stands for here, or use the plain form | 0.5% | 26% |
| `unseen-work` | a remark on the work on the text: "an earlier version of this section", "checked in this session" | say what holds now | 0 | 1.4% |
| `stacked-negation` | two negations in one sentence, above 3.5 per 1,000 words | say what does happen, or split them | 1.4% | 23% |
| `denied-alternative` | ", not Y" or ", never Y", above 1.5 per 1,000 words | keep what holds and drop the rest, unless a reader would expect it | 2.8% | 46% |
| `announced-claim` | a phrase of the `remarks` table: "the honest answer", "to be clear", "worth stating" | cut the remark and state the claim | 0 | 6.9% |
| `packed-item` | a paragraph of more than 80 words in a list item | split it, or explain below the list | 5.1% | 13% |
| `packed-cell` | more than 40 words in a table cell | one fact per row | 0.5% | 11% |
| `long-sentence` | more than 40 words | split it where the second statement starts | 30% | 53% |
| `long-paragraph` | more than 150 words | start a new one where the topic changes | 3.3% | 6.6% |
| `comma-tail` | a comment on the sentence at its end: ", a testament to" | cut it, or state the fact | 1.4% | 0 |
| `additive-opener` | "Additionally", "Furthermore" | cut it, or name the connection | 6.1% | 0 |
| `bare-comparison` | "significantly faster" in a sentence without a digit | give the measurement | 1.4% | 1.5% |
| `unnamed-source` | "studies show", "experts agree" | name the source | 0 | 0 |
| `stacked-hedge` | "may possibly" | keep one | 1.9% | 0 |
| `wordy-phrase` | a phrase of the `wordy` table | the short form it names | 34% | 1.8% |
| `ease-word` | "you can simply", "you can easily" | cut the word | 6.5% | 0 |
| `praise-word` | a word of the `praise` table: "robust", "seamless" | say what the thing does | 11% | 1.5% |
| `link-text` | "here", "read more" as link text | name the target | 9.8% | 0 |
| `chat-residue` | "Here's the updated README" | delete it | 0 | 0 |

The first eighteen rules find passages a reader has to unpack, which is how
current models write badly. The other ten find empty words. Models rarely write "in
order to" today and people do, so a list of plain-language phrases alone would
pass most AI text.

Eight of the rules watch for a habit: `joined-colon`, `joined-dash`,
`joined-semicolon`, `bracketed-remark`, `absolute-word`, `stock-image`,
`stacked-negation` and `denied-alternative`. Each keeps quiet until a file of at
least `min-words` (300) words uses the pattern more often than 95 of 100 human
documents, and then reports every place. Set `max` to 0 to see each use.

Most of these, `announced-claim` and `long-sentence` mark what readers object to. In
[SlopBench](https://arxiv.org/abs/2612.40127), readers of essays by Opus 4.8
quoted the sentences they disliked. On tasks held back for the test, the
patterns occur 1.4 to 2.7 times as often in quoted sentences as in the other
sentences of the preferred essays. For sentences with two or more marks the
factor is 2.4. For `interrupted-sentence` there was no difference, and the essays have no
remarks in brackets. Images chosen from documents alone mark sentences that are
quoted 1.6 times as often as others of their length. The phrases of
`announced-claim` were generalized after a first look at these tasks, where a
fixed list had 3.3; they now have 2.7.

Three of the rules agree with how readers voted. Of two Stack Exchange answers to
one question at similar length, the one with a paragraph over 150 words gets
fewer votes in 62% of the pairs, the one with a praise word in 55% and the one
with a sentence over 50 words in 54%. The other rules show no reliable link to votes, or occur too seldom to
tell. People who answer there use semicolons and absolute words without losing
votes. Single uses are fine, and the two rules are about the habit. They rest on style guides, on what expert editors cut and on reading
their findings, so treat them as questions about a passage.

Papers and encyclopedia articles run into the limits on length often; raise or
disable `long-paragraph` and `long-sentence` there. `bare-comparison`,
`unnamed-source` and `praise-word` ask for a fact that only someone who knows
it can supply, so leave the finding open when nobody does.

### Remarks on the work

`unseen-work` finds the plainest signs of work on a text, such as "an earlier
version of this section". In the log of a session they belong to the subject, so
disable the rule there. Its shares in the table come from 242 human documents and
287 by Claude 5.

### Phrase tables

Twelve rules read their phrases from tables. Except in `images`, an entry can hold
[slots](query.md#phrases):

| Rule | Table | Slots | An entry |
|---|---|---|---|
| `announced-claim` | `remarks` | `candid`, `grade`, `matter`, `telling`, `negated`, `must`, `told`, `concede` | `the {grade} {matter}` |
| `additive-opener` | `openers` | | `^additionally,` |
| `bare-comparison` | `comparisons` | `greatly`, `greater`, `improve` | `{improve} ... {greatly}` |
| `stacked-hedge` | `hedges` | `may`, `possibly`, `usually` | `{may} {possibly}` |
| `ease-word` | `ease` | `able`, `easily`, `simply`, `step` | `you {able} {easily}` |
| `absolute-word` | `absolutes` | | `every` |
| `stock-image` | `images` | | `load-bearing: needed` |
| `unexplained-term` | `abstract`, `settled`, `established` | `be`, `article`, `plain` in `settled` | `the {plain} {abstract}` |
| `padding-noun`, `coined-terms` | `abstract`, `verbal`, `established` | | `claims to` |
| `unseen-work` | `unseen-work` | `past`, `draft`, `text`, `once`, `worded`, `done` | `{past} {draft} of this {text}` |
| `unnamed-source` | `unnamed` | `lead`, `some`, `experts`, `assert`, `advise` | `{lead} {experts} {assert}` |

One word in a slot covers every phrase built on it. With "sobering" among the
grades, the rule finds "the sobering question", "the sobering answer" and 18
more:

```toml
[lint.data]
grade = ["sobering"]
openers = ["^also,"]
praise = ["delightful"]
images = { "north star" = "goal" }
```

`praise`, `wordy` and `images` hold plain words, without slots. The last two give
the form to write instead. `[lint.data]` adds to a
table in every rule that reads it, so a new remark also counts for
[`slop`](#slop). See [Dictionaries](lint.md#dictionaries) for how to remove
entries.

On documents credited to Claude that played no part in choosing the words, the
slots find 45 remarks in 45,610 sentences, where a fixed list found 23. In
157,764 human sentences they find 26 and the fixed list 29; these did help to
choose the words.

## Terms

While a model works, it gives names to what it deals with. In the text the name
stays and the explanation is missing. That is *focus leakage*: the writer's view
of the moment gets into a text for someone who never had it. `std/terms` looks for
such names. Enable it with `--enable std/terms`.

| Rule | Reports | Change | Human | Praised | Claude 5 | Claude 5.5 |
|---|---|---|---|---|---|---|
| `unexplained-term` | a made-up term the file does not explain: "the credit gate" | say what it is, or name the thing itself | 0.7% | 0.4% | 6.5% | 3.1% |
| `padding-noun` | an abstract noun after a word that does without it: "the endpoint surface" | write "the endpoints", or say what you mean by "surface" | 1.5% | 3.2% | 26% | 14% |
| `coined-terms` | two or more terms that only this file uses, above 1 per 1,000 words | name the things themselves | 0.7% | 0.4% | 23% | 7.4% |

The shares are of 460 human documents, 2,460 pages of praised documentation from
before November 2022, 565 documents by Claude 5 and 650 by Claude 5.5. 35% of the
documents by Claude 5 and 2.4% of the human ones have at least one finding.

All three rules look at 34 nouns, among them "gate", "path", "layer", "surface" and
"contract", and ask whether anyone else has used the term. The `established` table
holds 3,041 terms, each from ten or more of 6.8 million Stack Exchange posts on
software written by 2021. "The attack surface" is in 509 of these posts and passes.
"The endpoint surface" is in none. Add the terms your readers know:

```toml
[lint.data]
established = ["credit gate", "wire contract"]
```

The word before the noun decides between the first two rules. Editors of
documentation made the same choice. In the histories of 40 projects they cut the
noun more often after a word that stands alone in other texts. The shares are of
passages where an editor cut some noun:

| Share of nouns cut | The pair is in 100 posts or more | The pair is in none |
|---|---|---|
| The word almost never stands alone ("default value") | 19% | 34% |
| The word mostly stands alone ("endpoint surface") | 48% | 66% |

So `padding-noun` reports "the endpoint surface" and offers "the endpoint" or its
plural. Sometimes the sentence loses something without the noun. A wake budget is
not a wake, and then the text has to say what the budget is. `unexplained-term`
reports "the credit gate", where "the credit" would say something else. It passes a
term that the file explains, and one built on a noun that came up before.

Neither rule reports a term that links to a page. A real path, route or surface is
reported too, so leave those.

`coined-terms` looks at the whole file and lists the terms, whether the file
explains them or not. One is easy to live with. In number they make a language that
the reader has to learn first.

The same histories show where a noun is missing. Editors add one after a word that
can't stand alone, most of all after a name in code:
[Docker](https://github.com/docker/docs/commit/113d8e7a67) turned "the `join` pulls
several images" into "the `join` command pulls several images". No rule looks for
this, since most names without a noun are clear, as in "a `TypeError` is raised".

## Opaque phrases

`opaque-phrase` in `std/opacity` looks for phrases that leave a reader asking what
is meant: "the seam scan", "a calm reading surface", "toy-consistency defaults". The
rules in [Terms](#terms) look at 34 nouns. This rule looks at every word, with a
[model](lint.md#opaque-phrases) that learned from marked documents which phrases
readers stumble over. It needs `[lint.opacity]` and a model directory.

Say what the thing is, or name the thing itself. Names your readers know pass with a
higher `min-score` or an exception:

```toml
[lint.config.opaque-phrase]
min-score = 0.7
```

## Document

`std/document` holds rules on the layout of a page. It is off by default; enable
it with `--enable std/document`. The columns give the share of pages with a
finding: 303 pages of praised documentation, then the human and Claude documents
of the table [above](#clarity). The praised pages are the manuals and guides of
six projects that developers named among the best before November 2022. Twelve
more such sets served to set the limits.

| Rule | Reports | Change | Praised | Human | Opus 5 |
|---|---|---|---|---|---|
| `bare-section` | a section that opens on a bulleted list, a table or code, where more than 20% of the headings do | write a sentence before it that says what it holds | 0.7% | 18% | 54% |
| `split-heading` | a heading with a second part after a dash or colon, where more than 8% have one | keep the topic and move the rest into the text | 4.3% | 11% | 47% |
| `single-step` | a numbered list of one item | write a sentence, or indent the text between steps | 0.7% | 6.5% | 1.8% |
| `stacked-callout` | a `> [!NOTE]` or its like right after another | keep one and write the other as text | 0 | 0 | 0 |
| `invented-domain` | `mycompany.com`, `foo.org` and the like in code | use `example.com` | 0.3% | 0.5% | 0.4% |

`bare-section` and `split-heading` watch for a habit, as the rules of std/clarity
do. Their limits are what 95 of 100 praised pages stay under. A heading from the
`plain` table, such as "See also" or "Options", needs no sentence before its
list, and `[lint.data]` adds more:

```toml
[lint.data]
plain = ["^milestones"]
```

Praised documentation introduces what it lists. MDN and Google ask for a sentence
before code, and Microsoft for one before a table but not before a list. Steps
can follow a heading that names the task, so numbered lists do not count. A
changelog or the minutes of a meeting can do without the sentence as well, so
disable the rule there.

The other three report every place. They follow the style guides of Microsoft and
Google (`single-step`), GitLab and Red Hat (`stacked-callout`) and RFC 2606
(`invented-domain`).

## Grammar

`std/grammar` holds rules on the relation between the parts of a sentence, and
between a sentence and the text before it. It is off by default; enable it with
`--enable std/grammar`. The columns give the share of documents with a finding,
in the pages and documents of the tables above. The limits were set on others.

| Rule | Reports | Change | Praised | Human | Opus 5 |
|---|---|---|---|---|---|
| `acting-thing` | a thing with a verb for people: "the gate refuses", "the headers carry", above 0.75 per 1,000 words | say what happens, or who does it | 4.3% | 0.5% | 52% |
| `trailing-so` | a consequence at the end of a sentence: ", so the second call is free", above 2.25 | cut the ones a reader sees anyway, give the others a sentence | 6.3% | 2.3% | 32% |
| `absent-subject` | "nothing reads the file", "no job waits", above 1.5 | say what does happen | 1.0% | 2.8% | 26% |
| `unmet-noun` | "the gate" in a text that has mentioned no gate, above 3 | say which one, or introduce it | 0.3% | 7.0% | 16% |
| `joined-and` | a second statement with its own subject: ", and the client reads it", above 1.5 | give it its own sentence, or say how the two connect | 5.3% | 1.9% | 28% |
| `unchanged-state` | "stays", "remains", "unchanged", "as before", above 1 | cut it unless a reader would expect a change | 2.6% | 1.4% | 41% |
| `needless-own` | "the parser's own table" | cut "own" | 3.0% | 1.4% | 29% |
| `what-cleft` | "the lock is what keeps the order" | "the lock keeps the order" | 0.3% | 0.5% | 8.0% |
| `verdict-opener` | a sentence that opens "That is a" | join it to the one before, or cut the verdict | 3.0% | 0 | 8.4% |
| `missing-that` | "the file the parser reads" | "the file that the parser reads" | 11% | 2.8% | 25% |

The first six report a habit and need two places at least, `min-places`. Two of
the six habits in one document are rare among people: 3.3% of the praised and
0.9% of the human documents have them, against 58% of Claude's.

On texts written to the same brief, `joined-and` shows the largest difference: it
reports 15 of 33 by Claude and 3 of 40 by people. Readers of essays quote such sentences 1.3 times as often as
others of their length. For `unchanged-state` the two halves of the
essays disagree, so that rule rests on the count alone. `missing-that` follows Google's style guide,
which asks to keep the word. It passes a pronoun, as in "the file you chose".

The rules read a determiner, the words after it and the verb's `-s`, without a
parser. Past tenses and subjects without a determiner escape them. The verbs of
`acting-thing` are in the tables `act` and `act-plural`, the subjects it leaves
out in `person` and `person-plural`. `missing-that` knows the verbs of the table
`takes`, most of them in the third person. `unmet-noun`
leaves out the nouns of `familiar`, about 420 that people write "the" before
without introducing them, such as the browser or the caller. Add those of your
project in `[lint.data]`:

```toml
[lint.data]
familiar = ["ledger", "tenant"]
```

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

`std/ai-text` holds two rules on whole files. `ai-wording` scores the wording. Its `weights` table lists 2,500 words and word pairs. Each entry that
the file's prose holds adds its weight once, however often it occurs: positive
where language models use the word more than people do and negative where
people use it more. The rule reports a file of at least `min-words` (100)
prose words whose sum is above `max` (40), and its message names the words
the file holds that weigh 4 or more, except words of one to three letters. Enable it with `--enable ai-wording`; [`slop`](#slop) adds whether the text needs editing.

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
$ satz lint notes.md --enable ai-wording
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

### slop

`ai-wording` says that a file reads like AI text and leaves open whether that
is a problem. `slop` reports a file only if it also needs editing: its score is
above `max` (40), and it holds at least `marks` (11) marked passages per 1,000
prose words. Enable it with std/clarity and std/grammar, which name the places
and the edits:

```toml
[lint]
enable = ["slop", "std/clarity", "std/grammar"]
```

Twelve patterns count as marks, and the message gives the rate of each: joined
colons and dashes, stacked negations, denied alternatives, announced claims, long
insertions, sentences over 40 words, paragraphs over 150, things with a verb for
people, trailing consequences, absent subjects and stock images. Every mark counts
one. Weights fitted to readers' choices did no better, and a plain count can be
checked by hand.

| Which of two texts do people prefer? | Fewer marks | Lower wording score | Shorter |
|---|---|---|---|
| 107 pairs of essays by Opus 4.8, held back for the test | 93% | 95% | 93% |
| 47 of these pairs with a similar length | 86% | 91% | 86% |
| 2,599 pairs of essays by 87 models, similar length | 64% | 53% | |

The first two rows come from [SlopBench](https://arxiv.org/abs/2612.40127), five
readers per pair, and the third from the blind votes behind the
[Slop Index](https://huggingface.co/datasets/hgaddipati/slop-index). The marks
were chosen on the third row and on the other half of the first, so only the
first two rows are a test. They had been opened before the last four marks came
in, and the images were picked with the quotes from these essays in view. Three lists
of images picked from documents alone give 92 to 95% in the first row. Length and wording do as well there, and neither
tells a writer what to change.

The limit of 11 is what 95 of 100 human documents stay below. On repository
documents that did not train the wording score, `slop` reports 78% of 459
credited to Claude Opus 5 or Fable 5 and later, 68% of 225 credited to Opus 4.5
to 4.8 and none of 322 from 2022 or earlier.

The joined statements of `joined-and` do not count. With them `slop` would find a
little more and agree a little less with readers. The mark for unprepared nouns, `unmet-noun`, does not count either. Essays and web pages
by people hold many such nouns, and with them `slop` would report nearly every
essay that readers preferred.

The announced claims are those of the `remarks` table in std/clarity, and
entries added to it under `[lint.data]` count here too.

Edit the reported passages and leave the rest of the text alone. SlopBench had
the same model rewrite its essays: readers chose the rewrite over the draft in
27% of the readings, and language models as judges chose it in 94 to 100%. So let
a person compare the versions. No finding has to be closed: when the edit needs a
fact nobody has, or the reader does expect the alternative that a sentence
denies, leave it.

Leave the score alone as well. A model told to lower it swaps words without
helping the reader. After an edit, check that every number, name and condition is
still there and that none is new. No other rule should report more than before.

## Vendor

A rule goes by what it finds, since the edit is the same whoever wrote the text.
`std/vendor` holds the few rules for wording that the models of one vendor use in
documentation and others hardly do. So far that is Gemini. The columns give the
share of documents with a finding among 241 by people, 286 by Claude 5 and 106 by
Gemini, from repositories that did not help to set the limits.

| Rule | Reports | Change | Human | Claude 5 | Gemini |
|---|---|---|---|---|---|
| `emphatic-word` | a word of the `emphatic` table: "strictly", "significantly", "critical", above 4 per 1,000 words | cut it, or give the number or the rule behind it | 2% | 0 | 36% |
| `ensured-result` | "ensure", above 3 per 1,000 words | say what brings the result about | 3% | 0 | 18% |
| `outlined-document` | "This document outlines", "This guide provides a" | open with what the reader needs first | 2% | 2% | 22% |

## Profiles

A [profile](lint.md#profiles) turns on the rules for the habits of one generation
of models, at their usual limits:

```toml
[lint]
enable = ["std/profile/claude-5.5"]
```

| Profile | Models | Rules |
|---|---|---|
| `std/profile/claude-5` | Opus 5, Sonnet 5, Fable 5 and 5.1 | 30 |
| `std/profile/claude-5.5` | Opus 5.5 and 5.6, Sonnet 5.5, Haiku 5.5, Fable 5.2 | 24 |
| `std/profile/gemini` | Gemini, mostly as Jules | 8 |

Each rule in a profile reports at least 10% of the documents credited to these
models, at three times or more the odds of a human document. This was measured on
one half of the repositories and confirmed on the other. Rules without a place to
edit, such as `word-variety` and `ai-wording`, are left out.

Generations differ more than vendors do:

| Rule | Human | Claude 5 | Claude 5.5 | Gemini |
|---|---|---|---|---|
| `joined-dash` | 2% | 72% | 8% | 7% |
| `announced-claim` | 0 | 18% | 2% | 2% |
| `what-cleft` | 0 | 19% | 3% | 0 |
| `abstract-verb` | 1% | 9% | 15% | 1% |
| `joined-semicolon` | 3% | 57% | 50% | 7% |
| `acting-thing` | 0 | 56% | 56% | 2% |
| `praise-word` | 14% | 5% | 1% | 34% |
| `bold-run-in-head` | 33% | 88% | 76% | 93% |

A profile says which habits to look for. It can't tell who wrote a text. The
profile for Claude 5.5 finds as much in documents by Claude 5, and about a tenth
of that in human ones. For text of unknown origin, enable
[std/clarity](#clarity) and [std/grammar](#grammar).
