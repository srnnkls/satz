# Running the std rules on existing Opus text (own measurement, 2026-12-30)

satz 0.3.3 at commit 6c550f2, modules std/prose, std/cohesion and std/typeset. Unpublished. Scripts and both configurations: `scripts/rule_run/`. The rules that compare files with each other (duplicates, similarity) were off, and std/prose-semantic was not run.

## Material

| Set | Opus | Human | Paired | Source |
|---|---|---|---|---|
| PR descriptions, 100+ words, one per author | 4.6: 36, 4.7: 73, 4.8: 113, 5: 137, 5.5: 281, 5.6: 40 | 9,306 from January to March 2025 | No; matched by length in the AUC table | load-bearing |
| Articles (CC-News, XSum, Medium) | 5.5: 211 | the same 211 topics, 2017 to 2023 | Yes, Opus wrote from a summary and keywords | slop-detect-dataset-v6, all splits |
| Fiction, books | 5.5: 66 and 70 | 66 and 70 | Yes | same |
| Essays, 27 prompts with 10 samples each | 4.8, 5 and 5.5: 270 each | none | No | slop-index |
| Design documents | none | 578 Rust RFCs and Go proposals | No | the genre our limits were set on |

Two configurations. "Shipped" uses the module defaults. "Values" opens every threshold and lowers `min-words` to 100, so each rule prints its value.

## Shipped settings: share of files with 300+ prose words flagged by a density or cohesion rule

| Set | Files with 300+ words | Any rule | Two or more |
|---|---|---|---|
| Design documents, human | 505 | 10.3% | 0.4% |
| PRs, human | 932 | 37.9% | 8.8% |
| PRs, Opus 4.8 | 28 | 92.9% | 32.1% |
| PRs, Opus 5 | 68 | 83.8% | 50.0% |
| PRs, Opus 5.5 | 161 | 47.2% | 11.2% |
| PRs, Opus 5.6 | 27 | 70.4% | 22.2% |
| Articles, human | 128 | 45.3% | 11.7% |
| Articles, Opus 5.5 | 135 | 68.9% | 47.4% |
| Fiction, human / Opus 5.5 | 49 / 51 | 71.4% / 94.1% | 53.1% / 78.4% |
| Books, human / Opus 5.5 | 59 / 66 | 71.2% / 72.7% | 44.1% / 50.0% |

- Up to Opus 5, `em-dash` does most of the work (60 to 79% of files from 4.6 to 5, 3.7% on 5.5, 0 on 5.6).
- On Opus 5.5 PRs the main hits are `abstract-verb` (22.4%, human 1.3%) and `tricolon` (20.5%, human 12.2%).
- Human PRs trip `tricolon` (12.2%), `bullet-density` (9.3%) and `sentence-rhythm` (7.4%). The limits come from design documents and do not fit other genres.
- Only 10% of the human PRs and 57% of the Opus 5.5 PRs in this sample reach 300 prose words, so density rules skip most of them.
- `overrep` flagged no Opus file in any set. `stock-vocabulary` flagged none either.
- Presence rules rarely fire. The exception is `signpost` in essays: 28.3% of files by Opus 4.8, 25.9% by 5, 20.4% by 5.5, spread over 14 to 16 of the 27 prompts. In articles it is 3.6% for Opus 5.5 and 1.0% for people. There is no human side for the essays.

## Separation: AUC of each rule's value

0.5 means no separation. Above 0.5, Opus is more extreme in the direction the rule warns about. PRs use three human PRs of the same length per Opus PR, none repeated. The last column counts pairs in which Opus 5.5 is above or below its own human original. Brackets: 95% bootstrap interval.

| Rule | PR 4.8 | PR 5 | PR 5.5 | PR 5.6 | Articles 5.5 | Pairs above / below |
|---|---|---|---|---|---|---|
| `term-drift` | 0.63 [0.57 to 0.68] | 0.64 [0.59 to 0.69] | 0.68 [0.64 to 0.72] | 0.66 [0.55 to 0.76] | 0.73 [0.67 to 0.77] | 142 / 37 |
| `paragraph-rhythm` | 0.50 [0.43 to 0.56] | 0.63 [0.56 to 0.69] | 0.48 [0.44 to 0.51] | 0.60 [0.50 to 0.67] | 0.71 [0.66 to 0.76] | 113 / 37 |
| `disjoint-sentences` | 0.55 [0.49 to 0.60] | 0.61 [0.55 to 0.65] | 0.69 [0.66 to 0.72] | 0.71 [0.62 to 0.80] | 0.70 [0.66 to 0.75] | 148 / 38 |
| `word-variety` | 0.86 [0.82 to 0.89] | 0.80 [0.76 to 0.83] | 0.72 [0.68 to 0.75] | 0.57 [0.47 to 0.66] | 0.69 [0.64 to 0.74] | 137 / 55 |
| `weak-carry` | 0.71 [0.66 to 0.77] | 0.80 [0.76 to 0.85] | 0.72 [0.68 to 0.75] | 0.73 [0.66 to 0.82] | 0.67 [0.61 to 0.72] | 136 / 55 |
| `rather-than` | 0.58 [0.54 to 0.63] | 0.78 [0.74 to 0.82] | 0.49 [0.46 to 0.51] | 0.50 [0.43 to 0.57] | 0.60 [0.57 to 0.64] | 52 / 14 |
| `abstract-verb` | 0.54 [0.51 to 0.57] | 0.64 [0.60 to 0.68] | 0.66 [0.63 to 0.69] | 0.72 [0.64 to 0.79] | 0.59 [0.56 to 0.62] | 41 / 8 |
| `tricolon` | 0.47 [0.44 to 0.51] | 0.53 [0.49 to 0.57] | 0.60 [0.57 to 0.64] | 0.61 [0.51 to 0.71] | 0.56 [0.52 to 0.61] | 62 / 48 |
| `corrective-antithesis` | 0.57 [0.54 to 0.60] | 0.60 [0.56 to 0.63] | 0.51 [0.50 to 0.53] | 0.50 [0.47 to 0.55] | 0.52 [0.48 to 0.55] | 22 / 17 |
| `stock-vocabulary` | 0.48 [0.47 to 0.49] | 0.50 [0.48 to 0.53] | 0.48 [0.47 to 0.49] | 0.48 [0.45 to 0.52] | 0.52 [0.49 to 0.55] | 23 / 16 |
| `postposed-negation` | 0.61 [0.57 to 0.65] | 0.64 [0.60 to 0.68] | 0.59 [0.56 to 0.61] | 0.56 [0.50 to 0.62] | 0.51 [0.48 to 0.53] | 10 / 6 |
| `participle-tail` | 0.48 [0.46 to 0.49] | 0.48 [0.47 to 0.49] | 0.48 [0.47 to 0.49] | 0.47 [0.45 to 0.49] | 0.51 [0.50 to 0.52] | 4 / 0 |
| `em-dash` | 0.83 [0.79 to 0.87] | 0.78 [0.74 to 0.82] | 0.55 [0.53 to 0.57] | 0.50 [0.47 to 0.53] | no data | no data |
| `copula-avoidance` | 0.49 [0.48 to 0.50] | 0.49 [0.48 to 0.50] | 0.49 [0.48 to 0.50] | 0.47 [0.45 to 0.49] | 0.50 [0.48 to 0.52] | 5 / 6 |
| `significance-claim` | 0.50 [0.50 to 0.50] | 0.50 [0.50 to 0.50] | 0.50 [0.50 to 0.50] | 0.50 [0.50 to 0.50] | 0.50 [0.50 to 0.51] | 1 / 0 |
| `sentence-rhythm` | 0.42 [0.36 to 0.49] | 0.51 [0.45 to 0.56] | 0.44 [0.40 to 0.47] | 0.53 [0.43 to 0.61] | 0.50 [0.44 to 0.56] | 93 / 86 |
| `bullet-density` | 0.29 [0.24 to 0.33] | 0.17 [0.14 to 0.21] | 0.35 [0.32 to 0.38] | 0.33 [0.25 to 0.40] | 0.49 [0.46 to 0.53] | 21 / 23 |
| `additive-antithesis` | 0.49 [0.48 to 0.49] | 0.49 [0.47 to 0.51] | 0.48 [0.47 to 0.50] | 0.47 [0.46 to 0.49] | 0.47 [0.44 to 0.51] | 16 / 28 |
| `caveat-marker` | 0.43 [0.41 to 0.45] | 0.41 [0.38 to 0.44] | 0.40 [0.38 to 0.42] | 0.37 [0.31 to 0.44] | 0.47 [0.42 to 0.52] | 42 / 72 |
| `concessive-pivot` | 0.50 [0.49 to 0.51] | 0.50 [0.49 to 0.51] | 0.49 [0.48 to 0.50] | 0.52 [0.49 to 0.56] | 0.44 [0.42 to 0.46] | 1 / 23 |

- The paired set holds no em dash on either side, so it was cleaned and cannot test `em-dash`.
- `paragraph-rhythm` in articles may measure layout: human Medium texts have 4.03 paragraphs per 100 words against 2.66 for Opus, XSum texts 2.73 against 4.16.
- Without length matching, `term-drift` reads .74 to .78 on PRs of Opus 5 to 5.6. Matched, it is .64 to .68.
- In fiction, sentence and paragraph rhythm reverse (.21 and .30): Opus varies more than people.

## One rule at a time, limit at the 99th percentile of human PRs of the same length

Best on Opus 5: `em-dash` 58%, `abstract-verb` 29%, `postposed-negation` 19%. Best on Opus 5.5: `abstract-verb` 23%, `postposed-negation` and `em-dash` 11%. The four cohesion rules catch 0 to 7% on Opus 5 to 5.6 despite their AUC, since they shift the whole distribution a little.

## Pooled score over the 20 rule values

Logistic regression, five folds within a set, detection at 1% FPR.

| Trained on | Tested on | AUC | Caught |
|---|---|---|---|
| PR 5 | PR 5, held-out folds | .98 | 73% |
| PR 5.5 | PR 5.5, held-out folds | .91 | 38% |
| PR 5 | PR 5.5 | .89 | 30% |
| PR 5.5 | PR 5 | .96 | 64% |
| Articles 5.5 | Articles 5.5, held-out folds | .86 | 33% |
| PR 5.5 | Articles 5.5 | .76 | 13% |
| Articles 5.5 | PR 5.5 | .76 | 0% |

The density score of short verbs, absolutes and ", so the" clauses caught 65% of Opus 5.5 PRs in `coordinator_checks.md`. The samples differ slightly, but the 20 existing rules pooled do worse than that one feature.

## Limits

- Human PRs are from early 2025 and Opus PRs from 2026, on different projects. People may have edited either.
- Opus 5.6 rests on 40 PRs. Results at 1% FPR on 192 human articles rest on two human files.
- No Opus-written design document or README was available. The target genre is still untested.
- The 27 essay prompts are few, and their ten samples each are not independent.
