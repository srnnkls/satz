# Grammar, relations and similarity measured on our documents

Own measurements behind the module `std/grammar` and the test `(new ?w)`. The [scripts](scripts/) read the folder with the texts from `WORK`, the satz binary from `SATZ` and the checkout from `REPO`. The texts are not in the repository.

## Documents

The groups are those of the [praised documentation study](../Praised%20technical%20writing%20before%20AI/measurements.md): praised sets as of 2021, ordinary human documents, and repository documents credited to Claude Opus 4.x or to Opus 5 and Fable 5 or later. Projects are split by a hash of their name. Limits come from the development half, and the tables show the held-out half unless they say otherwise.

Three checks go beyond the comparison of groups:

- **Pairs:** 40 human and 33 Opus documents of 300 words or more, written from the same briefs, so that the topic is the same on both sides.
- **Readers:** sentences that readers of SlopBench quoted as bad, against other sentences of the same length. 11 to 12% of ordinary sentences are quoted.
- **Editors:** AI drafts before and after professional writers edited them (LAMP, non-fiction).

## Constructions found with a parser

spaCy's `en_core_web` parse, about 60 constructions. The columns give the share of guides over a limit set at the 95th to 97th percentile of the human ones, and in the last column the share of the pairs' documents.

| Construction | Praised | Human | Opus 4 | Opus 5 | Pairs human / Opus |
|---|---|---|---|---|---|
| thing with a verb for people | 4.5% | 2.1% | 27% | 57% | 0 / 33% |
| ", so" and a full clause at the end | 5.3% | 1.6% | 11% | 34% | 0 / 33% |
| "nothing" or "no X" as the subject | 0.8% | 0.5% | 2% | 13% | 0 / 12% |
| possessive of a thing | 14% | 2.1% | 5.1% | 27% | 0 / 0 |
| ten words or more between subject and verb | 1.2% | 4.9% | 11% | 22% | 7.5 / 0% |
| sentence without a verb | 2.0% | 3.0% | 17% | 21% | 2.5 / 0% |
| commenting apposition at the end | 0 | 0.5% | 20% | 19% | 2.5 / 3.0% |
| list of three | 4.5% | 1.6% | 3.1% | 16% | 2.5 / 6.1% |

The three constructions that hold in the pairs can be found with a determiner, a word list and the `-s` of the verb. The ones that need a parse, such as the distance between subject and verb, don't hold there.

## What readers quote

Odds ratios for being quoted, with length and position in the text held equal (Mantel-Haenszel).

| Construction | Odds ratio | z |
|---|---|---|
| sentence that opens "That is a" | 1.88 | 3.7 |
| commenting apposition at the end | 1.49 | 2.3 |
| no shared meaning with the sentence before (cosine under .05) | 1.36 | 3.3 |
| relative clause without "that" | 1.33 | 3.1 |
| "the X" as subject, X not mentioned before | 1.30 | 3.0 |
| ", so" and a clause at the end | 1.22 | 1.1 |
| "nothing" or "no X" as the subject | 1.02 | |
| thing with a verb for people | 1.01 | |
| list of three | 0.76 | |
| "-ing" clause at the end | 0.63 | |
| short sentence after a long one | 0.55 | |
| same opening as the sentence before | 0.52 | |

## Embeddings

Model2Vec potion-base, the model that satz embeds.

- Neighbouring sentences have a mean cosine of 0.29 in Opus's documents and 0.39 in human ones. List items and closing lines are less alike in Opus's documents too.
- Sentences that add no new word are quoted less than others (3.7% against 11.5%) and are more common in human documents.
- A cosine under .05 to the sentence before doubles the share of quoted sentences (18% against 9%, n=315). In documentation, 1.5 to 2.1% of the human and 3.9% of Opus's sentences are like that, and the ones I read continue the thought normally in other words.
- Pairs of words that human text never joins make up 31 to 36% of the pairs in human and 56 to 64% in Opus's documents. The difference comes from the topics: it is gone in the same-brief pairs.
- A heading repeated by its first sentence: 4 to 5% of the human sections, 0.4% of Opus 5's.

## Three candidates from the literature

Documents of 300 words or more, both halves together ([script](scripts/three.py)).

| Candidate | Praised | Human | Opus 4 | Opus 5 |
|---|---|---|---|---|
| documents with a sentence that opens "Rather than" | 3.6% | 2.1% | 1.1% | 0.1% |
| documents with a column whose cells repeat its header | 0.3% | 0.1% | 1.9% | 1.4% |
| bold list labels that the item starts by repeating | 7.2% | 8.5% | 0.7% | 1.0% |
| bold list labels whose item adds at most one word | 1.2% | 2.3% | 0.8% | 1.1% |

None of them became a rule.

## The module as shipped

Share of documents with 300 prose words or more that a rule reports. Praised sets count equally. `needless-own`, `what-cleft` and `verdict-opener` report each place, the others from two places on.

| Rule | Limit | Praised dev / test | Human dev / test | Opus 4 dev / test | Opus 5 dev / test | Pairs human / Opus |
|---|---|---|---|---|---|---|
| `acting-thing` | 0.75 | 2.7 / 4.2 | 1.3 / 1.1 | 23 / 29 | 58 / 52 | 2.5 / 15 |
| `trailing-so` | 2.25 | 3.0 / 4.1 | 2.9 / 2.8 | 11 / 9.3 | 32 / 32 | 2.5 / 30 |
| `absent-subject` | 1.5 | 4.0 / 0.7 | 1.4 / 2.9 | 15 / 15 | 31 / 26 | 7.5 / 15 |
| `unmet-noun` | 3 | 0.6 / 0.2 | 3.6 / 4.7 | 9.8 / 11 | 16 / 16 | 2.5 / 18 |
| `needless-own` | | 5.9 / 5.1 | 2.5 / 1.6 | 13 / 8.8 | 34 / 29 | 0 / 9.1 |
| `what-cleft` | | 0.6 / 0.2 | 0.7 / 0.7 | 5.7 / 7.7 | 10 / 8.0 | 0 / 0 |
| `verdict-opener` | | 3.4 / 11 | 0.4 / 0.5 | 6.2 / 4.9 | 13 / 8.4 | 0 / 9.1 |
| two of the first four | | 0.4 / 0.8 | 0.5 / 0.7 | 9.6 / 14 | 44 / 41 | 0 / 18 |

The limits are per 1,000 prose words: the lowest that at most 4% of the praised and of the human development documents exceed.

Readers quote 27.5% of the sentences with a verdict opener (n=69) and 24.4% of those with a what-cleft (n=41), against 11%. For `unmet-noun` it is 13.0 against 11.2% (n=1,389), for `trailing-so` 13.9 against 11.4% (n=252), for `acting-thing` 13.1 against 11.4% (n=640). `absent-subject` and `needless-own` make no difference.

Editors changed little: `acting-thing` fell from 0.60 to 0.50 per 1,000 words, `unmet-noun` rose from 6.6 to 7.1. The other rules have fewer than ten hits there.

### Verbs of `acting-thing`

Uses in the singular per 100,000 words, 5.5 million human words and 1.5 million by Opus 5.

| Verb | Human | Opus 5 |
|---|---|---|
| says | 1.4 | 22 |
| keeps | 1.4 | 20 |
| stays | 0.4 | 19 |
| carries | 0.3 | 18 |
| holds | 2.1 | 17 |
| answers | 0.5 | 11 |
| refuses | 0.1 | 7.8 |
| lands | 0.1 | 6.7 |

"tells", "knows", "wants", "sees" and "dies" are common in the praised books and are left out. So are verbs that look like a plural noun: "names", "counts", "reads", "hands".

### What it misses without a parser

The same verbs in spaCy's parses of up to 45 sentences per document ([script](scripts/gap.py)). The first columns count uses per 1,000 words, the last three the share of documents with two uses or more.

| Subject and verb | Human | Opus 5 | Human documents | Opus 5 documents | Pairs human / Opus |
|---|---|---|---|---|---|
| singular, present, with a determiner | 0.06 | 2.12 | 0.5% | 34% | 2.5 / 12% |
| singular, present | 0.08 | 2.61 | 0.7% | 42% | 2.5 / 12% |
| plural, present | 0.02 | 0.89 | 0.2% | 13% | 0 / 0 |
| past | 0.01 | 0.29 | 0 | 1.6% | 0 / 0 |
| all | 0.11 | 3.80 | 0.9% | 56% | 2.5 / 21% |

The rule reads plural subjects with the phrase `{det-plural} ... *s {act-plural}`, which raised its share from 50 to 52% of Opus 5's documents and left the human share at 1.1%. "own" and "live" are left out of `act-plural`, since "has its own" fits the pattern. There is no pattern for past tenses, which are only three times as frequent in Opus's documents as in human ones.

### In `slop`

`slop` reports a file whose wording scores above 40 and that holds enough marked passages. The wording alone separates the groups: it is above 40 in 97% of Opus 5's documents and in 1 of 3,528 human and praised ones. The second condition says whether the file needs editing, so a habit has to agree with readers to count there. Scripts: `comb.py`, `comblim.py`, `gread.py`, `gopen.py`, `gfinal.py`.

Share of pairs in which the text readers liked less has more of a passage (.5 means no link), and the rank correlation with the votes on 87 models. The first column is the open half of SlopBench, 83 pairs:

| Passage | Essays | Models |
|---|---|---|
| `acting-thing` | .69 | .20 |
| `trailing-so` | .74 | .19 |
| `absent-subject` | .63 | .43 |
| `unmet-noun` | .68 | .10 |
| `needless-own` | .54 | -.35 |
| `what-cleft` | .52 | -.05 |
| `verdict-opener` | .72 | -.32 |

The last three are left out, since the votes point the other way or show nothing. The limit is again what 95 of 100 human documents stay below.

| Marks counted | Limit | Human | Opus 4.x | Opus 5 | Essays, open half | Essays, reserved half | Preferred essays reported, open / reserved |
|---|---|---|---|---|---|---|---|
| the eight before | 10 | 0 | 53% | 53% | .96 | .92 | 73 / 73% |
| with three habits | 11 | 0 | 57% | 70% | .98 | .93 | 80 / 83% |
| with four habits | 12 | 0 | 57% | 73% | .98 | .90 | 94 / 89% |

Human, Opus 4.x and Opus 5 are the held-out repository documents (206, 182 and 274). In 140 documents by Opus 5 that neither trained the wording score nor took part in choosing rules, the three habits raise the share from 51 to 69%, and in 89 by Opus 4.x from 56 to 60%. No human or praised document of 3,528 is reported.

Four habits at 12 was the first choice, and the reserved half was opened with it. `unmet-noun` came out afterwards. The open half gives the same reason: 94% of the preferred essays would be reported, and 23% of human web pages would exceed the limit of marks, against 11% without it. The reserved half was therefore looked at twice, and had been used once before for the eight marks.

Without the wording score, two habits in one document are found in 41% of Opus 5's held-out documents and in 0.5 to 1.3% of the human ones.

### Speed

268 documents take 0.20 s without the module and about 1.0 s with it, so the module costs 3 ms per file. `std/clarity` costs 5.7 ms. The three habits make `slop` about 1 ms slower.
