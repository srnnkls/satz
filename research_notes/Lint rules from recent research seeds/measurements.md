# Seeds from recent work, measured on our documents

Own measurements behind `joined-and`, `unchanged-state`, `missing-that`, `stock-image` and the wider `denied-alternative`. The [scripts](scripts/) read the folder with the texts from `WORK`, the satz binary from `SATZ` and the checkout from `REPO`. The texts are not in the repository. Groups and checks are those of the [grammar study](../Relational%20and%20grammatical%20lint%20rules/measurements.md).

## How the candidates were found

- **Seeds.** Papers, a vendor guide and user complaints from the last months of 2026, listed in the [report](../../reports/Lint%20rules%20from%20recent%20research%20seeds.md).
- **Mining.** Each sentence of the development documents was reduced to a skeleton: function words stay and every other word becomes a placeholder. 10,899 skeletons occur in at least 5% of Opus 5's documents, 1,497 of them at least five times as often as in human ones. They were grouped and compared with the votes on 87 models and with the quotes of essay readers.
- **Parses.** The same search over grammatical shapes from spaCy's parse led to the joined statements and the clauses without "that".

## Share of documents reported

Praised: 303 pages. Human and both Claude columns: repository documents of the test half. Pairs: 40 human and 33 Opus documents from the same briefs.

| Rule | Praised | Human | Opus 4.x | Opus 5 | Pairs human / Opus |
|---|---|---|---|---|---|
| `joined-and`, above 1.5 per 1,000 words | 5.3% | 1.9% | 3.8% | 28% | 7.5 / 45% |
| `unchanged-state`, above 1 | 2.6% | 1.4% | 24% | 41% | 10 / 24% |
| `missing-that`, any | 11% | 2.8% | 7.7% | 25% | 2.5 / 12% |
| `stock-image`, above 0.5 | 4.0% | 0.5% | 29% | 26% | 0 / 3.0% |
| `denied-alternative` with "never", above 1.5 | 0.3% | 2.8% | 40% | 46% | 10 / 12% |
| two of the six habits of std/grammar | 3.3% | 0.9% | 25% | 58% | 0 / 45% |
| three of them | 1.0% | 0 | 7.7% | 34% | 0 / 21% |

In 350 PEPs and RFCs `joined-and` reports 6.9% and `unchanged-state` 7.4%. The limits come from the development half, where each reports 4% or less of the human and the praised guides.

## What readers quote

Share of sentences that SlopBench readers quoted, against other sentences of the same length, for each half of the tasks. The interval is for the ratio.

| Rule | First half | Second half |
|---|---|---|
| `joined-and` | 17.0% and 12.2%, 1.4 (1.2–1.6), n=648 | 12.3% and 9.5%, 1.3 (1.0–1.6), n=653 |
| `stock-image` | 18.1% and 12.8%, 1.4 (1.1–1.9), n=204 | 17.9% and 9.7%, 1.8 (1.4–2.5), n=184 |
| `missing-that` | 23.0% and 13.4%, 1.7 (1.0–2.5), n=74 | 11.4% and 9.5%, 1.2 (0.5–1.9), n=79 |
| `unchanged-state` | 19.2% and 12.9%, 1.5 (1.0–2.0), n=151 | 9.8% and 10.0%, 1.0 (0.5–1.5), n=112 |
| `denied-alternative` | 19.5% and 12.6%, 1.5 (1.2–2.0), n=226 | 11.4% and 9.6%, 1.2 (0.8–1.7), n=167 |

The images were picked with the quotes from both halves in view, so the second half is no test for `stock-image`. A list picked by documents alone, with every candidate that Opus uses at least five times as often as people, marks 500 sentences there: 15.2% are quoted, 9.6% of the others. That is a factor of 1.6.

## `slop`

Marks per 1,000 words counted again with the new habits added, at the limit that 95 of 100 human documents stay below (11 to 12). None of 3,528 human and praised documents of 300 words or more is reported in any version. The shares are of the documents of that length.

| Marks | Fresh Opus 5 | Fresh Opus 4.x | Opus 5, test half | Pairs, open half | Pairs, reserved half |
|---|---|---|---|---|---|
| eleven, as before | 75% | 66% | 71% | .975 | .918 |
| with images (shipped) | 78% | 68% | 76% | .975 | .934 |
| with joined statements | 79% | 66% | 75% | .957 | .923 |
| with unchanged states, at 11 | 81% | 67% | 78% | .975 | not run |
| with all three, at 12 | 83% | 68% | 81% | not run | not run |

The pairs columns give how often the essay that readers preferred has fewer marks. The reserved half had been opened before. With image lists picked by documents alone it gives .950, .933 and .918, for a lift of at least 3, 5 and 8. The differences between the versions are within the error of 107 pairs.

`slop` leaves out the unchanged states. Models that voters prefer use them more (correlation .32 with the rating, 87 models), and the two halves of the essays disagree.

## Precision of `missing-that`

The first patterns were half wrong, as in "the terminal and the signal is". The shipped rule knows 400 verbs from parsed text, leaves out small words and verbs with two objects, and about nine of ten findings read at random are right.

## Tried and dropped

| Candidate | Why |
|---|---|
| "every" as a habit | `absolute-word` has it |
| "on purpose", "deliberately" | readers don't mind |
| price and trade words ("costs", "buys") | mostly ordinary talk of cost |
| subjects without their noun ("the first refuses") | 14 to 18% against 3 to 4%, but readers don't quote them |
| sentences that end on "it" or an auxiliary | only twice as frequent |
| sentences that open with "A" | readers quote them less |
| "Two things", labels with a colon, "No …" fragments, "is how", "is why", "which is", "whose", paragraph closers, equal openings, short answers, closing adverbs, stacked hyphens | dropped after a first look at counts and quotes |
| "a real", "a clean" | readers quote them (21% against 11%), but there is no plain word to put in place |
| "source of truth", "drift", "stale", "kill", "by hand", "silently" | often ordinary terms in technical text |
