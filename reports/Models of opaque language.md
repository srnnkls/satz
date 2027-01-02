# Train on readers' questions to find opaque phrases

The approach with the best support is a small model trained on places where readers asked what a phrase means. It ranks the phrases of one document against each other. In five comparisons on related tasks, trained models beat larger ones that only got a prompt. The search found neither a model nor a public set of labels for opaque phrases in technical prose, but comments on Stack Exchange contain an estimated 190,000 to 225,000 usable examples. Readers asked what is unclear rarely mark the same place. They agree far better on whether the text introduced a thing before using it. A model of 17 million parameters adds about 24 MB to a Rust program and should read a 2,000-word document in under half a second. With the accuracy published so far, and one opaque sentence in twenty, six of seven marks would be wrong, so a person has to check them.

Numbers without a mark were read in the paper or on the page of the dataset. [S] means that only an extract in a search result was read, and [own] marks our measurements. F1 combines the share of marks that are right (precision) with the share of true places found (recall), and 1 is perfect. κ and α give the agreement between people, from 0 for chance to 1 for full agreement.

## A phrase is opaque when its reader cannot say what it refers to

A writer who says "the gate" treats the gate as known, so the reader looks for the one thing meant ([Clark 1975](https://aclanthology.org/T75-2034.pdf)). A first mention with "the" works if earlier text lets the reader infer the thing, if general knowledge supplies it, or if the phrase itself describes it. In newspaper text about half of all phrases with "the" are first mentions ([Poesio & Vieira 1998](https://aclanthology.org/J98-2001.pdf)). A rule that reports every unintroduced "the X" would therefore mark about half of them, mostly in error. Our rule `unmet-noun` is a stricter form of that test, and it missed the places where reviewers got stuck [own].

Reading time is an unsafe measure. Readers needed about 1.02 seconds for "The beer was warm" after a sentence on picnic supplies and 0.84 after one that mentions beer [S] ([slides on Haviland & Clark 1974](https://studylib.net/doc/5276818/part-2)). But they read ambiguous pronouns as fast as clear ones when the questions afterwards were shallow [S] ([Stewart et al. 2007](https://pure.mpg.de/pubman/item/item_541556_7/component/file_2397820/Stewart_Holler_Kidd_2007.pdf)). People also misread without noticing. In requirements documents 46% of 737 pronouns were ambiguous, and in about 87% of those the two annotators chose different referents without voicing a doubt ([TAPHSIR 2022](https://arxiv.org/pdf/2206.10227)). Technical writers who predicted where readers of a brochure would have trouble named a small part of the real problems [S] ([De Jong & Lentz 1996](https://research.utwente.nl/en/publications/expert-judgements-versus-reader-feedback-a-comparison-of-text-eva/)).

The safest definition is a test with readers. A phrase is opaque if several of them, asked what it refers to, give different answers or none. Requirements engineers measure harmful ambiguity this way ([Yang et al. 2010](https://aclanthology.org/C10-1137.pdf)). The result depends on who is asked: eleven computer scientists were unanimous on only 19% of 956 terms from other fields ([Guo et al. 2024](https://arxiv.org/pdf/2311.09481)). A term coined inside a project should be unknown to every outsider. That may make it the easier case, which is untested.

Each of the four kinds of opaque phrase has been studied only in some neighbouring task:

| Kind | Nearest task | Best result found |
|---|---|---|
| A thing never introduced, "the gate" | Missing references to objects or events in generated story summaries | F1 0.21 for the model, 0.22 for a person. For characters never introduced 0.80 and 0.79 ([SNaC](https://arxiv.org/pdf/2205.09641)) |
| A coined term, "design contract" | Terminology errors planted in Chinese national standards | 12 to 26% found by 14 large models with one prompt ([GB/T-Bench](https://arxiv.org/pdf/2608.06312)) |
| An ordinary word with an open meaning, "pool" | Vague words in privacy policies | F1 0.60 with the sentence as context, 0.20 without ([Lebanoff & Liu 2018](https://arxiv.org/pdf/1808.06219)) |
| An abstraction in place of the thing, "provisioning maturity" | Finding what an abstract noun stands for | 44% right among 600 news cases, 38% for a trivial method ([Marasović et al. 2017](https://aclanthology.org/D17-1021.pdf)) |

About four in ten of the phrases that our reviewers named are ordinary words with an open meaning. One in six is an abbreviation or a product, and the rest are terms of the project [own]. Published results conflict on the largest group. A model learned vague words in privacy policies. In wikiHow instructions the best system recognised unclear pronouns in 93% of the cases and missing modifiers ("the price" for "this unit price") in 54%, where 50% is chance ([UnImplicit 2021](https://aclanthology.org/2021.unimplicit-1.4.pdf)). Privacy policies repeat the same vague words, which may explain the difference.

## Readers agree on what was introduced and disagree on what is unclear

| Question | Agreement | Source |
|---|---|---|
| Is this character new and never introduced? | α 0.91 for experts, 0.69 for paid online workers | [SNaC](https://arxiv.org/pdf/2205.09641) |
| Is a reference to an object or event missing? | α 0.25 and 0.10. If overlapping marks count as equal, 0.39 and 0.22 | [SNaC](https://arxiv.org/pdf/2205.09641) |
| Which words made you ask a question? | F1 0.25 between two readers | [INQUISITIVE](https://arxiv.org/pdf/2010.01657) |
| Was this Wikipedia edit a clarification? | α 0.17 | [Asthana et al. 2021](https://arxiv.org/pdf/2108.02252) |
| Which words of this medical sentence are hard? | κ 0.63 for trained readers | [MedReadMe](https://arxiv.org/pdf/2405.02144) |
| Is this unit of information in the query? | κ 0.87 | [VagueBench](https://arxiv.org/pdf/2611.01878) |

The score of a second person is the most that a detector can be expected to reach. In INQUISITIVE one reader's marks matched another's on 26.5% of the words, random marks on 11.8% and those of a trained model on 30.9%. A test against one reader can't show that the model is better than a person.

Agreement rises when people judge a mark they are shown. Readers of book summaries accepted 80% of each other's marks and 78% of GPT-4's ([BooookScore](https://arxiv.org/pdf/2310.00785)). Against the marks of a single reader of the same summaries, the sentences GPT-4 marked were right 25 to 35% of the time [own]. The 80% is likely too high, because the same four people did both jobs and no random phrases were mixed in.

Labels from one reader are therefore usable if silence is not read as clarity. Sources differ on places that only one person marked. The authors of SNaC found them to be real errors for the most part and kept them. Lebanoff & Liu dropped words that only one of five had marked. SNaC is the better guide here, since readers differ in what they know.

How often a second person would find the places in our review comments is unknown, and the notes estimate it differently. In the earlier test a large model picked the three least clear sentences of a document, with chance at 18%. One note, going by INQUISITIVE, expects about 40% from a second person and 60% from four together. Another, going by BooookScore, expects a model to hit 1.2 to 1.8 times as often as matched places that nobody marked. Two to five people marking 100 to 150 of our documents would replace both guesses.

That test also shows less than its write-up says. The model hit 32% of the unclear sentences and 33% of the comparison sentences, and we wrote that a difference below 17 points would stay hidden. With 60 documents per group, a test that finds a real difference four times in five needs about 25 points. All 595 cases against 1,785 comparisons would show 6.

## Trained models beat prompted ones in the domain they know

| Task | Trained on people's labels | Larger model with a prompt |
|---|---|---|
| Finding Wikipedia sentences tagged "clarification needed" ([WikiSQE](https://arxiv.org/pdf/2305.05928)) | DeBERTa 74% | GPT-4 66% |
| How much a reader's question needs an answer, rank correlation with people ([QSalience](https://aclanthology.org/2024.emnlp-main.1114.pdf)) | Mistral-7B 0.62, Flan-T5-base 0.54 | GPT-4 0.42 |
| Terms that one researcher doesn't know, F1 ([study](https://arxiv.org/pdf/2505.16227)) | Llama 8B 0.78 | GPT-4 0.64 |
| Passages that editors marked in LLM text, precision and recall ([Shaib et al.](https://arxiv.org/pdf/2509.19163)) | Qwen-7B 0.32 and 0.30 | GPT-5 0.14 and 0.11 |
| The better of two texts ([Chakrabarty et al. 2025](https://arxiv.org/pdf/2504.07532)) | ModernBERT-large 74% | o3 64% |

In WikiSQE, GPT-4 had the easier task of choosing between two sentences. People who did the same were right in 61% of the cases, on only ten pairs. Shaib et al. give other values for GPT-5 in their running text (0.08 and 0.12). Our notes differ on how well the annotators of that study agreed about whole documents. The paper reports κ from -0.12 to 0.11, and the 0.07 to 0.21 in one note belong to another measure, AC1.

Large models with a prompt mostly mark too much. GPT-4 picked jargon for two journalists with a precision of 0.33 ([study](https://arxiv.org/pdf/2410.12069)). Narrow questions help: when the review of the Chinese standards was split into separate checks, GPT-5.5 found 73% of all errors instead of 51%. Prompting can also win. On metaphorical verbs GPT-4o, given dictionary senses and the hints of a small model trained on another corpus, reached F1 0.92 against 0.78 for the small model alone ([Lin et al. 2024](https://arxiv.org/pdf/2412.17332)).

Trained models lose much of their accuracy outside their domain. A tagger trained on 2,587 medical sentences finds hard medical words with F1 0.87. Trained on news and Wikipedia, it reaches 0.46 on the same test ([MedReadMe](https://arxiv.org/pdf/2405.02144)). In UnImplicit the best system fell from 69% on wikiHow to 59% on board-game manuals, below plain word counts at 61%, though on 44 sentences only. Variety in the training text helps. An 8-billion-parameter model trained on many subjects found technical terms in seven unseen domains with a mean F1 of 0.52, against 0.25 for a tagger trained on the other human-labelled domains ([Senger et al. 2025](https://arxiv.org/pdf/2510.06838)).

Most of these tests contain equal numbers of good and bad cases, which real text does not. In a set of debate claims where 18% needed clarification, the best model found them with F1 0.15, below the random baseline of 0.21 ([Skitalinskaya & Wachsmuth 2023](https://arxiv.org/pdf/2305.16799)). A detector with precision and recall of 0.75 on a balanced set is right in 14% of its marks when one sentence in twenty is opaque. The number to report is the precision of the first few marks per document. In peer reviews, a model that ranked the paragraphs of a paper had about half of those the reviewers referred to among its first three, with a precision of about 21% ([NLPEER](https://arxiv.org/pdf/2211.06651)).

## Rarity, word lists and surprisal measure something else

Lebanoff & Liu also tried a word list, in effect, by giving each word the same label wherever it occurs. That found 78% of the vague words with a precision of 11%, so most places where a listed word occurs are fine. Rarity finds hard medical words with F1 0.57 [own]. In a shared task on difficult scientific terms it reached 0.04 ([CLEF 2024](https://ceur-ws.org/Vol-3740/paper-306.pdf)). In our review comments, 30 properties such as new, rare and compound together ranked the phrase the reviewer named above another one of the same line 56% of the time, where chance is 50% [own].

Surprisal is how improbable a word is for a language model after the words before it. It tracks reading speed better than readability formulas do ([Gruteke Klein et al.](https://arxiv.org/pdf/2502.11150)). In a study of medical summaries, the average surprisal of a text did not predict how well people answered questions about it. A measure that checks whether questions can be answered from the text did, with a small effect ([Guo et al. 2025](https://arxiv.org/pdf/2505.10409)). In source code, surprisal correlates at 0.47 with a brain response of programmers to confusing snippets ([Abdelsalam et al. 2025](https://arxiv.org/pdf/2508.18547)). "The gate" is easy to predict as a phrase, while the thing it stands for is missing.

Two public measures of how specific a sentence is hardly agree on GitHub's documentation, with a rank correlation of 0.07 ([D'Antonio et al.](https://arxiv.org/pdf/2610.01046)). Metaphor detectors reach F1 0.72 to 0.74 ([Choi et al. 2021](https://arxiv.org/pdf/2104.13615)), but by their definition "branch" and "stack" count as metaphors too. LLMs use nouns made from verbs at 1.5 to 2 times the human rate ([Reinhart et al.](https://arxiv.org/pdf/2410.16107)). Studies disagree on whether such nouns hurt understanding [S] ([Balling](https://research-api.cbs.dk/ws/files/57294517/laura_winther_balling_no_effect_acceptedmanuscript.pdf)), so they say more about the author than about the reader.

The notes contradict each other on asking a large model several times and comparing its answers. One calls differing answers the best supported sign of an opaque phrase. Another cites a benchmark where they told ambiguous questions from clear ones no better than chance, because the models settle on one reading ([AUB-Wiki](https://arxiv.org/pdf/2612.24203)). Comparing possible interpretations does better. In most tests it ranks an ambiguous case above a clear one 58 to 73% of the time ([example](https://arxiv.org/pdf/2609.04543)), and up to 90% in that benchmark. Neither has been compared with the places where readers got stuck.

## Stack Exchange comments supply the missing labels

[One public copy](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md) of Stack Exchange keeps 125.7 million comments under the exact post they belong to, from 179 sites. In samples from eleven sites, about 20 of every 10,000 comments on most sites quote a phrase from the post and ask what it means [own]. That makes roughly 240,000 to 290,000 pairs of a post and a phrase. Of 45 read by hand, about 35 really asked for the meaning. In 73% of the cases the phrase has at most four words.

These labels have weaknesses. The other phrases of a post were never declared clear. Posts are mostly written by people with a problem, and some quoted phrases come from bug reports ("did not work"). Comments on answers, 47% of the total, are closer to documentation and deserve preference. The text is under a share-alike licence, and whether that reaches a model trained on it was not researched.

| Other source | Size | Use |
|---|---|---|
| [Code review comments](https://huggingface.co/datasets/Zenodo-ML/AgenticReviewers-Agentic-Code-Review-Interactions-Wild-23774223) on documentation files | About 440 that ask for a meaning, 1,900 with a wider pattern (estimate) | Closest to the target text. Second round of training or a second test. CC BY 4.0 |
| Wikipedia's `{{clarify}}` tags, in [finewiki](https://huggingface.co/datasets/HuggingFaceFW/finewiki) | 45,000 to 50,000 (estimate) | The tag shows where the unclear words end and seldom where they start. CC BY-SA |
| [INQUISITIVE](https://github.com/wjko2/INQUISITIVE) | 19,816 questions with marked words, about 500 to 600 on meaning | News text, no licence stated |
| [UnImplicit](https://github.com/unimplicit/unimplicit.github.io) | 45,908 sentences | wikiHow text, non-commercial licence. For comparison only |

For Wikipedia, the category page shows about 6,000 articles and the page of the template 45,000. A sample of 6,000 articles supports the larger number [own].

## A 17-million-parameter encoder fits the linter

An encoder is a language model that reads a passage and returns a vector for every word in its context. The notes recommend two sizes. One asks for ModernBERT-large, with 395 million parameters. The other asks for [Ettin-17M](https://huggingface.co/jhu-clsp/ettin-encoder-17m), which has an MIT licence and takes 17 MB with each weight stored in one byte. An offline command-line tool needs the small one, since even ModernBERT-base takes 151 MB in that form. On a related task, marking unsupported claims, Ettin-17M reaches F1 0.69, ModernBERT-base 0.76 and ModernBERT-large 0.79 ([model card](https://huggingface.co/KRLabsOrg/tinylettuce-ettin-17m-en)). The trained models in the table above are all larger than 17 million parameters, so ModernBERT should be trained once on the same data to show what the small model loses.

The runtime can be [RTen](https://crates.io/crates/rten), which is written in Rust alone and ran the published one-byte file unchanged. Program, weights and vocabulary come to about 24 MB. A window of 256 tokens, which are words or pieces of words, took 19 to 26 milliseconds on one thread of a busy server, so 2,000 words should take 0.2 to 0.3 seconds [own]. That processor has instructions for one-byte arithmetic that many laptops lack, and no laptop was timed.

The model scores every run of one to four words, by the average over its words, so no parser is needed. It reads the sentence and its neighbours, up to 256 tokens. The rest of the document enters as facts that Rust computes: whether the noun was used before, whether the phrase is a link, code or a heading, and whether some sentence says what it is. A missing definition is weak evidence, because a detector found only 47% of the definitions in complete papers ([Kang et al. 2020](https://arxiv.org/pdf/2010.05129)).

Training teaches the model to rank the quoted phrase above other phrases of the same post, which makes no claim that the others are clear. The others must match it in length and position. When GPT-4's marks in BooookScore were compared with sentences matched that way, their lead over chance fell from 82% to 17% in one of two sets [own]. Support for a ranking objective is thin. In a test of telling two versions of a sentence apart, it gained 7 points over classification on wikiHow and lost 2 on Wikipedia ([Bhat et al. 2020](https://aclanthology.org/2020.emnlp-main.675.pdf)). Plain classification should run beside it, and so should a linear model on the computed facts, which shows what the encoder adds. One pass over 100,000 passages of 128 tokens takes an estimated 15 to 55 minutes on four processor cores.

The notes also disagree on the role of a large model. One proposes that it mark tens of thousands of README passages for the small model to copy. Another calls this a poor bet, because on our review comments its picks hit unclear sentences no more often than others. The second view is better supported. In the study of technical terms by Senger et al., the trained model ended up as good as its teacher, 0.515 against 0.517. A copy would probably miss what its teacher misses too.

A large model can instead sort the mined comments, where the question is easy. In code review it picked out comments that led to a fix with precision 0.89, and training on those, less than half of the data, beat training on all ([Desiview](https://arxiv.org/pdf/2412.20340)). It can also make extra cases by deleting the sentence that introduces a term. Such cases belong in training only, since scores on planted gaps are likely to overstate what a model does on real text.

For the test, whole sites are held back and no phrase occurs in both training and test, or the model could pass by memorising words. The 595 review comments are used once, at the end. Then people judge the model's first marks mixed with random phrases of the same length, without knowing which is which.

The linter shows the few highest phrases of a document, each as a question, such as "What is 'provisioning maturity'?" D'Antonio et al. trust their specificity scores only within one family of documents, which speaks against one fixed threshold here. A project should be able to pass in the terms its readers know. In the jargon study, labels from the reader in question raised F1 from 0.65 to 0.78.

## What stays open

The largest risk is the step from question posts to documentation. If the model ranks well on held-out sites and at chance on the 595 comments, the kind of text is the likely cause, and the code review comments are the next data to add. If it fails on held-out sites too, the labels or the size are at fault, and ModernBERT on the same data tells which.

Terms coined by LLMs need their own test. Stack Exchange posts were mostly written by people, so phrases such as "endpoint surface" will be scarce in training. Whether marks of this kind make authors write more clearly has not been studied either. The blind check above could test it, by asking the same readers about the revised phrase.
