# More data: technical documents, edited text, public Opus answers (own measurement, 2026-12-30)

The learned score of `learned_score.md` had not been tested on documentation, its training text was mostly by Haiku, and edited text was left out. This run closes those gaps. Unpublished. Scripts: `scripts/doc_pairs/`.

## Paired technical documents

40 human documents were drawn at random: Rust RFCs below number 3200, Go proposals, PEPs from before 2022, and manual pages of Python packages released in 2020 and 2021. A script turned each into a brief with title, headings, key terms, code names and length. Opus wrote a document from the brief and did not see the original. Its instructions did not mention style or the purpose. Correction: the coding agent also passed four chat messages of the running session to every writer, among them "how did you collect your training set?" and "can you collect more data?", so the writers could guess the purpose. None of the messages mentions style. The limit of the score was set earlier, on human articles, fiction and papers.

33 of the 40 were completed: 23 by Opus 5.6 and 10 mostly by Opus 5.5, in eight working sessions. A safety filter stopped two of them without giving a reason, after two documents and one document. Their seven missing documents were not attempted again. All sessions ran inside a coding agent, so its instructions may shape the style.

In 12 of the 33, more than 10% of the text lies in runs of 8 or more words that also stand in the published original (up to 59%). These are mostly manual pages and PEPs that Opus knows by heart. The 10% line was set before the scores were compared.

| Share flagged | All 33 | 21 without copied text |
|---|---|---|
| Opus documents | 70% (95% interval 55% to 85%) | 95% (20 of 21) |
| Same, limit at 1% of human documents of the same length | 70% | 95% |
| Their human originals | 0% | 0% |
| Opus document scores above its own original | 100% | 100% |

By kind: RFCs 8 of 8, Go proposals 5 of 5, PEPs 4 of 6, manual pages 6 of 14. Nine of the ten misses are documents with copied text.

Our rules at shipped settings on the same 33 pairs: a std/prose or std/cohesion rule fires on 12 Opus documents and 5 human ones. No single one of these rules fires on more than 3 Opus documents. Two std/typeset rules separate better: `bold-run-in-head` (13 against 1) and `long-emphasis` (8 against 0). `em-dash` and `rather-than` fire on none. The learned score reads words only, so layout rules add to it.

Limits: 33 documents, one brief format, and one vendor. A document that Opus wrote and a person then edited is not covered here.

## False alarms on human documentation

Middle 300 prose words of 2,003 human documents (RFCs, PEPs, Go proposals and the manuals of 19 packages): 0.5% flagged. The highest shares are docutils (2 of 38), setuptools (1 of 31) and Flask (2 of 65).

## Does it matter that most training text is by Haiku?

| Test set | n | Haiku, 1,348 pairs | Opus and Sonnet, 1,348 pairs | Haiku, 9,510 pairs | Haiku 9,510 plus Opus and Sonnet three times |
|---|---|---|---|---|---|
| PRs, Opus 5 | 137 | 98% | 98% | 99% | 99% |
| PRs, Opus 5.5 | 281 | 92% | 94% | 95% | 96% |
| Essays, Opus 5.5 | 270 | 88% | 88% | 95% | 94% |
| Essays, GPT-6.2 Sol | 239 | 70% | 62% | 84% | 82% |
| Essays, Gemini 4 Argon | 270 | 38% | 38% | 49% | 49% |
| Human PRs | 9,306 | 2.5% | 0.4% | 3.6% | 2.6% |
| Human documents | 2,007 | 0.3% | 0.1% | 0.7% | 0.3% |

At equal size the author model changes little in what is caught, and training on Opus and Sonnet flags fewer human texts. More pairs help more.

## Public Opus 5.5 answers

Answers with 100 or more prose words from `asparius/dolci-instruct-sft-opus5.5`, no human side. Share flagged by the 9,510-pair score: coding 79%, reasoning 55%, precise instruction following 52%, chat 44%, science 42%, maths 35%, multilingual 5%. Answers to questions are a weak spot, and the score is for English only.

## Text edited by AI

Human texts edited by Opus 5.5 or Sonnet 5.5, from the `rewrite` and `pivot` rows of slop-detect-dataset-v6. None of the originals was in training.

| Edit | n | Words changed, median | Flagged | Originals flagged | Edit scores above its original |
|---|---|---|---|---|---|
| Grammar | 60 | 5% | 0% | 0% | 68% |
| Clearer | 153 | 26% | 10% | 2% | 94% |
| Professional | 150 | 31% | 12% | 3% | 85% |
| Translated and back | 1,102 | 34% | 7% | 1% | 90% |
| Shorter | 111 | 35% | 6% | 0% | 95% |
| Non-native | 149 | 40% | 7% | 1% | 93% |
| Paraphrase | 153 | 41% | 29% | 4% | 98% |
| More engaging | 188 | 47% | 36% | 1% | 97% |
| More detailed | 218 | 58% | 41% | 2% | 99% |

An edit moves the score towards the AI side almost every time, but rarely across the limit. Comparing two versions of one text works far better than judging the edited text alone.
