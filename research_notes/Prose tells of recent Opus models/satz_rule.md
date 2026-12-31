# The learned score as a satz rule

> These figures describe the first version of the rule. `improved_score.md` describes the current one.

The score now ships as `ai-wording` in the opt-in module `std/ai-text`. It needed no change to the engine: a table holds 400 words and pairs with their weights, `(word ?w)` finds the sentences that hold them, and `sum` and `let` turn the matches into a score per 1,000 words.

## What changed from the full model

- 400 entries, down from about 60,000. Only words and pairs that lean the same way in at least ten of the eleven training genres, and occur in at least nine of them, were candidates (613).
- Plain rates, without the square root and the length scaling of the earlier fits, because a satz rule can only add.
- Sentences that hold a word are counted, as `(word …)` counts them, and quoted text and code are left out.
- Training: 10,858 pairs of a human text and a rewrite by Claude. 9,510 rewrites are by Haiku 5.5, 905 by Sonnet 5.5 and 443 by Opus 5.5; the last two count three times.

The satz rule and the model give the same score on all 7,206 test files of 300 or more prose words, up to rounding. Two more files hold none of the 400 words and get no score.

## What it reports

Share of files above the limit, measured with satz itself. No text here was used to fit the weights.

| Text | Files | Above 10 | Above 20 (default) | Above 45 |
|---|---|---|---|---|
| Human design documents and manuals | 1,714 | 0.4% | 0.2% | 0.1% |
| Human PRs | 932 | 4.1% | 2.4% | 1.4% |
| Human articles, stories, forum posts | 1,583 | 4.4% | 2.9% | 0.8% |
| PRs, Opus 5 | 68 | 99% | 99% | 97% |
| PRs, Opus 5.5 | 161 | 96% | 93% | 87% |
| PRs, Opus 5.6 | 27 | 100% | 100% | 89% |
| PRs, Opus 4.8 | 28 | 89% | 71% | 61% |
| Essays, Opus 5.5 | 208 | 98% | 95% | 85% |
| Essays, Fable 5.2 | 190 | 96% | 94% | 88% |
| Essays, GPT-6.2 Sol | 128 | 83% | 77% | 56% |
| Essays, Gemini 4 Neon | 199 | 83% | 76% | 48% |
| Essays, Gemini 4 Argon | 213 | 54% | 44% | 22% |
| Essays, DeepSeek 4.1 Flash | 192 | 94% | 91% | 80% |
| Technical documents, Opus | 33 | 67% | 58% | 39% |
| Same, without the 12 partly copied ones | 21 | | 76% | |
| Their human originals | 40 | 2.5% | 0% | 0% |

By genre, the human texts reported most at 20 are XSum news (7.8% of 115), Gutenberg (5.0% of 340), stories (2.8% of 318) and news (2.4% of 373).

The limit of 20 was set by looking at the human groups. The list size of 400 was picked after seeing results for lists of 120 to 530 entries on these same groups, so the figures may be slightly flattering. The differences between 300, 400 and 520 entries were small.

## Is the technical document set biased?

The 33 documents were written for this test by eight agents started from one coding session, with the same model family, harness and prompt. That is closer to eight samples than to 33. No output style was configured and no instruction mentioned style, but the agents saw four chat messages that hint at the purpose (see `doc_pairs.md`).

| Documents | Above 20 |
|---|---|
| RFCs and Go proposals | 11 of 13 |
| PEPs | 4 of 6 |
| Manual pages | 4 of 14 |
| Copied from the published original by more than 10% | 3 of 12 |
| Not copied | 16 of 21 |

Copied human text lowers the score, so the 58% is more likely too low than too high for new documents. As a check on text from another setup, the rule was run on public Opus 5.5 answers (`asparius/dolci-instruct-sft-opus5.5`, up to 600 per category, 300 or more prose words): coding 78% of 127, chat 64% of 463, science 52% of 589, maths 52% of 542. These are answers and not documents, and there is no human side.

A larger test on documents from 307 public repositories followed: 97% are reported, against 0.4% of 250 human ones (`repo_docs.md`).

## Limits

- Files under 300 prose words are skipped. At 100 words the human 99th percentile nearly doubles. That leaves out 43% of the Opus 5.5 PRs, 50% of the Opus 5 PRs and 90% of the human PRs.
- The full model catches 70% of the 33 technical documents; the short list catches 58%.
- 4% of the reported files hold no listed word of weight 4 or more, so the message names words from weight 3.
- satz's own reference pages score far above the limit: `docs/lint.md` 165, `docs/query.md` 214, `docs/rules.md` 114. The human documents' 99th percentile is below 0. Their commits credit no AI. Whether this is a false alarm or a correct finding can't be decided from the text.
- One file of 60,000 words takes 1.6 seconds.
