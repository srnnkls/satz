# A learned word score against the hand-written rules (own measurement and literature, 2026-12-30)

Question: after `rule_run.md`, is there a better approach than writing one rule per tic?

## What was measured

A logistic regression on words and word pairs, trained on texts by Claude 5.5 models and their human originals (slop-detect-dataset-v6: articles, fiction, books, papers, forum posts, reviews). Haiku 5.5 wrote 93% of the Claude texts in the pool, Opus 5.5 wrote 467; training used at most 1,500 pairs per genre. No pull request and no technical document was in the training data. Unpublished.

### Genres the model never saw (full model, up to 120,000 words and pairs)

| Test set | AUC | Caught at 1% FPR |
|---|---|---|
| PR, Opus 4.8 / 5 / 5.5 / 5.6 | .985 / .994 / .993 / 1.000 | 90% / 98% / 93% / 100% |
| Medium / CC-News / fiction / books, Opus 5.5 | .999 / .997 / .999 / .968 | 99% / 96% / 94% / 71% |
| arXiv abstracts / XSum news, Opus 5.5 | .903 / .862 | 29% / 25% |

The 20 rules pooled caught 38% of Opus 5.5 PRs, and those were trained on PRs.

### Is it a score for fluent prose?

One limit, the 99th percentile of held-out human texts from the training genres, applied everywhere:

| Set | Share above the limit |
|---|---|
| Human PRs (9,306) | 3.1% |
| Human RFC passages, 200 words (654) | 0.3% |
| Human Go proposal passages (187) | 2.1% |
| PRs, Opus 4.8 / 5 / 5.5 / 5.6 | 94% / 98% / 95% / 100% |
| Same PRs without lists, headings and code | 92% / 98% / 93% / 97% |
| Essays, Opus 4.8 / 5 / 5.5 | 91% / 98% / 94% |

So fluent human technical prose passes, and list layout does not explain the result.

### How few words are enough?

Rate per 1,000 words, square root, linear weights. Trained on a smaller sample (700 pairs per genre).

| Words and pairs | PR 5.5 caught, general limit | Human PRs flagged | RFC passages flagged | Medium | arXiv |
|---|---|---|---|---|---|
| 50 | 44% | 0.5% | 0.5% | 51% | 0% |
| 150 | 75% | 0.6% | 0.3% | 82% | 6% |
| 500 | 84% | 1.0% | 0.5% | 88% | 22% |
| 2,000 | 93% | 2.8% | 0.5% | 93% | 22% |

Medium and arXiv columns: genre left out of training, 1% FPR within the genre.

Highest weights towards Claude (150 list): roughly, at all, nobody, rather than, I'd, honestly, whether, kept, so the, whose, most of, across, expected, and that, worth. Towards people: having, however, all, there was, there are, very, as well, of, another, really, great, it's, just, might, even. The human side carries as much as the Claude side, which presence rules cannot use.

## What the literature adds

- Linear n-gram models trained on human texts and LLM versions of them are in use: accuracy .95 and .97 on UK and Swedish parliamentary texts, with false positives of 6.2% and 4.3% (arXiv 2606.14209). On fiction, single words reach .98 (arXiv 2601.07368).
- Hand-designed linguistic features transfer badly between corpora: an XGBoost model on them fell from F1 .97 to .67 (arXiv 2603.23146). This matches our pooled rules.
- Which features matter depends on the domain and generator, except entropy and lexical diversity, over 8 models and 5 domains. AI editing of human text does not leave the same footprint (arXiv 2608.27855).
- Detection is not quality. The Pangram detector was near random on writing-quality pairs that did not set AI against human text (arXiv 2504.07532).
- A detector used as a feedback signal can be optimised against: in 20 rounds an Opus agent moved two of five texts to the human side and shrank every margin (arXiv 2605.02620). Five texts is a small sample.

## Limits

- No Opus-written technical documentation was available. Formal expository text (arXiv, XSum) is where the score is weakest, so documentation may be hard too.
- Human PRs are from early 2025; some may contain undisclosed AI text, which would inflate the 3.1%.
- Edited or mixed text was not tested.
- Opus 5.6 rests on 40 PRs.

Scripts: `scripts/learned_score/` (`logo.py` holds data loading and expects the corpora of `scripts/rule_run/` plus the slop-detect parquet files).
