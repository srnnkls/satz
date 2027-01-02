# Syntax trees for prose rules

Can prose be parsed like code, into word classes, phrases and sentence parts, and would rules on such a tree generalize better than rules on words? Sources were read on 2027-01-01, those marked [S] only as a search extract or abstract. The measurements are our own and unpublished. The [scripts](scripts/) run from the folder with the texts and read the checkout from `REPO`.

## What exists

| Level | What it gives | Tools | State |
|---|---|---|---|
| Word classes | noun, verb, article | any tagger | 95 to 98% of words right |
| Dependencies | subject, object, modifier: each word points to its head | spaCy, Stanza, UDPipe, [enSyntax](https://github.com/SergeyShk/enSyntax) in Rust | maintained, see [speed](#parsers-and-speed) |
| Phrases | nested noun and verb phrases | Berkeley parser | follows from dependencies for most rules |
| Full grammar | a typed derivation with meaning | [English Resource Grammar](https://zenodo.org/records/15482791) [S], [Grammatical Framework](https://aclanthology.org/W17-0414/) [S] | alive in research; the grammar was released again in 2025 |
| Meaning graphs | who does what to whom, without word order | AMR, [UMR](https://arxiv.org/abs/2512.07068) [S] | slow, research |
| Learned constructions | patterns whose slots are a word, a word class or a meaning cluster | [c2xg](https://github.com/jonathandunn/c2xg), described in [Dunn 2023](https://arxiv.org/abs/2301.12642) | Python, one author |

Grammatical Framework is the closest to a compiler: it separates the abstract from the concrete syntax. Its wide coverage of free text is not shown in what I read.

**Query languages** for such trees exist: [Semgrex](https://arxiv.org/abs/2404.16250) for dependencies and Tregex for phrases. Two prose linters use a parser, [writinglint](https://github.com/NikhilVerma/writinglint) and [proseclean](https://github.com/ayahohner/proseclean). Neither has a query language for its rules.

**Did the field move on to embeddings?** Mostly. Language models hold much of the syntax inside, and [probes](https://arxiv.org/abs/2508.03211) [S] can read it out, though [what a probe finds does not predict how the model behaves](https://arxiv.org/abs/2506.16678) [S]. Asked for a tree, open models do [poorly without training](https://arxiv.org/abs/2502.20866) [S]. Studies of style still use explicit grammar: [Reinhart et al.](https://arxiv.org/abs/2410.16107) find a noun-heavy style in tuned models, and [Zamaraeva et al.](https://arxiv.org/abs/2506.01407) compare news text through the full grammar. They found no difference in noun compounds that they could tell from genre.

## Made-up compounds without a noun list

This corrects [an earlier section](../Unexplained%20terms%20and%20focus%20leakage/measurements.md#on-documents). Pairs of nouns in none of 4.1 million Stack Exchange posts, both words common, per 1,000 words:

| | Human | Praised | Human proposals | Gemini | Claude 4.x | Claude 5 | Claude 5.5 | Codex |
|---|---|---|---|---|---|---|---|---|
| made-up pairs | 1.5 | 1.2 | 2.0 | 2.3 | 3.7 | 4.9 | 4.3 | 6.0 |
| share of all noun pairs | 15% | 13% | 24% | 23% | 38% | 45% | 40% | 57% |

The proposals are 1,463 design documents of Rust, Swift, Go, Kubernetes, Ember, TensorFlow, npm, Vue, React, TiKV and Flux, as of November 2022. The 34 nouns of `std/terms` cover 15% of Claude 5's surplus over them. About 80% of the made-up pairs occur once in their document.

## Does syntax carry over better than words?

Five descriptions of 2,717 documents, up to 45 sentences each. Trained on guides by people and documents by Claude 4.x and 5, tested on other projects, on proposals and on models not in training.

| Description | Other projects | Proposals against Claude 5.5 | against Codex | against Gemini |
|---|---|---|---|---|
| words and pairs of words | 0.998 | 0.997 | 1.000 | 0.993 |
| word classes | 0.994 | 0.996 | 1.000 | 0.991 |
| function words and classes | 0.998 | 0.997 | 1.000 | 0.990 |
| tree | 0.994 | 0.997 | 0.999 | 0.988 |
| tree and function words | 0.995 | 0.997 | 0.999 | 0.990 |

(AUC.) For telling texts apart a tree adds nothing. It does show what the difference is made of. Strongest for people: "of the", "to do", "that", "if you", "can", "will". Strongest for Claude: possessives, noun pairs, appositions, dashes and colons.

## Links without a word

That suggests one number: of the links between two content words, the share with no word that names them. "The timeout of the worker" names its link and "the worker timeout" does not. Neither does a clause without "that" or "if".

| | Human | Praised | Proposals | Gemini | Claude 4.x | Claude 5 | Claude 5.5 | Codex |
|---|---|---|---|---|---|---|---|---|
| unnamed links | 38% | 39% | 35% | 56% | 60% | 57% | 52% | 61% |
| AUC against proposals | 0.61 | 0.63 | | 0.96 | 0.98 | 0.97 | 0.91 | 0.98 |

It holds for plans and guides alike, on both halves, without appositions, and with a second parser (correlation 0.95 over documents). It needs no list.

### It does not hold from the same brief

The [pairs](../Prose%20tells%20of%20recent%20Opus%20models/doc_pairs.md) are human documents and documents that Opus 5.5 and 5.6 wrote from a brief of them. 21 of the 33 have no copied text.

| 21 pairs | Human | Opus | Opus higher in |
|---|---|---|---|
| unnamed links | 40% | 32% | 3 |
| made-up noun pairs per 1,000 words | 4.3 | 3.7 | 8 |

The sign is reversed for the links (p = 0.0003). The classifiers above, trained on wild documents, call 0 to 6% of these Opus texts model-written, though the word-based one still ranks Opus above the human in 30 of 33 pairs.

The shipped rules of `std/terms` find little there too: 3 findings of `padding-noun`, 1 of `coined-terms` and 1 of `unexplained-term` in the 33 Opus texts, and 1 of `unexplained-term` in the 40 human ones.

So models of the same generation leave out links in project repositories (52%) and not from a brief (32%). Possible reasons:

1. **The situation.** In a repository the model writes in the middle of long work, full of names and context that the reader lacks. From a brief it has nothing to carry over.
2. **The kind of text.** Notes and plans in private projects differ from proposals in ways the titles do not show.
3. **The brief.** It supplied headings and key terms, so there was less to name.

An experiment can separate them: the same model documents the same change once at the end of a long working session and once in a fresh session that gets only the facts. That was [done](../Documents%20after%20long%20work/results.md): both share the low number, so the long work is not the cause.

### What readers and editors say

| Sentences that readers quoted as bad (1,413 of 6,352) | Odds ratio | z |
|---|---|---|
| clause as object without "that" | 1.43 | 5.1 |
| relative clause without "that" or "which" | 1.39 | 4.0 |
| more than half of the links unnamed | 1.25 | 2.2 |
| noun pair | 0.90 | -1.5 |
| a prepositional phrase | 0.61 | -5.4 |

Same length of sentence. These are essays, not documentation. Readers react to clauses without their word, and not to noun pairs. Professional editors of AI drafts did not change the share in a consistent direction.

## Parsers and speed

One thread, 2.1 GHz Xeon. LAS is the share of words with the right head and relation.

| Parser | LAS on EWT / GUM | Time per word | Size | Licence of the model |
|---|---|---|---|---|
| writinglint's BERT-Mini, 8 bit | 88.1 / 86.7 on gold words [own] | 108 to 131 µs [own] | 15 MB | CC BY-SA 4.0 |
| enSyntax with its tagger | 84.4 / 85.9 from raw text, published | 33 µs, published | 3 MB and 6.7 MB | CC BY-SA 4.0 |
| spaCy `en_core_web_sm` | 76.1 / 80.2 from raw text, by enSyntax, a lower bound | 32 µs [own] | 12 MB | MIT |
| Stanza, accurate | 91.2 / 93.1 from raw text, by enSyntax | 7.8 ms, by enSyntax | large | not checked |
| own greedy perceptron, [earlier test](../Relational%20and%20grammatical%20lint%20rules/tagging_in_rust.md) | heads only: 83.4 / 82.6 | about 4 µs [own] | 1.8 MB | own |

Our documents have 1,782 words on average and 855 in the median. At 8 ms per file, a parser has about 4.5 µs per word. The published ones need seven times that or more.

Distillation is the known way down: a student with a fifth of the parameters lost [about one point and ran 2.3 times faster](https://arxiv.org/abs/2006.00844). A rule also needs only some links, and only in files where it is enabled. On text from other fields the scores drop by 7 to 13 points (GENTLE against EWT and GUM, by enSyntax), and no public gold set of Markdown documentation is known to me.

## Conclusions

- A tree is a sound base for rules, and satz's query language already matches trees. It would replace many patterns over words.
- It is not a shortcut to better rules. The best single number from it failed on the same brief, as the made-up noun pairs did.
- Two rules have support from readers: a clause as object without "that", and a relative clause without "that". Both need a parser.
- The experiment on working sessions comes before a parser. It decides whether the tree has to find a habit of style or a loss of context. Result: [neither showed up](../Documents%20after%20long%20work/results.md), and the parser is not built.
