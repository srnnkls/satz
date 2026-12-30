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

## Does it work for other vendors?

One score per vendor, trained on up to 350 pairs in each of 11 genres, and one on all four vendors together. "Unseen documents" are held-out texts from the training genres. The essays are a genre none of them saw. Each score has one limit, the 99th percentile of 4,400 held-out human texts. Values: share above that limit.

| Test set | n | Trained on Claude | GPT | Gemini | DeepSeek | All four | All four, 150 words |
|---|---|---|---|---|---|---|---|
| Opus 5.5, unseen documents | 153 | 84% | 41% | 9.2% | 80% | 80% | 41% |
| GPT-6.1 Sol, unseen documents | 140 | 86% | 98% | 36% | 75% | 98% | 69% |
| Gemini 3.8 Flash, unseen documents | 664 | 53% | 34% | 98% | 51% | 95% | 70% |
| DeepSeek Flash, unseen documents | 1,430 | 96% | 69% | 19% | 96% | 97% | 74% |
| Opus 5.5, essays | 270 | 93% | 29% | 0% | 85% | 85% | 48% |
| GPT-6.1 Sol, essays | 240 | 90% | 93% | 7.1% | 65% | 95% | 63% |
| GPT-6.2 Sol, essays | 239 | 82% | 67% | 5.4% | 57% | 77% | 45% |
| Gemini 3.8 Flash, essays | 269 | 67% | 4.1% | 76% | 56% | 84% | 48% |
| Gemini 4 Argon, essays | 270 | 51% | 0.7% | 54% | 38% | 66% | 30% |
| Gemini 4 Neon, essays | 268 | 82% | 7.5% | 50% | 68% | 86% | 51% |
| DeepSeek V4 Pro (0813), essays | 243 | 86% | 29% | 10% | 84% | 85% | 44% |
| DeepSeek V4.1 Flash (1017), essays | 259 | 96% | 38% | 3.1% | 93% | 88% | 59% |
| PRs, Opus 5.5 | 281 | 94% | 69% | 19% | 95% | 93% | 49% |
| PRs crediting Codex or GPT | 158 | 77% | 80% | 75% | 78% | 90% | 50% |
| PRs crediting Gemini | 24 | 50% | 42% | 79% | 58% | 67% | 12% |
| PRs crediting DeepSeek | 10 | 90% | 70% | 40% | 90% | 90% | 60% |
| Human PRs | 9,306 | 2.3% | 6.9% | 8.7% | 1.6% | 7.7% | 1.8% |
| Human RFC passages | 363 | 0.3% | 3.9% | 0.3% | 0% | 1.7% | 1.1% |

- The score trained on Claude also flags most GPT and DeepSeek text, so a finding means "reads like AI text" and does not name Claude.
- It does not work in reverse. Trained on Gemini, the score finds almost no Claude, GPT or DeepSeek essays.
- Gemini needs its own training data, and essays by Gemini 4 Argon stay the hardest set.
- Training on all four costs precision on PRs: it flags 7.7% of human PRs against 2.3%. With the limit moved to 1% of human PRs, it catches 81% of the Opus 5.5 PRs and 72% of the Codex ones; the Claude score catches 92% and 72%.
- A list of 150 words is too short for four vendors.
- Only 24 PRs credit Gemini and 10 DeepSeek. The credit line shows that a tool was used, not that it wrote the description.

## What the literature adds

- Linear n-gram models trained on human texts and LLM versions of them are in use: accuracy .95 and .97 on UK and Swedish parliamentary texts, with false positives of 6.2% and 4.3% (arXiv 2606.14209). On fiction, single words reach .98 (arXiv 2601.07368).
- Hand-designed linguistic features transfer badly between corpora: an XGBoost model on them fell from F1 .97 to .67 (arXiv 2603.23146). This matches our pooled rules.
- Which features matter depends on the domain and generator, except entropy and lexical diversity, over 8 models and 5 domains. AI editing of human text does not leave the same footprint (arXiv 2608.27855).
- Detection is not quality. The Pangram detector was near random on writing-quality pairs that did not set AI against human text (arXiv 2504.07532).
- A detector used as a feedback signal can be optimised against: in 20 rounds an Opus agent moved two of five texts to the human side and shrank every margin (arXiv 2605.02620). Five texts is a small sample.

## Limits

- Technical documentation and edited text were tested afterwards, see `doc_pairs.md`. Formal expository text (arXiv, XSum) stays the weakest genre.
- Human PRs are from early 2025; some may contain undisclosed AI text, which would inflate the 3.1%.
- Text that mixes human and AI passages was not tested.
- Opus 5.6 rests on 40 PRs.

Scripts: `scripts/learned_score/` (vendor test: `v_prs.py`, `v_data.py`, `v_fit.py`; `logo.py` holds data loading and expects the corpora of `scripts/rule_run/` plus the slop-detect parquet files).
