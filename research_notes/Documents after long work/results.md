# Results: long work did not make these documents harder to follow

Run on 2027-01-01 and 2027-01-02 (UTC) by the [protocol](protocol.md). Nine tasks, 36 documents of about 750 words, all tests of the nine projects passing.

**Decision: the parser is not built.** Neither of its two conditions holds.

**What this cannot say:** the documents written for it hardly have the problem that the parser was meant to find, so they do not show whether it would help on texts that do. A later test uses real documents in which [readers got stuck](../Where%20readers%20get%20stuck/results.md). Unnamed links do not show those places either.

## The limits set in advance

| Limit | Result | Met |
|---|---|---|
| The work is the cause: A has more unnamed links than F in 8 of 9 tasks and by 5 points | A 25.9%, F 27.0%; A higher in 4 of 9; difference −1.1 points, standard error 1.3 | no |
| The design misses the effect: A stays near 32% | A lies between 20% and 33% | yes |
| A version helps: a quarter fewer guessed expressions than A in 7 of 9 tasks, and as many answers | B in 4 of 9, C in 2, F in 2 | no |
| Parser: unnamed links go with guessed expressions, rank correlation above 0.3 | −0.08 in the first set of readers, −0.11 in the second | no |

A true difference of 5 points between A and F would lie more than four standard errors from what was measured.

## All measures

| | A, end of work | F, fresh | B, plain request | C, linter |
|---|---|---|---|---|
| Unnamed links | 25.9% | 27.0% | 26.2% | 24.0% |
| Noun pairs in no post, per 1,000 words | 1.8 | 2.6 | 1.7 | 1.6 |
| Findings of `std/terms` | 0 | 0 | 0 | 0 |
| Findings of `std/profile/claude-5.5` | 162 | 184 | 165 | 37 |
| Right answers, of 45 (both sets) | 43.5 | 43.5 | 43.5 | 43.5 |
| Guessed expressions, both sets | 9 | 14 | 1 | 9 |
| Ease, 1 to 7, both sets | 5.6 | 5.4 | 5.7 | 5.7 |

- **The questions were too easy.** Readers answered 97%. What they missed was missing in the text, and every version misses 1.5 points in sum. So the questions say nothing about the versions.
- **Readers had to guess little.** Two readers together name about one expression per document, and for 20 of the 36 documents neither names any. That is too few for the limits above. B has the fewest, 1 against 9 in A (fewer in 5 tasks, more in 1). This is a hint that a plain request helps, and no proof.
- **The linter changed the text and no reader noticed.** The sessions removed 77% of the findings. Answers, guesses and ease stay the same. Unnamed links fall in 8 of 9 tasks, by 1.9 points.
- **Fresh writers brought no gain.** In one task the fresh text lacks two facts that A has, and in two others it has one that A lacks. One writer reported a fault of the change that the working session had missed.

## What readers had to guess

33 entries. Three more were about "the task", which stands in one of my questions and in no document, and are left out everywhere. Most of the 33 name something from the work that the text does not introduce: "the `renames` counter", "the alternative we tried", "the fork fix", "the memo", "an independent reference", "`test_sleeps`", "the map". That is the leak the earlier notes describe, at about one in 1,600 words read. They are ordinary noun phrases with "the" or a name in code. Telling them apart needs to know what was introduced before, and a syntax tree does not say that.

`unmet-noun` found one of them (`renames`). `std/terms` found none.

## What stays open

Claude's documents in project repositories have about twice as many unnamed links as these. Two explanations are now unlikely:

- **Long work before the writing:** see above.
- **Lists instead of running text:** paragraphs alone show the same.

| Unnamed links | Human | Proposals | Claude 5 | Claude 5.5 |
|---|---|---|---|---|
| in paragraphs | 38% | 35% | 56% | 51% |
| in list items | 40% | 37% | 60% | 53% |
| documents with at least 80% running text | 38% | 35% | 57% | 51% |

(130 documents per group, 18 to 85 in the last row; [script](scripts/kindof.py).)

Left are the request ("for the project", with topics and a length, against notes that nobody asked for in this form), instructions and older notes in those repositories, work over many days, and the version of the model. This experiment cannot tell them apart.

## For satz

- No parser, no sentence nodes in `sq`, and no rules for a missing "that" or "which".
- Of the 37 findings left in version C, 15 are from `absolute-word`, 10 from `unchanged-state` and 6 from `unmet-noun`. The sessions changed most places that `absolute-word` reports (44 of 59) and hardly any of the other two (6 of 22).
- "Every five minutes" is no absolute claim, and `absolute-word` no longer counts it. That removes 3% of its findings on documents of Claude 5.5 (3,098 to 3,018 in 400 files) and 4% on human ones (75 to 72).
- `std/terms` is silent on all 36 documents. It neither disturbs nor helps here.

## Deviations

- Before any reader started, a second set of four was added with another assignment. The first set decides. The two sets agree on ease (rank correlation 0.72) and less on guesses (0.45).
- B and C of `t03` correct one wrong fact of A.
- F of `t03` and `t06` contain figures from the writer's own checks. F of `t09` infers a rejected design from its timings.
- I saw one paragraph of a document while building the packets, and which reader had which version. The answers were marked without either.
- The limits of the protocol stand: the readers are models of the same family, and there is one text per cell.
