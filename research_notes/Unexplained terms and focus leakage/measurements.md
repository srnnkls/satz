# Unexplained terms and focus leakage

Own measurements behind `unexplained-term` and `unseen-work` in `std/clarity`. The documents are those of the [profiles study](../Model%20and%20vendor%20profiles/measurements.md), plus 2,460 pages of praised documentation from before November 2022. The [scripts](scripts/) read them from `WORK` and the satz binary from `SATZ`.

Focus leakage is the name for a habit of models: names and remarks from the work on a text end up in the text, where the reader can't resolve them.

## Length and abstraction

Medians over documents of 300 words or more, unless the row says otherwise.

| | Human | Claude 4.5–4.7 | Opus 4.8 | Claude 5 | Claude 5.5 | Gemini |
|---|---|---|---|---|---|---|
| Median length in words | 578 | 735 | 704 | 845 | 727 | 511 |
| Abstract nouns per 1,000 words | 7.3 | 24.5 | 29.5 | 26.5 | 19.5 | 20.8 |
| Files with 3 or more unexplained terms per 1,000 words | 2% | 13% | 23% | 17% | 9% | 8% |
| Paragraphs of 30 words or more that name nothing concrete | 7.9% | 4.1% | 2.2% | 4.5% | 3.0% | 1.6% |

The list of abstract nouns was written by hand with the favourites of Claude in it, so the gap is likely overstated. Models name files, figures and functions more often than people do. What is missing is the explanation of their terms.

## unexplained-term

The rule looks for the first "the X gate" in a file that has used neither "X gate" nor "gate" before.

1. With any noun, the pattern says little: 2.7 per 1,000 words in human files, 4.3 in those by Claude 5.
2. Terms that two human projects or pull request authors used are left out. The pull requests are from the first quarter of 2025.
3. Nouns such as "path", "flow", "layer" and "loop" were dropped. Half of their findings were clear to a reader.

| Files with a finding, both halves | Human | Praised | Claude 4.x | Claude 5 | Claude 5.5 | Gemini | Codex |
|---|---|---|---|---|---|---|---|
| `unexplained-term` | 0 / 0 | 0.2% | 4.2 / 4.5% | 4.0 / 8.0% | 3.5 / 2.4% | 0 / 0 | 6.7 / 13.3% |
| `unseen-work` | 0 / 0 | 0.4% | 1.6 / 0% | 3.2 / 1.4% | 0.6 / 1.2% | 0 / 0 | 6.7 / 0% |

The findings were read in five rounds, and each of the first four changed the rule. In the last round, with findings that had not been read before, a person called about 24 of 26 unclear or needlessly abstract. The model that wrote the rule had counted 17 from excerpts. With the full sentences it counted 9 as unclear and 5 as arguable, since it passed every term it could work out from the context. Two of the 26 had code between the words and one took a verb for a noun; the rule now skips all three.

Essay readers quoted 15.2% of the sentences with such a term as bad, against 11.4% of others of their length. With 99 sentences that can be chance.

Neither rule is in a [profile](../../docs/rules.md#profiles), since a profile takes rules that report at least 10% of the documents.

## padding-noun

"The endpoint surface" says no more than "the endpoints". The rule reports the first use of each pair of a word and a noun from the `padding` table. Adjectives before the noun and terms from the `established` table are left out. Share of files with a finding, by noun:

| | Human | Praised | Claude 4.x | Claude 5 | Claude 5.5 |
|---|---|---|---|---|---|
| surface | 0 | 0 | 2.9% | 4.6% | 0.8% |
| machinery | 0 | 0.5% | 0.5% | 1.1% | 0.3% |
| posture | 0 | 0 | 0.2% | 0.5% | 0 |
| story | 0.2% | 0.2% | 1.1% | 0.5% | 0.2% |
| path | 0.4% | 1.1% | 8.9% | 13.6% | 6.0% |
| layer | 0.9% | 0.6% | 2.9% | 3.9% | 1.2% |
| flow | 0.2% | 0.2% | 1.3% | 2.7% | 1.2% |
| loop | 0.4% | 1.1% | 2.4% | 2.5% | 1.7% |
| side | 0.2% | 0.7% | 1.4% | 2.3% | 1.5% |
| half | 0 | 0.1% | 0.4% | 2.3% | 0.3% |
| boundary | 0 | 0.5% | 5.1% | 4.1% | 1.7% |
| shape | 0 | 0.2% | 1.8% | 3.5% | 1.1% |

The first four nouns are in the table of the rule. Whether the others belong there depends on how a person judges a sample of their findings.

## Other signs of the writer's work

Share of files with at least one use:

| | Human | Claude 5 | Claude 5.5 | Rule |
|---|---|---|---|---|
| "already" | 26% | 74% | 47% | none, readers quote these sentences less often than others |
| "still" | 21% | 59% | 55% | none, readers quote them as often as others |
| "verified", "measured", "confirmed" | 4% | 50% | 40% | none, a reader can use the result of a check |
| a check with its date | 0 | 9% | 7% | none, the date tells how old the result is |
| "no longer" | 7% | 14% | 17% | none, it helps those who know the earlier state |
| "the old", "the earlier" | 4% | 14% | 18% | none, for the same reason |
| "this session", "this pass", "this change" | 5% | 16% | 12% | `unseen-work`, for a session only |
| "an earlier version of this section" | 0 | 2% | 1% | `unseen-work` |
