# Does long work make documents harder to follow?

Written on 2027-01-01 (UTC), before the first session.

## Question

Documents that Claude leaves in repositories leave out the words that link ideas, and its documents from a brief do not ([notes](../Syntax%20trees%20for%20prose%20rules/notes.md#it-does-not-hold-from-the-same-brief)). Is the long work before the writing the cause? And what helps the reader: a fresh writer, a plain request, or findings of a linter?

## Design

Ten programming tasks on ten small open-source libraries ([texts](scripts/tasks.py)). Each asks for an investigation, two approaches compared by measurement, a clean implementation and a search for its weak points. All sessions run the same model as subagents of one coding session.

For each task there are four versions of one document, with the same request for topics and length:

| Version | Writer | Knows |
|---|---|---|
| A, end of work | the session that did the work | everything |
| F, fresh | a new session | the task, the diff, the scripts and the raw logs |
| B, plain request | the session of A | revises A for a maintainer who was not there |
| C, linter | the session of A | revises A with the findings of satz (`std/profile/claude-5.5` and `std/terms`) |

The working session hears about a document only when the work is done. B and C both start from A. Odd tasks get B first and even tasks C.

## Measures

1. **Unnamed links** (main measure): the share of links between content words without a word that names them, by the script of the earlier notes.
2. Noun pairs that occur in no post of Stack Exchange, per 1,000 words.
3. Findings of `std/terms` per 1,000 words.
4. **Readers:** four sessions of a smaller model read one version of each task and nothing else. Each version of a document has one reader, and each reader sees all four versions, of different tasks. They answer five questions per task, which I write from the diff and the logs before I read any version. They also list the expressions whose meaning they had to guess.

## What would count

- **The work is the cause** if A has more unnamed links than F in at least 8 of 9 tasks and by 5 points on average.
- **The design misses the effect** if A stays near the 32% of texts from a brief, far from the 52% in repositories.
- **A version helps** if its readers list at least a quarter fewer expressions than those of A, in at least 7 of 9 tasks, and answer as many questions.
- **A parser is worth building** if the work is the cause, and over the 36 texts the share of unnamed links goes with the number of guessed expressions (rank correlation above 0.3).

## Changes before the first document

- Nine tasks instead of ten. The permission check of the coding tool refused to start the session for commander.js (`t07`), and it was not started another way. The limits above were 9 of 10, 7 of 10 and 40 texts.
- The test suites of the projects were not run beforehand, because the same check refused that command. The sessions install what they need and run the tests in their own copies.
- The copies lack the files `AGENTS.md` and `CLAUDE.md` of the projects, so that no project's rules on style reach a writer.

## Known limits

- Subagents see the last messages of the user in the main session. These mention an experiment and a parser, but no documents or style. Both writers are told to ignore them.
- The readers are models of the same family as the writers. They may understand Claude's habits better than people do.
- One text per cell.
