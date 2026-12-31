# Seven rules on grammar and relations, and why similarity failed

satz has a new module, `std/grammar`, with seven rules that look at how the parts of a sentence relate, and how a sentence relates to the text before it. The strongest reports half of the documents that Claude Opus 5 helped write and 1% of the human ones. Rules built on semantic similarity did not work, since Opus repeats itself less than people do.

[S] marks a source read only as an abstract or a search extract. [own] marks our measurements, described in the [notes](../research_notes/Relational%20and%20grammatical%20lint%20rules/measurements.md).

## The rules

The columns give the share of documents that a rule reports, among documents that played no part in setting the limits [own].

| Rule | Reports | Praised | Human | Opus 4.x | Opus 5 |
|---|---|---|---|---|---|
| `acting-thing` | "the gate refuses", "the headers carry" as a habit | 4% | 1% | 29% | 52% |
| `trailing-so` | sentences that end ", so the second call is free" as a habit | 4% | 3% | 9% | 32% |
| `absent-subject` | "nothing reads the file", "no job waits" as a habit | 1% | 3% | 15% | 26% |
| `unmet-noun` | "the gate" in a text that has mentioned no gate, as a habit | under 1% | 5% | 11% | 16% |
| `needless-own` | "the parser's own table" | 5% | 2% | 9% | 29% |
| `what-cleft` | "the lock is what keeps the order" | under 1% | 1% | 8% | 8% |
| `verdict-opener` | a sentence that opens "That is a" | 11% | under 1% | 5% | 8% |

Two of the four habits in one document are the best sign. They occur in 1% of the human documents and 41% of Opus 5's.

`acting-thing` reports a relation between two words. "Carries" is fine after "the rider" and becomes a habit after "the response", "the row" and "the flag". Opus 5 uses "carries" with a thing 58 times as often as people do, "refuses" about 100 times. Users have noticed it too and describe Opus 5 as "constantly using inanimate nouns as the subjects" ([thread](https://news.ycombinator.com/item?id=49296860)) [S].

`unmet-noun` needed a new test in the query language. `(new ?w)` holds when the file has not used a word before, singular or plural. The rule leaves out about 420 nouns that people treat as known, such as the browser and the caller.

## How far to trust them

In documents written from the same briefs, the four habits still separate Opus from people: 15 to 30% of Opus's against 2.5 to 7.5% of the human ones [own]. These are only 33 documents by Opus and 40 by people.

Whether readers mind is less clear. They quote sentences with a verdict opener or a what-cleft as bad more than twice as often as others. For `unmet-noun`, `trailing-so` and `acting-thing` the difference is about two percentage points, and for `absent-subject` and `needless-own` there is none [own]. Professional editors left most of these constructions in place. The habits are therefore evidence of machine writing first, and advice on style second.

Scientific prose uses things as subjects as a matter of course ([study](https://www.researchgate.net/publication/222860315)) [S]. The rule only counts about 30 verbs, and a file must exceed the rate that 96 of 100 human documents stay under.

The documentation of satz exceeds two of the limits itself. `docs/query.md` has "holds" with a thing as its subject eleven times.

## What did not work

- **Repetition by meaning.** Neighbouring sentences are less alike in Opus's documents than in human ones, a cosine of 0.29 against 0.39 [own]. Embeddings also can't tell a restatement from its opposite: a sentence and its negation score .98, a sentence with a synonym .88 ([notes](../research_notes/Relational%20and%20grammatical%20lint%20rules/relations.md)).
- **Sentences without a link to the one before.** Readers quote them twice as often, but the ones I read in documentation were ordinary continuations [own].
- **Odd word pairs.** Opus joins more words that human text never joins. The difference is gone when both write about the same topic [own].
- **Headings repeated by the first sentence.** People do it ten times as often as Opus 5 [own].
- **Labels repeated by their list item.** This happens to 8.5% of the labels in human lists and 1% of those by Opus 5. A table cell that repeats its column header is rare on both sides [own].
- **Sentences that open "Rather than".** Annotators found them annoying ([study](https://arxiv.org/pdf/2610.10092)), but 2.1% of the human documents and 0.1% of Opus 5's have one [own].
- **Rules that need a parser.** Long gaps between subject and verb and sentences without a verb are frequent in Opus's repository documents. In documents from the same briefs the difference is gone [own].

Some well-known marks bother readers less than expected. Lists of three, closing "-ing" clauses and short sentences after long ones are quoted less often than other sentences of the same length [own].

## Would a tagger help?

Not enough for now. A part-of-speech tagger of about 0.5 MB could run in under a millisecond per file, but in documentation it often reads a verb as a plural noun, as in "`x` names a pattern" ([tagging in Rust](../research_notes/Relational%20and%20grammatical%20lint%20rules/tagging_in_rust.md)).

The one rule that could gain is `acting-thing`. In a sample of each document, spaCy's tags find 56% of Opus 5's documents with it, and the determiner and the "-s" alone 34%. Plural subjects make up a good part of the gap. satz now finds many of them with an ending in a phrase table: `{det-plural} ... *s {act-plural}` holds "the two headers carry" [own].

## Next step

`slop` could count the habits. A document with either a `slop` finding or two habits covers 66% of Opus 5's documents, where `slop` alone finds 53%. It would also report 0.5 to 1.3% of the human documents, against none now [own].
