# A limit with few false alarms (own measurement, 2026-12-31)

Commercial detectors report false-positive rates near 1 in 10,000. The 1,000-word version of `ai-wording` reported about 1 in 120 human texts at its limit, measured on 15,680 texts, too few to say anything about rarer errors. This run collects more human text, fits the weights again and sets the limit on a sealed half. Scripts: `scripts/strict_limit/`.

## Texts

166,912 English texts of 110 to 2,500 words from public datasets, all written before December 2022: web pages (C4, Pile-CC), news (CNN, Daily Mail, BBC), Wikipedia, Gutenberg books, arXiv and PubMed papers, court opinions, patents, grant abstracts, Stack Exchange and Stack Overflow, Hacker News, blogs, emails, reviews (Yelp, Amazon, IMDb), Markdown files from GitHub, essays by US students and essays by learners of English. Long sources are cut at paragraph boundaries. Texts that occur in earlier training or test sets are left out.

Each text goes to one of two halves by its site, author, repository owner, book or prompt, so a source never stands in both. After satz's own word count, 81,504 texts remain in the open half and 81,369 in the sealed half, 36 million words each.

## Retraining on the hardest texts

The open half was split again: one part to train on, the other to judge. Hard texts are those the current model scores highest. The table shows the share of AI text caught in the dev groups when the limit lets through 0.03% of the human texts in the judging part and the dev groups.

| Fit | Repository documents, Claude | PRs, 300 words or more | Essays, 300 words or more | Short PRs | Short essays |
|---|---|---|---|---|---|
| 1,000 entries, no new texts (current method) | 84% | 87% | 71% | 33% | 34% |
| 1,000 entries, the 500 hardest texts, three rounds | 85% | 82% | 71% | 32% | 36% |
| 1,000 entries, the 3,000 hardest, three rounds | 86% | 86% | 73% | 29% | 37% |
| 1,000 entries, weight rising with the score, three rounds | 85% | 85% | 68% | 29% | 31% |
| 1,000 entries, all 41,033 new texts at equal weight | 86% | 90% | 76% | 40% | 42% |
| 2,500 entries, stronger damping, no new texts | 87% | 94% | 80% | 47% | 46% |
| 2,500 entries, stronger damping, all new texts at equal weight | 88% | 94% | 81% | 47% | 47% |

The first two hard-text rows give those texts a quarter of the weight of the paired texts, the third gives them half.

The hardest texts help less than all texts at equal weight. With a tenth of the weight the 3,000 hardest come close (87%, 89%, 75%, 37%, 41%). With more they do harm: at a limit of 0.01% the share of long pull requests caught falls from 80% to as little as 53%. The fit bends toward a few odd texts, and other human texts move up. Most of the gain comes from the longer list with stronger damping: many small weights leave less room for a chance run of heavy words. With that list the new texts add 1 to 3 points. Their main use is measuring the limit.

The last row was chosen. The order of the last two rows is the same when the two parts of the open half are swapped.

## Sealed half

The weights and the limits 30 and 65 were fixed before the sealed half was opened, once. The current model (1,000 entries) was scored on the same texts.

| `max` | Human texts reported, of 81,369 | Rate | 95% interval |
|---|---|---|---|
| 30 | 285 | 0.350% | 0.311 to 0.393 |
| 40 | 69 | 0.085% | 0.066 to 0.107 |
| 50 | 24 | 0.029% | 0.019 to 0.044 |
| 65 | 7 | 0.009% | 0.003 to 0.018 |
| 70 | 1 | 0.001% | 0.000 to 0.007 |
| 1,000 entries, 20 | 412 | 0.506% | 0.459 to 0.557 |
| 1,000 entries, 50 | 5 | 0.006% | 0.002 to 0.014 |

The open half had predicted 0.004% at 65. The sealed half gives twice that, so the prediction was too low.

The default became 40 instead of 30 after the sealed half was open. At 30 the new weights reported more of the older human test texts than before (201 of 15,132 against 124). At 40 they catch as much as the old weights did at 20 and raise a sixth of the false alarms on the sealed texts. The figures for 40 and 70 are therefore slightly flattering; those for 30 and 65 are not.

At an equal number of false alarms on the sealed texts:

| False alarms | Weights | Limit | Repository documents, Claude and others | PRs, 300+ | Essays, 300+ | Short PRs | Short essays |
|---|---|---|---|---|---|---|---|
| 40 (0.05%) | 1,000 entries | 33.9 | 89% | 89% | 74% | 39% | 38% |
| 40 (0.05%) | 2,500 entries | 44.1 | 91% | 96% | 86% | 58% | 55% |
| 5 (0.006%) | 1,000 entries | 49.7 | 74% | 68% | 51% | 11% | 15% |
| 5 (0.006%) | 2,500 entries | 65.2 | 86% | 85% | 67% | 25% | 27% |

The repository documents are the sealed test of `improved_score.md`, used here a second time. It chose nothing in this run.

## Where false alarms come from

Of the 24 texts above 50, ten are web pages and six are passages from books. The two highest are passages of the same American novel from the 1890s. Up to seven passages come from one book, so the texts are not fully independent and the intervals are a little too narrow. The 1,860 essays by learners of English score below 30 without exception, as do the 7,021 essays by US students, 1,179 grant abstracts and 2,966 patents. Text by non-native writers, a known weak point of perplexity detectors, does not trip this score.

The rate rises with length:

| Words | Sealed texts | At 50 | At 65 | At 70 | GPTZero's published rate |
|---|---|---|---|---|---|
| 100 to 199 | 23,770 | 0.004% | 0 | 0 | 0.045% |
| 200 to 299 | 16,489 | 0 | 0 | 0 | 0.022% |
| 300 to 499 | 18,229 | 0.033% | 0.005% | 0 | 0.006% |
| 500 and more | 22,881 | 0.074% | 0.026% | 0.004% | below 0.001% |

Zero of 16,489 still allows a true rate of 0.022%.

## Against the commercial detectors

GPTZero and Pangram publish their own tests on their own texts, so the comparison is rough. At 65 this rule's false-alarm rate is in their range up to 500 words and higher above that. At 70 one text is left, a passage of 1,951 words. Pangram states 0.0041% over all texts. The commercial detectors catch far more at that rate: they state 97% to 99.9%. This rule catches 84% to 87% of the repository documents credited to Claude, 81% to 85% of long pull requests, 62% to 67% of long essays and 17% to 27% of texts under 300 words.

## Other groups at the new default

| Texts | Files | 2,500 entries at 40 | 1,000 entries at 20 | 2,500 entries at 65 |
|---|---|---|---|---|
| Human repository documents, 2024 or earlier (sealed) | 548 | 0.5% | 1.1% | 0% |
| Opus 4.5 (sealed) | 16 | 69% | 69% | 38% |
| Opus 4.6 (sealed) | 48 | 88% | 88% | 71% |
| Opus 4.7 (sealed) | 58 | 97% | 97% | 91% |
| Opus 4.8 (sealed) | 105 | 98% | 98% | 95% |
| Opus 5 (sealed) | 97 | 98% | 98% | 96% |
| Opus 5.5 (sealed) | 195 | 97% | 96% | 92% |
| Opus 5.6 (sealed) | 40 | 98% | 100% | 95% |
| Human pull requests, 300 words or more | 932 | 1.7% | 1.4% | 0.1% |
| Human pull requests, 100 to 300 words | 7,959 | 0.4% | 1.0% | 0% |
| Human articles, 300 words or more | 1,583 | 0.4% | 0.8% | 0% |
| Essays, Opus 5 and 5.5 | 434 | 98% | 98% | 87% |
| Essays, GPT 5.6 to 6.2 | 532 | 84% | 86% | 54% |
| Essays, Gemini 3.8 and 4 | 619 | 82% | 81% | 62% |

- On 250 words of plain sentences the rule reports 88% of 277 Claude documents and 0.4% of 266 human ones (AUC 0.988).
- In 35 sealed repositories, paragraphs credited to Claude score higher than the 2022 text of the same file in 32. Above 40: 21 against 0.
- Two of 24 projects that ban AI text have a median above 40, against 40 of 71 without a ban. By text it is 6 of 55, against 128 of 199.

## In satz

satz and the model give the same score on all 1,234 sealed files checked. At first the longer table took 12 to 14 ms per file. The join now copies a data row only when the file holds its word, joins each word once per file instead of once per sentence, and compares letters only where a word starts. The rule takes 6 ms per file on 150 documents, 1 ms less than the 1,000 entries took on the old engine. All opt-in rules give the same 3,457 findings on 600 documents. "The" and "a" now carry weight because nearly every file holds them, so the message leaves out words of one to three letters.

## Limits

- Long human pull requests are the group with the most false alarms at 40 (16 of 932).
- The human texts come from datasets that others filtered. Marketing copy, legal contracts and corporate documentation are thin or missing.
- Human writing after 2022 may have moved toward the wording of models. The sealed texts can't show that.
- No commercial detector was run on these texts.
