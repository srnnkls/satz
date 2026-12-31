# Measurements for std/clarity and slop

Own measurements of 2026-12-31, unpublished. The rules are in
`crates/satz/std/clarity.md` and `crates/satz/std/ai-text.md`, the scripts in
`scripts/`.

## Texts

Fourteen groups, split by a hash of the source into one half for writing rules and
one for the final figures. Repository documents are one per repository.

| Group | Texts (final half) | What |
|---|---|---|
| docs-human | 350 | design documents and manuals from before 2022 |
| readme-human, repo-human | 200, 214 | READMEs and other repository documents from 2022 or earlier |
| wiki-, web-, paper-human | 200 each | encyclopedia articles, web pages, biomedical and other papers |
| pr-human | 350 | pull request descriptions |
| repo-o4, repo-o5 | 182, 274 | repository documents credited to Claude Opus 4.x, and to Opus 5 or Fable 5 and later |
| pr-o5 | 237 | pull request descriptions credited to Opus 5 and later |
| lamp, lampnf | 473, 169 | AI drafts before and after an expert edited them (LAMP), fiction and other |

Commit credits name the tool, so a person may have written or edited part of a
document.

## Share of files with a finding (%), final half

```text
files with a finding, %     docs-h   readme-h     repo-h     wiki-h      web-h    paper-h       pr-h    repo-o4    repo-o5      pr-o5 lampnf-pre lampnf-pos   lamp-pre  lamp-post
additive-opener               23.7        4.0        6.1        7.5        6.5       17.0        1.1        0.5        0.0        0.0        3.0        2.4        0.4        0.4
bare-comparison                8.0        0.5        1.4        1.0        3.0        4.0        1.4        1.6        1.5        0.4        0.0        0.0        0.6        1.1
chat-residue                   0.0        0.0        0.0        0.0        0.5        0.0        0.0        0.0        0.0        0.0        0.0        0.0        0.0        0.0
comma-tail                     2.0        0.5        1.4        0.5        0.5        0.0        0.0        0.5        0.0        0.0       10.7        5.9       10.1        5.1
ease-word                      3.7        4.0        6.5        0.0        4.5        0.0        0.6        0.0        0.0        0.0        0.0        0.0        0.0        0.0
interrupted-sentence           8.3        4.0        3.3       13.5        6.0       16.0        0.6       15.4       21.9        6.3        1.8        2.4        0.4        0.6
link-text                      2.0        7.5        9.8        0.0        0.0        0.0        5.1        0.0        0.0        1.3        0.0        0.0        0.0        0.0
long-paragraph                10.9        1.5        3.3       38.0       12.0       79.0        0.3        0.5        6.6        3.0       99.4       89.3       96.6       84.6
long-sentence                 32.3        8.5       15.0       49.0       22.0       51.5        4.3       15.4       27.7       12.7        1.8        1.8        1.5        2.5
packed-cell                    0.3        0.5        0.5        0.0        0.0        0.0        0.0        1.1       10.6        0.8        0.0        0.0        0.0        0.0
packed-item                    9.4        2.5        5.1        0.0        1.0        0.0        2.3        7.1       13.1        8.0        0.0        0.0        0.0        0.0
packed-sentence               12.9        8.0        5.1       27.5        6.5       39.0        2.9       36.3       46.4       20.3        1.2        1.2        0.4        0.8
praise-word                   15.7        7.5       11.2        5.5       12.5       10.5        3.4        9.9        1.5        0.8       23.7       20.1        1.3        2.1
stacked-hedge                  6.0        0.5        1.9        0.0        0.5        1.5        0.3        0.0        0.0        0.0        0.0        0.0        0.0        0.0
unnamed-source                 0.0        0.0        0.0        0.5        1.0        2.0        0.0        0.0        0.0        0.0        0.0        0.0        0.0        0.0
wordy-phrase                  54.0       20.0       34.1       29.0       24.0       27.0        5.1        1.1        1.8        0.4        3.6        6.5        0.0        0.6
```

After the first figures from this half were known, four rules were dropped, two
were made narrower and two limits were raised. The reasons came from the
revision tests, the votes and from reading hits, some of them in this half. The
figures above are therefore not a clean test of the final rules, though no
change aimed at a higher or lower rate.

## What separates current AI documents

Median per 1,000 words in human documents against Opus 5 documents:

| | Human | Opus 5 |
|---|---|---|
| semicolons | 0 | 7.2 |
| brackets | 6 | 16.5 |
| colons | 3 to 5 | 13.5 |
| negations | 7 to 12 | 20 |
| "this" with a noun | 8 to 13 | 3.5 |
| "for example" | 0 to 2 | 0 |

A list of plain-language phrases ("in order to", "note that") finds human
documentation far more often than Opus documents: 34% against 1.8%.

## Votes and ratings

Pairs of answers to one question whose lengths differ by at most about 25%. The
figure is the share of pairs that the answer *without* the finding wins, one
vote per question; .50 means no link. Votes come from 31,307 Stack Exchange
answers of 100 words or more, ratings from 15,934 answers of language models
(HelpSteer2).

| Rule | Votes | Helpfulness | Coherence |
|---|---|---|---|
| long-paragraph | .62 [.58, .65] | .73 [.62, .83] | .89 [.78, .98] |
| praise-word | .55 [.52, .59] | .51 [.46, .57] | .49 [.42, .56] |
| long-sentence | .54 [.52, .56] | .51 [.40, .62] | .64 [.52, .76] |
| packed-sentence | .53 [.48, .58] | .45 [.29, .61] | too few |
| interrupted-sentence | .50 [.46, .53] | too few | too few |
| additive-opener | .50 [.45, .55] | .51 [.44, .57] | .46 [.37, .55] |
| wordy-phrase | .50 [.48, .52] | .52 [.47, .57] | .48 [.42, .55] |
| ease-word | .49 [.45, .54] | too few | too few |
| stacked-hedge | .48 [.40, .55] | too few | too few |
| bare-comparison | .48 [.43, .52] | too few | too few |
| packed-item, limit 60 | .46 [.42, .49] | .52 [.44, .60] | .46 [.36, .56] |
| "Note that" and similar openers (dropped) | .45 [.41, .49] | .48 [.38, .58] | .44 [.33, .56] |

The figure for `packed-item` comes from lists as such. Against an answer with a
list, one without wins only .46 of the pairs on votes, .38 on helpfulness and .34
on coherence. Among answers that all have a list, a long item makes no
difference: .50 [.43, .56] at 60 words.

About forty intervals without a correction for multiple tests, on observational
data. Votes also reflect correctness and timing. Answers seldom pack sentences
the way Opus documents do, so the missing link for `packed-sentence` says
little about such documents.

## Score and marks

Within each group the `ai-wording` score and the marks per 1,000 words
correlate between -0.18 and 0.17. `slop` needs a score above 40 and 2 marks per
1,000 words. On documents of 100 words or more from repositories that never
trained the score, at most three per repository:

| | Files | ai-wording | slop |
|---|---|---|---|
| Opus 5, Fable 5 and later | 457 | 97.4% | 31.5% |
| Opus 4.5 to 4.8 | 225 | 93.3% | 23.6% |
| Human, 2022 or earlier | 317 | 0 | 0 |

With the first limits (60 words per item, 25 per cell) and the four dropped rules
`slop` reported 57.8% and 40.9%.

## Revision tests

Corrected later: the readers below are language models, and models prefer
rewrites that people reject ([hints that help](../Explainable%20slop%20score%20and%20hints/hints_that_help.md)).
The rankings say nothing about human readers. `slop` now counts other marks, see
[the newer measurements](../Explainable%20slop%20score%20and%20hints/measurements.md).

Ten documents credited to Opus 5 from the final half, revised by language models
in four ways. All revisers had the same goal: the reader finds and understands
what they need fastest, and nothing is lost.

| Version | Made from | Linter | Words | Findings |
|---|---|---|---|---|
| original | | | 6,008 | 31 |
| A | original | yes | 6,162 | 3 |
| B | original | no | 6,351 | 17 |
| C | B, second pass | yes | 6,373 | 8 |
| D | B, second pass | no | 6,365 | 16 |

Findings are those of the 16 final rules with the first limits. No version lost a
number, link or code span. The AI score stayed between 103 and 105 on average in
every version.

Two readers, also language models, ranked the versions of each document with
random labels and without knowing their origin.

| Comparison | Reader 1 | Reader 2 |
|---|---|---|
| A against original | 10 : 0 | 10 : 0 |
| B against original | 10 : 0 | 10 : 0 |
| B against A | 10 : 0 | 10 : 0 |
| C against B | 6 : 0, 4 identical | 6 : 0, 4 identical |
| D against B | 6 : 0, 4 identical | 6 : 0, 4 identical |
| C against D | 6 : 3, 1 identical | 5 : 4, 1 identical |

Most margins were called slight.

- Working through findings is worse than revising the whole document. The
  reviser with the linter mended the passages it was shown and little else.
- After a full revision the linter still helps, about as much as another plain
  pass. The two fix different things: C won where sentences were overloaded, D
  where text stood in the wrong place.
- In both linter passes the revisers judged every finding on a sentence worth
  acting on: 20 of 20 in A, 8 of 8 in C. Findings on list items and table cells
  were right in 9 of 10 in A and in 4 of 9 in C, where short sentences followed
  one line of thought. The limits are now 80 and 40 words instead of 60 and 25.

Readers and revisers come from one model family and may share its taste. Nobody
has tested the rules with human readers.

## Dropped after measuring

| Candidate | Why |
|---|---|
| three negations close together | 0 of 7 findings right in the revision test: plain "no X, no Y, no Z" lists read well |
| verbless fragments ("No new dependencies.") | half the hits had a verb the pattern did not know, the rest read well |
| "Note that" and similar openers | votes lean the other way; current models do not write them |
| "This guide explains" | too few cases to test; both blind readers praised an opening that states the purpose |
| "it is easy to" | other sense in 4 of 10 hits ("easy to start two workers by accident"); instructions such as "you can simply" stayed |
| density of "X, not Y" | gives no places to fix, and a reviser evaded it with a synonym |
| a section without an example | records and plans need none |
| headings as questions, hidden verbs, absolutes, intensifiers | hits read well |

## Speed

On 150 documents: 6 ms per file for `std/clarity`, 6 ms for `slop`, 10 ms for
both, and 5 ms for `ai-wording` alone, after 1.5 ms for loading and parsing.
