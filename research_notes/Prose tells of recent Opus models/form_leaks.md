# Does `ai-wording` read wording or form? (own measurement, 2026-12-30)

> These figures describe the first version of the rule. `improved_score.md` describes the current one.

`repo_docs.md` compared documents credited to Claude in 2026 with human documents from 2022. The groups differ in more than their author: layout, length, kind of document and age all differ. This run asks how much of the result those differences explain. Scripts: `scripts/form_leaks/`. Document texts and scored repository names are not in this repository.

## Form alone separates the first groups

A classifier that sees no words, only layout and counts (headings, lists, links, inline code, bold, semicolons, paragraph and sentence length and so on), reaches a cross-validated AUC of 0.973 on the 307 credited and 250 human documents. It catches 67% at 1% false alarms. The earlier 97% against 0.4% therefore can't show by itself that the rule reads wording.

## With form held equal, the score still separates

All rows use the same 557 documents unless stated. "Above 20" is the rule's default limit.

| Test | Claude above 20 | Human above 20 | AUC of the score |
|---|---|---|---|
| All documents | 97% | 0.4% | 0.997 |
| 42 pairs with equal form (form AUC 0.516) | 39 of 42 | 0 of 42 | 0.985 |
| First 250 words of plain sentences, no lists, headings, code, links, dashes or emphasis | 96% of 210 | 2.2% of 178 | 0.992 |
| Twelve runs of exactly 20 words, so that sentence length plays no part | | | 0.991 |
| Function words only (90 of the 400 entries) | | | 0.956 |
| Without the half of the entries that vary most by kind of human document | | | 0.963 |

Two further checks:

- **Shuffled weights.** The same 400 entries, with weights swapped at random among entries of similar frequency, 2,000 times. The median gap between the groups is 5 (95% of runs between -69 and 73, largest 119). The real gap is 249.
- **Pull requests.** On the first 120 words of plain sentences, the score has an AUC of 0.984 for Opus 5, 0.975 for 5.5 and 0.976 for 5.6 against 1,190 human PRs. At that length it catches 76%, 65% and 55% at 1% false alarms.

## Same file, old text against Claude's additions

The history of 94 files, one per repository, holds text from 2022 and paragraphs that commits credited to Claude added later. Project, topic and kind of document are the same.

| | Claude's paragraphs | 2022 text |
|---|---|---|
| Median score | 44 | -99 |
| Above 20 | 59 of 94 | 0 of 94 |

The added text scores higher in 88 of 94 files, and in 66 of 69 when only plain sentences count. The share above 20 is lower than for whole documents because many of these additions come from Opus 4.x and because added paragraphs have to fit the page around them.

## Has human writing drifted?

Documents that repositories added without any AI credit, by date. These repositories were drawn at random from PR owners active before March 2025.

| Added | Documents | Median | Above 20 |
|---|---|---|---|
| to 2019 | 78 | -98 | 1% |
| 2020 to 2022 | 75 | -85 | 0% |
| 2023 | 46 | -88 | 0% |
| 2024 | 66 | -98 | 2% |
| 2025, first half | 58 | -85 | 0% |
| 2025, second half | 21 | -35 | 5% |
| 2026, first half | 24 | 17 | 46% |
| 2026, second half | 36 | 80 | 72% |

Ten years show no trend, then the score jumps within twelve months. Repositories chosen because they later credited Claude show the same course (1% in 2024, 89% in the second half of 2026).

The jump has two possible causes: people let AI write without crediting it, or people now write like AI. Projects that refuse AI text help to tell them apart.

### Projects that ban AI text

We scanned the contribution rules of 17,960 repositories and read the candidates by hand, without scores. (One of the chosen projects had been scored before.) 43 projects refuse AI-written contributions or AI-written documentation, Zig among them. Only text added after the ban, or after 1 October 2025 if the ban is older, and without AI credit counts. For comparison, 155 random projects without such a rule went through the same code with the same start dates.

| Projects | With 300 words or more | Median project above 20 |
|---|---|---|
| Ban, no commit credits a named AI tool since | 25 | 2 (8%, 95% interval 2 to 25) |
| No ban | 76 | 29 (38%, 28 to 49) |

The difference has p = 0.005 (Fisher), and 8 × 10⁻⁷ by rank test on the scores. By text, 5 of 56 score above 20 with a ban and 108 of 204 without. So projects that say they write without AI mostly still score like human text from 2022.

- Of the 14 ban texts whose form looks like Claude's, 3 score above 20.
- We opened the five texts above 20. One names Claude as its author. Two hold the same document from a bundled outside module whose own policy allows AI. The other two say nothing about AI and may be false alarms. Texts below 20 did not get this second look, which is why the table keeps all five.
- Four ban projects credit named AI tools anyway after their own rule. Three of the four have a median above 20. Counted with the 25, the ban row becomes 5 of 29 (17%).

## Older Claude versions are mostly missed

Whole documents added in 2025 and 2026, one per repository and version.

| Credited to | Documents | Median | Above 20 |
|---|---|---|---|
| Opus 4.5 | 27 | -25 | 15% |
| Opus 4.6 | 72 | -1 | 35% |
| Opus 4.7 | 60 | 47 | 73% |
| Opus 4.8 | 74 | 70 | 84% |
| Opus 5 | 80 | 124 | 99% |
| Opus 5.5 | 125 | 102 | 91% |
| Opus 5.6 | 19 | 103 | 100% |
| Fable | 84 | 91 | 93% |
| Sonnet | 63 | 35 | 56% |
| Codex | 21 | 54 | 86% |
| Copilot | 45 | 8 | 42% |

The rule fits the wording of Claude 4.7 and later. The absence of a finding says little about text by Opus 4.5 or 4.6.

## Limits

- A ban is a rule, and nobody can check that contributors follow it. Projects that ban AI may also attract people with a distinct style.
- 25 projects leave a wide interval: the true share could be as high as 25%.
- Most ban texts are patches to existing pages, which are shorter and less uniform than new documents. The control projects were measured in the same way.
- Uncredited text in 2026 can't be labelled one document at a time. The rise shows that uncredited AI text is common, and it does not show who wrote a given file.
- The weights were fitted on Claude's rewrites. As people pick up its wording, false alarms will rise, so the ban group should be measured again.
