# A better `ai-wording` (own measurement, 2026-12-31)

The weights and the limit described here have since been replaced by those in `strict_limit.md`. The figures below hold for the 1,000-word version.

The first rule (`satz_rule.md`) missed most text by Opus 4.5 and 4.6 and half of Gemini's. This run looks for what limits it. Scripts: `scripts/improved_score/`.

## What changed

| | First rule | New rule |
|---|---|---|
| Entries | 400 | 1,000 |
| A listed word counts | in every sentence that holds it | once per file |
| Score | sum per 1,000 words | plain sum |
| Shortest file | 300 words | 100 words |
| Training | 10,858 pairs, all by Claude, 88% by Haiku 5.5 | 26,123 texts by 18 models of six vendors, 23,436 human originals, 1,612 repository documents |
| Limit | 20 | 20 |

Dev groups decided each step. The table shows the share caught when the limit is set so that four human groups are reported at 1% on average.

| Step | Opus 4.5 | Opus 4.6 | Opus 4.7 | Opus 5.5 | GPT-6.2 essays | Gemini 3.8 essays | Opus 5.5 essays |
|---|---|---|---|---|---|---|---|
| First rule | 14% | 27% | 66% | 91% | 69% | 47% | 91% |
| Training on six vendors, 400 entries | 21% | 41% | 73% | 91% | 49% | 67% | 51% |
| Each word once per file, 800 entries | 45% | 64% | 92% | 95% | 45% | 76% | 81% |
| Stronger regularisation, looser word filter | 52% | 73% | 91% | 95% | 63% | 87% | 94% |
| Repository documents in the training, 1,000 entries | 69% | 81% | 92% | 97% | 89% | 89% | 99% |

Counting once per file helps most. A word that a file repeats is often its topic, and the old score let such a word decide. It also removes the dependence on length: the 99th percentile of every human group is 24 or lower in each length band from 100 to 5,000 words, so one limit fits short and long files.

The essays were in no training set, yet repository documents in the training improve them too. That speaks against a score that learned the topics of repositories.

## Test on unseen repositories

2,800 new repositories were drawn, with owners that no earlier step had used. Half of the owners went into the training. The other half was scored once, after the weights and the limit were fixed. Files of 300 words or more, one per repository and version (and per period for human documents), at the limit of 20:

| Documents | Files | New rule | First rule |
|---|---|---|---|
| Human, 2024 or earlier | 548 | 1.1% | 0.9% |
| Opus 4.5 | 16 | 69% | 31% |
| Opus 4.6 | 48 | 88% | 40% |
| Opus 4.7 | 58 | 97% | 76% |
| Opus 4.8 | 105 | 98% | 81% |
| Opus 5 | 97 | 98% | 91% |
| Opus 5.5 | 195 | 96% | 93% |
| Opus 5.6 | 40 | 100% | 98% |
| Fable | 121 | 98% | 95% |
| Sonnet | 121 | 92% | 74% |
| Codex | 16 | 100% | 81% |
| Copilot | 22 | 86% | 55% |
| Cursor | 24 | 96% | 71% |

With both limits set so that 1% of the human documents are reported, the picture is the same (Opus 4.5 69% against 31%, Opus 4.6 88% against 40%).

## Other genres

None of these were in the training. Files of 300 words or more at the limit of 20.

| Texts | Files | New rule | First rule |
|---|---|---|---|
| Human design documents and manuals | 1,714 | 0.1% | 0.2% |
| Human PRs | 932 | 1.4% | 2.4% |
| Human articles, stories, forum posts | 1,583 | 0.8% | 2.9% |
| PRs, Opus 4.6 to 4.8 | 62 | 98% | 61% |
| PRs, Opus 5 and later | 256 | 96% | 95% |
| Essays, Opus 5 and 5.5 | 434 | 98% | 96% |
| Essays, Fable 5.2 | 190 | 91% | 94% |
| Essays, GPT 5.6 to 6.2 | 532 | 86% | 80% |
| Essays, Gemini 3.8 and 4 | 619 | 81% | 60% |
| Essays, DeepSeek | 343 | 88% | 87% |
| Technical documents by Opus from one session | 33 | 70% | 58% |

At 100 to 300 words the human groups stay at 1.0% or less, and the rule catches 81% of the PRs by Opus 5 and later and 51 to 68% of the essays by Opus, GPT and Gemini.

These groups also served to choose the settings, so their figures may be slightly flattering. The sealed test above is free of that.

## Form

The repository documents could have taught the score form or age. Three checks on material outside the training:

- **Plain sentences.** On 250 words without lists, headings, code or emphasis from the sealed half, the AUC is 0.989 (first rule 0.974). At 20 the new rule reports 86% of 277 Claude documents and 0.8% of 266 human ones.
- **Shuffled weights.** With the weights swapped among entries of similar frequency, 1,000 times, the median AUC is 0.51 and the largest 0.77.
- **Same file.** In 35 sealed repositories, paragraphs credited to Claude score higher than the 2022 text of the same file in 32. Above 20: 20 of 35 against 0 of 35.

## Projects that ban AI text

| 2026 text without AI credit | Projects | Median above 20, new rule | First rule |
|---|---|---|---|
| Projects with a ban | 24 | 2 | 1 |
| Random projects without one, same dates | 71 | 41 | 27 |

Counted by text, the new rule reports 7 of 55 in the ban projects and the first one 4. Of the seven, two are the same outside document whose own policy allows AI, three are generated changelogs at 22 to 26, one is a patchwork at 24, and one is an upgrade guide at 95 that the first rule gave 0.

The upgrade guide looks like AI text despite the ban. An earlier version of this note called it a possible false alarm, because the project's commits showed no sign of AI use. That search had covered only commits that change Markdown files. The full history shows more:

| The guide's author | Before December 2026 | December 2026 |
|---|---|---|
| Commits | 916 in six years | 81 |
| Their messages, median score of 500-word samples | -7 to 5, by period | 67 |
| Messages of 100 words or more | 23 | 32 |
| Their own documentation, median score of 500-word samples | -45 to -22, by period | 46 |
| Commit titles with a list of three | 2 | 25 |
| Commit titles such as `perf(name): …` | 1 | 36 |

- One of this author's commits, made four months after the ban, says it adds "vibe-coded" readmes.
- Another contributor's commit from December 2026 credits Claude as co-author.
- The titles, the length of the messages and the number of commits don't enter the score, and they change in the same month.

None of this proves who wrote the guide, and no commit that changes it names a tool. We traced 811 of its 1,629 flagged words to a commit, all by this author; the rest has since changed or stands in other files. The author's older messages are mostly short bullets, so the documentation is the fairer comparison.

Uncredited documents in the sealed half follow the same course as before: 8% above 20 in the first half of 2025, 25% in the second, 75% in the first half of 2026 and 94% in the second.

## In satz

The rule needed one addition to the engine: `sum`, `min`, `max`, `cv` and `median` now read the `:value` of data rows, each row once. satz and the model give the same score on all 2,469 sealed files of 100 or more words.

At first the rule was slow, because the engine tried each of the 1,000 rows against every sentence. It now looks each row's words up in an index of the sentences, and it matches the data rows once for all files. On 150 of the sealed documents the rule takes 6 ms per file, parsing included. On the old engine it took 92 ms, and the first rule 41 ms, timed in the same run. Both engines give the same findings and scores for `std/prose`, `std/cohesion`, `std/typeset` and `std/ai-text` on 600 documents.

Two forms work without the engine change. A `(not …)` clause that keeps a word's first sentence exceeds the combination limit on many files. One capture per weight, in an alternation, allows only whole-number weights, and a custom weight outside its range would be ignored without a message.

## Limits

- Opus 4.5 rests on 16 sealed documents (69%, interval 44 to 86%).
- Lists of short generated lines hold few of the words that mark human prose and can score just above 20.
- Credit lines show that a tool took part. They don't show how much a person wrote.
- Earlier figures in `satz_rule.md`, `repo_docs.md` and `form_leaks.md` describe the first rule.
- The repository documents date from 2025 and 2026, and models change. The weights need a new fit from time to time.
