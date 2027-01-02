# Where readers get stuck: a test set from review comments

2027-01-02 (UTC). Can anything in the text show where a reader will not understand it? To test that, people have to have marked such places, in real documents and without knowing about the test.

**Result: nothing measured in the text shows it.** That holds for sentence structure, the share of unnamed links, rare or new terms, and satz's rules. So I build no parser and add no rule. A model that reads the whole text was not tested here; that is the next step, in [Models of opaque language](../Models%20of%20opaque%20language/).

## The test set

Reviewers on GitHub comment on single lines of documentation, and some comments say that the line is not understood: "what does X mean here?", "this term has not been introduced yet". [GitHub Archive](https://www.gharchive.org/) publishes these comments with the changed lines up to the commented one.

- 1,800 hours drawn at random, from January 2023 to June 2026 ([hours](scripts/hours.py)): 5.2 million review comments, 512,000 of them on documentation.
- Left after removing bots, replies and authors commenting on their own change: 235,898. Of these, 95,427 concern running English text.
- A [filter](scripts/asks.py) picked candidates. I read them without seeing the line they point at and kept **595 comments from 486 repositories** in which the reader did not understand. 278 name the word or phrase, 300 mean the whole sentence, 17 ask what "it" or "this" refers to.
- The comparison: 1,785 comments about something else, and all other sentences of the same documents.

No text, name or label of the set is in this repository, since the comments belong to other people.

## What does not show it

Each commented sentence was compared with sentences of about the same length in the same document. 50% means no difference.

| | Reader asks what it means | Other comments |
|---|---|---|
| Share of unnamed links is higher | 49% | 48% |
| Sentence is more deeply nested | 48% | 51% |
| More compound nouns | 47% | 49% |
| More rare words | 48% | 48% |
| More words that are new in the document | 36% | 35% |
| More "this" and "it" | 49% | 50% |

412 cases could be compared. None of the 40 measures differs from the other comments by three standard errors; the largest differences are about the size that 40 tries produce by chance. New words are low in both groups because comments stand at the end of the quoted part, where more has been introduced.

**Whole documents** differ as little: the share of unnamed links is higher in the document with a stuck reader 47% of the time (293 against 744 documents).

**The phrases the readers named** look like all others. A model over 30 properties (new, rare, in no post of Stack Exchange, compound, explained nearby and so on) ranks the right phrase above another one of the same line 56% of the time.

Roughly four in ten of the named phrases are ordinary words whose meaning stays open in that place: "commercial", "pool", "hops", "default", "fully". About one in six is an abbreviation or the name of a product. The rest are terms of the project, such as "provisioning maturity".

## Can the method find anything at all?

Yes. Comments with a known cause in the text point at the right sentence:

| Comment says | Measure | Right |
|---|---|---|
| the sentence is too long | length | 71% (79 cases) |
| passive | passive verbs | 66% (80) |
| spell out the acronym | abbreviations | 62% (132) |

## A model as reader

A model read 120 documents without the comments and picked the three least clear sentences in each. In 60 documents a person had got stuck. The model picked that sentence in 32% of them. In the other 60, where the comment was about something else, it picked the commented sentence in 33%. Chance gives 18%.

One model read each document once. With 60 documents per group, the test reliably shows only differences of about 25 points or more, so it is too small to rule out a weaker effect.

## AI-written documents

Documents grouped by satz's AI score, October 2025 to June 2026:

| | Score below 0 | 0 to 20 | 20 to 40 | Above 40 |
|---|---|---|---|---|
| Comments | 4,159 | 2,784 | 1,798 | 1,360 |
| Asks what it means | 4.8% | 4.8% | 4.2% | 4.7% |
| Wants it removed | 4.4% | 5.6% | 7.1% | 5.1% |
| Mentions AI | 0.6% | 2.0% | 1.8% | 2.6% |

Reviewers do not ask about meaning more often in AI-written documents. What they stumble over there are often figures of speech and names from the work: an interface that does not "invent", a "design contract", "knobs", a "generation loop".

These are shares of comments. How many unclear places a document has, or how many reviewers pass over them in silence, the data does not show. "Asks what it means" counts what the filter found. In the part I read by hand, almost four in ten of those comments were about something else.

## satz's rules

Findings on criticised lines, against the number expected from the share of words in those lines. Criticised means: not understood, to be removed, repetitive or too vague (1,567 documents).

| Rule | Found | Expected | Ratio | Ratio for other comments |
|---|---|---|---|---|
| `long-sentence` | 35 | 26.1 | 1.3 | 0.9 |
| `praise-word` | 13 | 15.2 | 0.9 | 0.5 |
| `wordy-phrase` | 21 | 25.4 | 0.8 | 0.8 |
| `bracketed-remark` | 7 | 8.9 | 0.8 | 0.7 |
| `unmet-noun` | 3 | 4.5 | 0.7 | 0.9 |
| all | 167 | 178.3 | 0.9 | 0.8 |

- Only `long-sentence` has both enough findings and some support.
- `unmet-noun` is meant for this very problem and does not find these places.
- `unexplained-term` and `coined-terms` found nothing on any commented line, `padding-noun` one. In 3,970 documents and a million words they report 22 places in all, which is too few to judge them.

The rules come from comparing AI text with human text and from what editors change. This set does not confirm that they mark what reviewers object to.

## Limits

- I labelled the comments alone, in one pass.
- A line without a comment is not proven clear. Reviewers ask about some of the unclear places only.
- Reviewers often know the project. Someone from outside gets stuck more often and elsewhere.
- Most of the documents were written by people.

## For satz

- No parser, and no new rule.
- Whether a phrase is clear depends on what its reader knows. satz can hold that knowledge as a list of phrases that lost you, each with the plain words for it:

```toml
[lint]
enable = ["stock-image"]

[lint.config.stock-image]
max = 0
min-places = 1
min-words = 0

[lint.data]
images = { "design contract" = "the rules a subclass must follow", "knobs" = "settings" }
```

## Scripts

`hours` and `collect` fetch the comments. `units` cuts the text into sentences, `asks` and `cases` find candidates, `groups` joins the labels. `measure` runs the tagger and satz; `sentences`, `documents`, `phrases` and `rules` compare; `control` is the counter-test. They read and write in the current directory. Set `SATZ` to the binary, `EMPTY` to an empty directory and `PAIRS` to the counts of noun pairs.
