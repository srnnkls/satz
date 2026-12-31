# Documents in public repositories (own measurement, 2026-12-30)

> These figures describe the first version of the rule. `improved_score.md` describes the current one.

The 33 technical documents of `doc_pairs.md` came from one coding session. This run tests `ai-wording` on documents that many people committed with Claude. Scripts: `scripts/repo_docs/`. The document texts and the repository names are not in this repository.

## How the documents were chosen

The rules below were fixed before anything was scored.

- **Repositories.** The archive of pull request descriptions used in `rule_run.md` names the repository of each PR. 562 owners had a PR credited to Opus 5, 5.5 or 5.6, and one repository was taken per owner. For the human side, 1,200 owners were drawn at random from PRs dated before March 2025.
- **Documents by Claude.** Markdown files added since February 2026 by a commit whose co-author line names one Claude model, Opus 5 or later, and no other coding tool. Commits that add more than five Markdown files were skipped, because they often move or import text.
- **Human documents.** Markdown files as they stood on 30 November 2022, the day ChatGPT was released.
- **Both.** Agent instructions, plans, briefs, handoffs, prompts, templates, changelogs, licenses, blogs, tests and translations were left out by path. Documents are in English, with 300 or more prose words as satz counts them. One document per repository, picked by a hash of its path.

## Results

Share of repositories whose document scores above the limit, with 95% intervals.

| Limit | Credited to Opus 5 or later (307) | Human, 2022 or earlier (250) |
|---|---|---|
| 10 | 98% (95 to 99) | 2.0% (1 to 5) |
| 20 (default) | 97% (95 to 98) | 0.4% (0 to 2) |
| 45 | 93% (89 to 95) | 0.4% (0 to 2) |

The median score is 117 against -95, and the AUC is 0.997. By version at 20: Opus 5 77 of 78, Opus 5.5 203 of 209, Opus 5.6 18 of 20.

## Checks

- **Same kind of file.** READMEs: 38 of 38 credited, 0 of 119 human. Files with names such as install, usage, FAQ, architecture or guide, READMEs included: 66 of 68 against 0 of 159.
- **Same repositories.** 30 of the 562 repositories already held a usable document in November 2022. None of the 30 is reported (highest score 6). In the 11 repositories with both kinds, the credited document is reported every time and the old one never.
- **Length.** 300 to 500 words: 71 of 75. 1,000 words and more: 117 of 119.
- **No single word decides.** The 20 words that contribute most make up 41% of the gap between the two group averages.
- **Lowest score.** The credited file with the lowest score (-90) is a font license, so its text was copied from people.
- **Older rules.** Any `std/prose` or `std/cohesion` rule fires on 57% of the credited documents and 22% of the human ones. `bold-run-in-head` fires on 79% and 41%.

## Limits

- The two groups also differ in form: layout and counts alone, without any words, separate them with an AUC of 0.973. `form_leaks.md` repeats the comparison with form held equal, and the score still separates them.
- They differ in age as well. `form_leaks.md` finds no drift in human documents up to early 2025, and low scores in 2026 for projects that ban AI text.
- A co-author line says that Claude took part. How much a person wrote or edited is unknown.
- Many credited documents are design notes and reports for the project's own use. The check on file names above covers documents for readers.
- Only repositories in the PR archive could be drawn, and 60 of the 562 could not be cloned.
- 33 documents written in one session gave 58%. Those followed briefs taken from famous documents, and 12 repeat parts of them.
