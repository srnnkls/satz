# Habits by model generation and vendor

Own measurements behind `std/profile` and `std/vendor/gemini`. The [scripts](scripts/) read the folder with the texts from `WORK` and the satz binary from `SATZ`. Texts and repository names are not in this repository.

## Documents

Markdown files that a commit added to a public repository, 300 prose words or more, one per repository and model. The commit's co-author line or author names the model. Human files date from November 2022 or earlier. Collection follows the [earlier study](../Prose%20tells%20of%20recent%20Opus%20models/repo_docs.md).

- Claude: 1,808 files whose credit line has the version, from the earlier collection.
- Gemini: 236 files, nearly all by Jules. The version is unknown. 2,112 repositories whose pull requests name Jules or Gemini were cloned for them, the newest first.
- Codex: 60 files. Few commits name Codex or GPT, so this group is small and has no profile.

The credit line names a model that took part. How much a person wrote is unknown.

## Share of documents reported

Limits as shipped, all documents.

| Rule | Human (452) | Claude 4.5–4.8 (579) | Opus 5, Sonnet 5, Fable 5 (451) | Fable 5.1 (112) | Claude 5.5 (664) | Gemini (236) | Codex (60) |
|---|---|---|---|---|---|---|---|
| `absolute-word` | 6% | 41% | 81% | 84% | 72% | 11% | 28% |
| `announced-claim` | 0% | 6% | 18% | 10% | 2% | 2% | 7% |
| `bracketed-remark` | 6% | 46% | 30% | 27% | 24% | 28% | 3% |
| `denied-alternative` | 4% | 40% | 68% | 54% | 42% | 8% | 47% |
| `interrupted-sentence` | 5% | 17% | 30% | 33% | 17% | 10% | 5% |
| `joined-colon` | 3% | 15% | 28% | 38% | 30% | 9% | 3% |
| `joined-dash` | 2% | 70% | 81% | 34% | 7% | 8% | 5% |
| `joined-semicolon` | 3% | 41% | 53% | 77% | 53% | 5% | 55% |
| `long-sentence` | 32% | 33% | 63% | 79% | 48% | 14% | 23% |
| `packed-item` | 5% | 8% | 17% | 27% | 18% | 3% | 10% |
| `packed-sentence` | 7% | 38% | 53% | 73% | 44% | 11% | 22% |
| `praise-word` | 13% | 9% | 5% | 1% | 2% | 35% | 3% |
| `stacked-negation` | 2% | 14% | 37% | 24% | 24% | 2% | 8% |
| `stock-image` | 0% | 29% | 40% | 35% | 17% | 2% | 10% |
| `absent-subject` | 2% | 16% | 32% | 33% | 32% | 4% | 23% |
| `acting-thing` | 1% | 24% | 52% | 72% | 58% | 4% | 17% |
| `joined-and` | 2% | 4% | 33% | 32% | 34% | 3% | 2% |
| `missing-that` | 3% | 11% | 29% | 37% | 26% | 0% | 8% |
| `needless-own` | 2% | 12% | 40% | 38% | 35% | 1% | 10% |
| `trailing-so` | 4% | 9% | 33% | 27% | 32% | 1% | 2% |
| `unchanged-state` | 2% | 26% | 42% | 54% | 45% | 9% | 63% |
| `unmet-noun` | 6% | 10% | 17% | 21% | 17% | 4% | 12% |
| `verdict-opener` | 0% | 6% | 21% | 9% | 9% | 1% | 7% |
| `what-cleft` | 0% | 6% | 18% | 9% | 4% | 0% | 0% |
| `abstract-verb` | 1% | 5% | 8% | 6% | 14% | 2% | 5% |
| `tricolon` | 10% | 5% | 5% | 4% | 17% | 20% | 25% |
| `bare-section` | 19% | 61% | 50% | 64% | 61% | 50% | 37% |
| `split-heading` | 10% | 53% | 59% | 49% | 40% | 33% | 27% |
| `bold-emphasis` | 35% | 84% | 82% | 69% | 62% | 62% | 40% |
| `bold-run-in-head` | 33% | 92% | 88% | 80% | 78% | 93% | 42% |
| `long-emphasis` | 21% | 58% | 70% | 65% | 55% | 38% | 28% |
| `emphatic-word` | 3% | 1% | 1% | 0% | 0% | 29% | 0% |
| `ensured-result` | 4% | 2% | 0% | 0% | 0% | 21% | 2% |
| `outlined-document` | 1% | 2% | 1% | 4% | 1% | 22% | 0% |
| `slop` | 0% | 64% | 90% | 88% | 72% | 7% | 25% |
| `ai-wording` | 0% | 95% | 98% | 99% | 98% | 64% | 100% |

- Claude 5.5 has dropped the dash between statements, remarks such as "the honest answer" and "is what". Fable 5.1 is in between.
- It uses more lists of three than Claude 5 (17% against 5%) and more things that keep, leave or belong (14% against 8%).
- `joined-and` is equal in both generations. In emails, posts and essays by the same models it had gone up, from 0.9–1.6 to 2.3–2.7 per 1,000 words.
- Gemini shares layout habits with the others and has words of praise and weight of its own.
- `slop` finds 7% of Gemini's documents. Its marks are habits that Gemini hardly has.

## How a rule gets into a profile

The repositories were split in two by a hash. In the first half a rule needs 10% of the model's documents and three times the odds of the human ones, in the second half 8% and 2.5 times. Of the rules that pass, these were left out:

- `ai-wording`, `slop`, `term-drift`, `weak-carry` and `word-variety`, which name no place to edit
- `em-dash` and `spaced-em-dash`, since `joined-dash` reports the same dashes with an edit

| Profile | Findings per 1,000 words, median: human | Claude 5 | Claude 5.5 | Gemini |
|---|---|---|---|---|
| `claude-5` | 7 | 67 | 48 | 56 |
| `claude-5.5` | 5 | 50 | 43 | 50 |
| `gemini` | 2 | 14 | 14 | 47 |

These figures are from the second half. Bold labels make up much of them. The profiles find habits and can't tell models apart.

## Wording of one vendor

Phrases of one to four words, found on one half of the repositories and checked on the other. A phrase needs at least three times the share of documents that it has among people and among the other models.

- Gemini: 69 phrases hold, such as "ensure", "strictly", "robust", "massive", "this document outlines". They became the three rules of `std/vendor/gemini` and additions to the `praise` table.
- Claude 5 against Claude 5.5: 158 hold. Most contain a dash. Of the words, "deliberately" is in 36% of the documents, "silently" in 39% and "genuinely" in 21%, against 4%, 8% and 1%. Essay readers quote sentences with such adverbs no more often than others (12.1% and 11.3%), so there is no rule.
- Claude 5.5 against Claude 5: 14 hold, such as "is refused" and "waits for". Nothing in them calls for a rule.
- Codex: "retain", "preserve", "remain" and "does not establish" stand out in 51 documents.

On equal tasks, the 87 models of the Slop Index show the same picture: for most habits the vendor that uses one most is 1.2 to 2 times above the median vendor.

## Limits of the Gemini rules

Chosen on the first half, so that under 5% of the human and the praised documents are above. Shares for both halves:

| Rule | Limit per 1,000 words | Praised | Human | Gemini | Claude 5 |
|---|---|---|---|---|---|
| `ensured-result` | 3 | 0.9 / 0.9% | 4.7 / 3.3% | 24 / 18% | 0 / 0 |
| `emphatic-word` | 4 | 1.9 / 0.7% | 3.8 / 2.5% | 24 / 36% | 1.4 / 0.4% |
| `outlined-document` | any | 2.6 / 3.7% | 0.9 / 1.7% | 22 / 22% | 0.5 / 1.7% |

Whether readers mind these words in Gemini's text is not known. The essays with reader quotes are by Claude. The rules rest on the counts and on style guides, which ask for the fact in place of the emphasis.
