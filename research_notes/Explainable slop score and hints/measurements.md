# Measurements for the slop rule

What the new `slop` rule and the five new rules of `std/clarity` rest on. The
scripts are in `scripts/`; they expect `WORK`, `REPO` and `SATZ` in the
environment. Texts of others, repository names and commits are left out.

## Data

| Source | What people did | Used for |
|---|---|---|
| [SlopBench](https://arxiv.org/abs/2612.40127), CC BY 4.0 | five readers per pair compared essays by Opus 4.8, 200 pairs, 50 tasks, and quoted sentences | 28 tasks to choose the patterns, 22 tasks once at the end |
| [Slop Index](https://huggingface.co/datasets/hgaddipati/slop-index), CC BY 4.0 | blind votes on which output "feels more like AI slop", 87 models | choosing the patterns; 10,405 pairs of essays on one prompt, 2,599 of them of similar length |
| 163 Markdown files from clean-up commits in 89 public repositories | committers without a model credit shortened or reworded documentation | choosing the patterns |
| LAMP, HelpSteer3, Arena | edits and preferences for older models | checked first; hardly any pattern tells the two sides apart, so left out |

The rate of a pattern is always per 1,000 prose words, read by satz.

## The old rule

`slop` asked for a wording score above 40 and two marks of nine clarity rules.
On the first SlopBench half it sides with the readers in 44% of the pairs. A coin
gets 50%.

## Patterns

The columns, from left to right:

- the share of essay pairs in which the text readers liked less has more of the
  pattern
- the rank correlation with the votes on 87 models
- the documentation files in which people's edits lowered or raised the rate
- the mean rate in 317 human documents from 2022 or earlier
- the mean rate in 457 documents credited to Opus 5, Fable 5 or later

| Pattern | Essays | Models | Edits: fewer / more | Human | Opus 5 |
|---|---|---|---|---|---|
| colon between statements | .80 | .26 | 46 / 39 | 0.5 | 4.0 |
| dash between statements | .82 | .33 | 27 / 27 | 0.1 | 3.3 |
| two negations in a sentence | .84 | .40 | 36 / 28 | 0.6 | 2.6 |
| ", not Y" | .84 | .16 | 20 / 23 | 0.2 | 1.4 |
| remark that vouches for a claim | .64 | .21 | 3 / 2 | 0.0 | 0.2 |
| long insertion | .48 | .37 | 29 / 9 | 0.2 | 0.7 |
| sentence over 40 words | .77 | .16 | 43 / 13 | 0.7 | 1.4 |
| paragraph over 150 words | .80 | .48 | 15 / 3 | 0.1 | 0.1 |
| two or more of the first five in a sentence | .87 | .37 | 29 / 21 | 0.1 | 1.5 |

The insertion here is 45 characters between dashes or 60 in brackets.
`interrupted-sentence` asks for 80.

Left out after the same check:

- semicolons: .86 on essays, and no link to the votes (−.09)
- three-part lists, hedges and long words: more common in the preferred essays
- "-ing" tails: more common in the preferred essays and in the models rated less
  sloppy, although editors of fiction cut them
- figures of speech for an argument ("load-bearing"): .71 and −.09, and the word
  list hits plain uses
- `packed-sentence`: .61 on essays, .08 on models. It stays a clarity rule.

## Weights

A logistic model with weights of zero or more, length as a control, fitted on
all three sources and cross-validated by task, lab and repository:

| Model | Essays | Essays, similar length | Models, similar length | Documentation |
|---|---|---|---|---|
| wording score alone | .845 | .843 | .534 | .51 |
| 26 patterns, fitted weights | .896 | .914 | .616 | .57 |
| 26 patterns, each counting one | .950 | .921 | .579 | .62 |
| six patterns kept in most refits, fitted | .870 | .918 | .606 | .56 |
| the same six, each counting one | .888 | .929 | .605 | .57 |

In these rows each pattern is divided by its spread. The shipped rule counts
passages as they are: .90, .93, .63 and .50. Leaving out any one of the eight marks moves the first
figure by .06 at most.

A model with free signs and 72 features reaches .96 on essays and .71 on all
model pairs. Weights of zero or more on patterns a rule can point at reach .92
and .66, or .94 and .67 with the wording score. That difference is the price of
findings that name a place.

## The held-back half

Rules and limits were fixed first. 107 pairs from 22 tasks, 95% intervals over
tasks:

| Measure | Agrees with the readers | 47 pairs of similar length |
|---|---|---|
| marks of the old rule | .65 [.51, .79] | .65 |
| eight marks | .92 [.83, .98] | .87 |
| wording score | .95 [.89, .99] | .91 |
| length | .93 [.85, .97] | .86 |
| old `slop`, reported or not | .54 [.50, .59] | .52 |
| new `slop`, reported or not | .63 [.56, .69] | .54 |

The new rule reports 95% of the rejected and 71% of the preferred essays, so as a
yes-or-no answer it says little between two essays by one model. The rate in the
message carries the information.

Sentences readers quoted as bad against unquoted sentences of the preferred
essays, 641 against 2,728:

| Mark | Quoted | Unquoted | Ratio |
|---|---|---|---|
| colon between statements | 8.1% | 4.2% | 1.9 [1.3, 2.8] |
| dash between statements | 9.0% | 4.1% | 2.2 [1.3, 3.8] |
| two negations | 6.6% | 3.5% | 1.9 [1.1, 2.7] |
| ", not Y" | 2.8% | 1.3% | 2.1 [1.4, 3.2] |
| remark that vouches | 3.7% | 1.1% | 3.3 [1.9, 7.3] |
| long insertion | 0.9% | 0.9% | 1.1 [0.4, 2.3] |
| over 40 words | 15.0% | 11.0% | 1.4 [1.1, 1.7] |
| any of them | 34.5% | 21.6% | 1.6 [1.4, 1.8] |
| two or more | 9.4% | 3.8% | 2.5 [1.5, 3.8] |

Two thirds of the quoted sentences carry no mark. Readers object there to
repetition, odd phrases and missing links, which no pattern finds.

After this test one exception was added: a colon or dash after a bold label does
not count. No essay of the test changed its counts.

## On repository documents

| Documents | Files | `slop` before | `slop` now |
|---|---|---|---|
| Opus 5, Fable 5 and later | 457 | 32% | 51% |
| Opus 4.5 to 4.8 | 225 | 24% | 56% |
| Human, 2022 or earlier | 317 | 0 | 0 |

Another 2,045 human documents of 300 words or more (READMEs, proposals, web
pages, encyclopedia articles, papers) give no finding either. Some of them
trained the wording score.

In the 233 files of the first row that `slop` reports, std/clarity names 83% of
the marked passages, and at least one in every file. The rest belong to patterns
that stay under their own limit in that file.

## Limits

- Human judgements of technical documentation are missing. The essays are
  argumentative prose, and the clean-up commits say little: 69 files end with fewer
  marks and 47 with more, and at sentence level people cut sentences with dashes
  less often than others.
- The essays of a pair often are a draft and its rewrites, so many measures rise
  together. Length alone reaches .93.
- Nobody has measured whether following the hints makes a text better for
  people.

## Phrases with slots

`announced-claim` first had a fixed pattern of phrases. The `remarks` table now
holds templates such as `the {grade} {matter}`, whose slots are tables too
(`scripts/phrases.py` reads them as satz does). The words in the slots come from
three sources: what fills each place in the quoted sentences of the first half
(`slots.py`), rates of candidate phrases (`dict_candidates.py`), and the older
list. Words stayed out when human documents use the phrase about as often as
Claude does: "the key point" (1.8 per 10,000 human sentences, 0.9 in Claude's),
"the actual problem", "worth noting", "crucially".

| | Sentences | Fixed list | Slots |
|---|---|---|---|
| quoted as bad, first half of the tasks | 772 | 31 | 39 |
| not quoted, first half | 2,211 | 31 | 35 |
| quoted, second half | 641 | 24 | 27 |
| not quoted, second half | 2,728 | 31 | 42 |
| Claude documents used to choose | 87,340 | 83 | 124 |
| Claude documents not used | 45,610 | 23 | 45 |
| human documents, all used to choose | 157,764 | 29 | 26 |

The ratio of quoted to other sentences goes from 2.9 to 3.2 on the first half and
from 3.3 to 2.7 (1.6 to 5.8) on the second. The second half was opened before,
for the fixed list, so it is a repeated look. No word was changed after it. The
difference on essays is within the noise. On documents the slots find about
twice as many, without more human hits.

`slop` hardly moves, because announced claims are rare among its eight marks: it
reports the same share of Claude documents (51% and 56%) and no human one. On the
second half the marks agree with readers in 92% of the pairs, as before.

The other five rules with phrase tables (`additive-opener`, `bare-comparison`,
`stacked-hedge`, `ease-word`, `unnamed-source`) report the same sentences as
their patterns did.
