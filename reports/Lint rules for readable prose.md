# Current AI documents overload their sentences

Readers understand expository prose better when clauses are not set inside other clauses and when words are familiar. One experiment on software requirements adds that a pronoun needs a single possible referent. Current AI documents have a fault related to the first point, and a linter can see it. In 46% of the repository documents credited to Claude Opus 5, Fable 5 or later models, semicolons, colons, dashes and brackets hold at least one sentence together. In documents from 2022 or earlier the share is 5% ([measurements](../research_notes/Lint%20rules%20for%20readable%20prose/measurements.md) [own]). Annotators use the word slop mostly for other faults: text that is beside the point, padded or vague. A linter reaches those only in part.

The rules of `std/clarity` name passages to look at. The rule `slop` combines eight of their patterns with the `ai-wording` score to choose the files to edit first. It reports 51% of 457 documents credited to these models and none of 317 older human ones.

**Corrected on 31 December 2026.** The first version of this report measured `slop` by other marks and advised revising a whole document before linting it. That advice came from a test with language models as readers. Human readers in [SlopBench](https://arxiv.org/abs/2612.40127) prefer a draft to its rewrite by the same model, and model judges prefer the rewrite, so the test cannot support it. The sections on `slop` and on revision now follow the human data ([new report](Explainable%20slop%20score%20and%20hints.md)).

[S] marks a source read only as an abstract or a search snippet, so its figures are second-hand. [own] marks our unpublished measurements. The other sources were read directly, in full or in the relevant parts.

## Embedding and ambiguity cost readers more than length does

The strongest evidence concerns clauses set inside other clauses. People recalled and understood contract language less well than plain versions with the same meaning, and embedded clauses lowered recall more than rare words or the passive did ([Martínez et al. 2022](https://www.sciencedirect.com/science/article/pii/S0010027722000580) [S]). Lawyers showed the same loss ([Martínez et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10266064) [S]).

The clearest experiment on software text is about pronouns. Twenty-five people built models from requirements. An "it" with several possible referents led to more wrong associations in 44.6% of simulated cases and to fewer in 5.2%. For the passive the two shares were 11.5% and 10.5%, which amounts to no effect ([Frattini et al. 2025](https://arxiv.org/abs/2401.01154)).

Among 638 adults, word length, word frequency and surprisal predicted reading ease at least as well as the best readability formulas in most tests ([Gruteke Klein et al. 2026](https://arxiv.org/abs/2502.11150)). Connectives help when they mark cause or contrast. Additive ones lowered comprehension among 794 Dutch adolescents ([Kleijn et al. 2019](https://research-portal.uu.nl/en/publications/comprehension-effects-of-connectives-across-texts-readers-and-coh/) [S]).

Lists help the listed items at the expense of the text around them. Bullets improved recall of the items in three of five studies and lowered recall of the surrounding text in two ([Jansen 2014](https://benjamins.com/catalog/idj.21.2.06jan) [S]). That speaks for lists of short, similar items and for keeping an argument in paragraphs.

Three common targets have little support. Five experiments with 1,169 Navy recruits found almost no gain in comprehension from revising to familiar words and short sentences ([Duffy & Kabance 1982](https://apps.dtic.mil/sti/pdfs/ADA114935.pdf) [S]). The same report rejects readability formulas as a criterion for writers. A general ban on the passive fails in the requirements experiment above, and in reading experiments passives were read faster than actives ([Paolazzi et al. 2019](https://eprints.whiterose.ac.uk/id/eprint/145484/) [S]). We found no controlled study on paragraph length. In our own data, of two Stack Exchange answers of similar length, the one without a paragraph over 150 words gets more votes in 62% of the pairs ([measurements](../research_notes/Lint%20rules%20for%20readable%20prose/measurements.md) [own]).

The gains to expect from wording are modest. A checked rewrite in simpler language raised correct answers by 3.9 percentage points among 4,563 readers, and by 3.8 on aerospace and computer science texts ([Guidroz et al. 2025](https://arxiv.org/abs/2505.01980)). In a survey of 323 IBM developers, the most severe problems of API documentation concerned content: ambiguity, incompleteness and incorrectness ([Uddin & Robillard 2015](https://www.cs.mcgill.ca/~martin/papers/ieeesw2015.pdf) [S]).

## Annotators mark irrelevance and padding, and disagree on the verdict

Three copy editors marked faults in 150 news articles and 100 answers to questions. Relevance, density and tone predicted best whether they called a text slop, each with a small coefficient. The number of marked passages predicted it better (ρ 0.63). The editors largely marked the same words, with an overlap of 0.64 to 0.80. On whether a whole text is slop their agreement was close to chance, with κ between −0.12 and 0.11 ([Shaib et al.](https://arxiv.org/abs/2509.19163)). That is a reason to report passages and to leave the verdict on a file to the reader.

What editors do to AI drafts shows which faults they consider worth fixing. We analyzed the [released edits](https://github.com/salesforce/creativity_eval) of 1,282 paragraphs, mostly fiction [own]:

| Fault | Words in the marked passage after editing | Link to the gain in the editor's own rating (ρ) |
|---|---|---|
| Unnecessary exposition | −89% | 0.12 |
| Cliché | −25% | 0.27 |
| Lack of specifics | +84% | 0.23 |
| Awkward wording | −14% | −0.09 |

Net shortening alone hardly went with better ratings (0.08). The editors rated their own work, so these are associations.

Maintainers complain about padding too. In 52 project policies on AI contributions, verbosity is the only complaint about prose that recurs, with about six independent origins. None of the 52 names a style marker such as the em dash ([notes](../research_notes/Lint%20rules%20for%20readable%20prose/slop_perception_and_repair.md) [own]).

Contrast formulas have a study of their own. Two reviewers judged 1,000 uses of "rather than" in research papers without knowing the source. They disliked 11.5% and 8.3% of the uses from 2026, against 1.6% and 0% from 2019. The disliked uses more often reject an option that no one had proposed. The two seldom disliked the same ones (κ 0.18), and both are authors of the paper ([Zamaraeva et al.](https://arxiv.org/abs/2610.10092)).

Recognizing AI text is a separate task. A detector that told human from AI text in every pair fell to 47–57% when both texts had the same origin, where 50% is chance ([Chakrabarty et al. 2025](https://arxiv.org/abs/2504.07532)). Our data agree: within each group of documents, the `ai-wording` score and the number of clarity marks correlate between −0.18 and 0.17 [own].

## Opus 5 packs sentences, and people write "in order to"

The two editor studies used models such as GPT-4o and Claude 3.5 Sonnet and no documentation. Our counts show what differs in documents by Opus 5, as medians per 1,000 words ([measurements](../research_notes/Lint%20rules%20for%20readable%20prose/measurements.md) [own]):

| | Human documents | Opus 5 documents |
|---|---|---|
| Semicolons | 0 | 7.2 |
| Brackets | 6 | 16.5 |
| Colons | 3 to 5 | 13.5 |
| Negations | 7 to 12 | 20 |
| "This" with a noun | 8 to 13 | 3.5 |

Older tells have faded. In web articles the em dash fell from 2.93 per 1,000 words in Opus 5 to 0.015 in Opus 5.5 ([Graphite](https://graphite.io/research/ai-tells-opus-5-5-update)). Phrases from plain-language lists, such as "in order to", now point to people: they occur in 34% of human documents and 1.8% of current Claude ones. A linter built from the word lists of style guides would pass most current AI text.

## Four of the first 16 rules single out current AI documents

The table gives the share of documents with at least one finding [own]. "Manuals" are 350 design documents and manuals from before 2022, "Human" 214 other repository documents from 2022 or earlier, "Claude" 274 documents credited to Opus 5, Fable 5 or later. "Votes" is the share of Stack Exchange pairs won by the answer without the finding, where .50 means no link. The credits come from commits and name the tool, so a person may have written part of a document.

| Rule | Reports | Support beyond style guides | Manuals | Human | Claude |
|---|---|---|---|---|---|
| `packed-sentence` | four semicolons, colons, dashes or brackets, or two semicolons | revision test; votes .53, not reliable | 12.9% | 5.1% | 46.4% |
| `interrupted-sentence` | 80 characters or more inserted between dashes or in brackets | experiments on embedded clauses [S]; votes .50 | 8.3% | 3.3% | 21.9% |
| `packed-item` | more than 80 words in a list item | revision test, mixed; no link to votes | 9.4% | 5.1% | 13.1% |
| `packed-cell` | more than 40 words in a table cell | revision test, mixed | 0.3% | 0.5% | 10.6% |
| `long-sentence` | more than 50 words | votes .54 | 32.3% | 15.0% | 27.7% |
| `long-paragraph` | more than 150 words | votes .62; coherence ratings of AI answers .89 | 10.9% | 3.3% | 6.6% |
| `comma-tail` | ", a testament to" at the end | expert edits: share of fiction drafts falls from 10.1% to 5.1% | 2.0% | 1.4% | 0 |
| `additive-opener` | "Additionally," | experiment on connectives [S]; votes .50 | 23.7% | 6.1% | 0 |
| `bare-comparison` | "significantly faster" without a figure | none; votes .48 | 8.0% | 1.4% | 1.5% |
| `unnamed-source` | "studies show" | none | 0 | 0 | 0 |
| `stacked-hedge` | "may possibly" | none; votes .48 | 6.0% | 1.9% | 0 |
| `wordy-phrase` | "in order to" | none; votes .50 | 54.0% | 34.1% | 1.8% |
| `ease-word` | "you can simply" | none; votes .49 | 3.7% | 6.5% | 0 |
| `praise-word` | "robust", "seamless" | votes .55 | 15.7% | 11.2% | 1.5% |
| `link-text` | "here" as link text | none | 2.0% | 9.8% | 0 |
| `chat-residue` | "Here's the updated README" | none | 0 | 0 | 0 |

Each of the first four rules reports at least 2.6 times as many Claude documents as other human repository documents. Seven rules found nothing in the 274 Claude documents and serve human prose or older models. Only `long-paragraph`, `praise-word` and `long-sentence` have a reliable link to votes. Answers on Stack Exchange seldom pack sentences the way Opus documents do, so the votes say little about `packed-sentence`.

These shares are not a clean test. After the first figures from the same documents were known, four rules were dropped, two were narrowed and two limits were raised. The vote figures come from about forty intervals without a correction for multiple tests, on observational data.

### What was tried and dropped

Guides, linters or the experiments suggested most of these candidates. Reading their hits, the votes or the revision test spoke against them ([measurements](../research_notes/Lint%20rules%20for%20readable%20prose/measurements.md) [own]).

| Candidate | Why it was dropped |
|---|---|
| Three negations close together | 0 of 7 findings were right. Plain "no X, no Y, no Z" lists read well |
| "Note that" and similar openers | Votes lean the other way (.45), and current models do not write them |
| "This guide explains" | Too few cases to test. Both blind readers praised an opening that states the purpose |
| "It is easy to" | Another sense in 4 of 10 hits. "You can simply" stayed |
| Fragments without a verb | Half of the hits had a verb the pattern did not know, and the rest read well |
| Density of "X, not Y" | Names no place to fix, and a reviser evaded it with a synonym |
| Sections without an example | Records and plans need none |
| Question headings, hidden verbs, absolutes, intensifiers | The hits read well |

### What stays out of reach

Embedded clauses and ambiguous pronouns have direct experimental support, and finding them in general takes a parser. `interrupted-sentence` sees insertions between dashes or in brackets and misses clauses embedded with commas. Ambiguous pronouns have no rule: a word-based check in requirements was right only once in three to four findings ([Femmer et al.](https://arxiv.org/abs/1611.08847)).

Relevance, padding and missing facts depend on the task. Language models have not filled that gap. GPT-5 and two other models called 3–8% of texts slop where the copy editors said 34%, and agreed with them no better than chance ([Shaib et al.](https://arxiv.org/abs/2509.19163)). Newer models have not been tested on this in the sources we read.

## `slop` uses the score to pick files and the marks to pick passages

`ai-wording` tells whether a file reads like AI text. At its default limit of 40 it reports 69 of 81,369 human texts from before ChatGPT, or 1 in 1,200 ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/strict_limit.md) [own]). The limit was raised from 30 after these texts had been scored, so the figure is slightly flattering.

`slop` asks for a score above the same limit and for at least ten marks per 1,000 prose words. The marks are eight patterns with a rule each: joined colons, joined dashes, stacked negations, denied alternatives, announced claims, insertions, sentences over 40 words and paragraphs over 150. The first version counted nine other patterns and sided with human readers in 54% of 107 held-back essay pairs. On these pairs the eight marks agree with the readers in 92% ([measurements](../research_notes/Explainable%20slop%20score%20and%20hints/measurements.md) [own]). On documents from repositories that never trained the score [own]:

| Documents | Files | `ai-wording` | `slop` |
|---|---|---|---|
| Opus 5, Fable 5 and later | 457 | 97.4% | 51.0% |
| Opus 4.5 to 4.8 | 225 | 93.3% | 56.4% |
| Human, 2022 or earlier | 317 | 0 | 0 |

Zero of 317 still allows a true rate of up to about 1% (95% confidence), and human documents written after 2022 were not part of the test. Unclear human prose usually scores low, so run `std/clarity` on it whatever the score says.

The score is a poor target for a revision. In the revision test below it stayed between 103 and 105 on average, whatever the revisers changed. When models edited human texts for clarity, an earlier version of the score rose in 94% of 153 cases ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/doc_pairs.md) [own]). Published attempts to push such scores down cost quality:

- Told to avoid the tells of AI prose, Opus 5 fell from 0.871 to 0.820 in mean task quality, and a detector's score did not fall ([HALO](https://arxiv.org/abs/2609.31876)).
- Paraphrases trained against detectors were rated 2.51 of 5 by a language model, against 3.78 for plain paraphrases ([StealthRL](https://arxiv.org/abs/2602.08934)).

## The revision test used the wrong readers

Language models revised ten documents credited to Opus 5 in four ways, all with the goal that the reader finds and understands what they need fastest. Two readers, also language models, ranked the versions without knowing their origin ([measurements](../research_notes/Lint%20rules%20for%20readable%20prose/measurements.md) [own]).

| Comparison | Reader 1 | Reader 2 |
|---|---|---|
| Lint findings only, against the original | 10 : 0 | 10 : 0 |
| Full revision without linter, against lint findings only | 10 : 0 | 10 : 0 |
| Second pass with or without linter, against one full revision | 6 : 0, 4 identical | 6 : 0, 4 identical |
| Second pass with linter, against second pass without | 6 : 3, 1 identical | 5 : 4, 1 identical |

A reviser who works through findings mends the passages it is shown and little else. After a full revision the two kinds of second pass fix different things. The linter pass won where sentences were overloaded, the plain pass where text stood in the wrong place.

The revisers judged all 28 findings on sentences worth acting on. Findings on list items and table cells were right in 9 of 10 cases on the originals and in 4 of 9 after a full revision. That is why their limits rose from 60 and 25 words to 80 and 40, after the test.

The readers of this test share the taste of the revisers. In SlopBench, people chose a rewrite over the draft in 27% of the readings, and model judges chose it in 94 to 100%. After sixteen local edits, people chose the edited essay in 46%, the draft in 16%, and called the rest a tie. The preference for a full revision in the table is therefore what model judges do anyway, and it shows nothing about people. A script confirmed that no number, link or code span was lost.

Until people have compared such versions of documentation, edit the reported passages and leave the rest alone. Then compare numbers, names and conditions with the old version. `bare-comparison`, `unnamed-source` and `praise-word` ask for a fact, so leave the finding open when the fact is unknown. Models asked to add specifics tend to add ornament ([Chakrabarty et al. 2024](https://arxiv.org/abs/2409.14509)).

## Padding is the largest gap

Verbosity is the complaint that annotators and maintainers share, and no clarity rule measures it. The revisions did not cut either: all four versions were 3 to 6% longer than the originals [own]. Human experts shortened answers of older open models by 15% on average ([Beemo](https://arxiv.org/abs/2411.04032)). The next candidate is therefore a check for repeated content. In answers by language models, one whose closing paragraph nearly repeats an earlier one loses 61% of the pairs on helpfulness, with no clear effect on votes for human answers ([notes](../research_notes/Lint%20rules%20for%20readable%20prose/density_and_specificity_measures.md) [own]). Long documents may need such a recap, so the check has to be tested on them first.

The evidence also limits what two older modules can claim. Sentence overlap, which `std/cohesion` measures, did not predict how well 30 newspaper articles were judged to be written ([Pitler & Nenkova 2008](https://aclanthology.org/D08-1020.pdf)). `sentence-rhythm` has almost no link to votes on technical answers (.52) and a weak one to the helpfulness of AI answers (.58) [own]. Neither should tell a writer that the prose is bad.

The most useful experiment would give people a task to solve with the original, a plain revision and a revision that was also linted, and measure time and errors. A sample of human documents from 2026 is needed as well, because the human documents compared here all date from 2022 or earlier.
