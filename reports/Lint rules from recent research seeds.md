# Four more rules from recent research seeds

Recent complaints about Claude's prose, two papers and a search through our own texts gave four new rules and made one wider. The best of them is `stock-image`, which reports images such as "load-bearing" or "lives in" and names the plain word. `slop` now counts it and finds 78% of fresh documents credited to Opus 5 or later, 74% before, still with no false alarm among about 3,500 human documents.

[S] marks a source read only as a search extract. [own] marks our measurements, described in the [notes](../research_notes/Lint%20rules%20from%20recent%20research%20seeds/measurements.md).

## The rules

The columns give the share of documents reported, among documents that played no part in setting the limits [own].

| Rule | Reports | Praised | Human | Opus 4.x | Opus 5 |
|---|---|---|---|---|---|
| `stock-image` | "load-bearing", "lives in", "the gate" as a habit | 4% | under 1% | 29% | 26% |
| `unchanged-state` | "stays", "remains", "unchanged" as a habit | 3% | 1% | 24% | 41% |
| `joined-and` | ", and the client reads it" as a habit | 5% | 2% | 4% | 28% |
| `missing-that` | "the file the parser reads" | 11% | 3% | 8% | 25% |
| `denied-alternative`, wider | ", not Y" and now ", never Y" as a habit | under 1% | 3% | 40% | 46% |

`std/grammar` now has six habits. 1% of the human documents and 58% of Opus 5's have at least two of them. With four habits it was 41%.

## Where the ideas came from

Anthropic's guide for Fable 5.1 warns of "mannered prose", in which a metaphor replaces the statement ([guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1), [commentary](https://paddo.dev/blog/a-dial-worth-turning/)) [S]. This led to `stock-image`. Its table lists 129 images, each with a plain form: for "load-bearing" it suggests "needed".

Users find Opus 5 clipped and hard to follow ([thread](https://news.ycombinator.com/item?id=49296860), [post](https://dev.to/altryne/its-not-just-you-opus-5-is-a-jargon-douche-but-theres-a-fix-3d8m)) [S]. One clipped form is the clause without "that", which `missing-that` reports. Google's style guide asks writers to include the word because it helps translators ([guide](https://developers.google.com/style/translation)) [S]. Clauses with a pronoun, as in "the file you chose", are easier to read ([study](https://petercgordon.web.unc.edu/wp-content/uploads/sites/17516/2018/08/GordonHendrickJohnsonJML2004.pdf)) [S]. The rule passes them.

A paper on self-correction ("not X, but Y") finds the figure twice as often in speeches by models as in human ones, and about a fifth as often in informal answers. Its authors call these counts suggestive. One instruction cut the habit by half to three quarters ([paper](https://arxiv.org/abs/2607.21498)). I therefore looked at the forms that `denied-alternative` missed and added ", never Y".

`joined-and` and `unchanged-state` came from our own texts. I reduced every sentence to its function words and looked for patterns that Opus 5 uses at least five times as often as people [own].

A second paper warns against fixed lists in general. People ask whether a text suits its setting, so a trait that looks like AI in one setting looks human in another ([paper](https://arxiv.org/abs/2611.08704)). These limits are meant for technical documentation.

## Do readers mind?

They mind images most. Readers of essays quote sentences with an image about 1.6 times as often as others of the same length. I had picked the images after seeing quotes from all the essays, so this figure comes from a second list, picked from documents alone [own].

Sentences with a joined statement are quoted 1.3 to 1.4 times as often [own]. For the other three rules the evidence is open: one half of the essays shows a clear difference and the other doesn't. `missing-that` also has only 79 sentences in the second half [own].

## What `slop` counts

Images are the twelfth mark, at the old limit of 11 per 1,000 words. Of two essays, readers prefer the one with fewer marks in more than nine of ten pairs, as they did with eleven marks [own].

I left the other new habits out. With all of them `slop` would find 83% of the fresh Opus 5 documents. But joined statements agree a little less with readers, and sentences on unchanged states are more frequent in the models that voters prefer [own].

`slop` is weak on the 33 Opus documents written from the same briefs as human ones, where it finds 12%. Two habits of `std/grammar` find 45% of them and none of the 40 human ones [own].

## What did not work

- Subjects without their noun, as in "the first refuses". Four times as many of Opus's documents have them, but readers don't quote them [own].
- "A real" and "a clean". Readers quote them twice as often as other sentences, but there is no plain word to put in their place [own].
- Talk of price and trade, as in "costs" and "buys". Most findings were about actual cost [own].
- Openers such as "Two things", and sentences that end on "it". The differences were too small [own].

I found no study on metaphor overuse in current models. The evidence for `stock-image` is the guide and our own counts.
