# Opus prose tells change with every release

The prose tells of recent Opus models are measurable, and each belongs to a version and a genre. Opus 5.5 and 5.6 have dropped the em dash and the stock words that our rules look for. Web articles by Opus 5.5 show high vocabulary variety, "rather than" and phrases built on "matters". Pull request (PR) descriptions by Opus 5, 5.5 and 5.6 show short verbs with inanimate subjects ("the gate holds"), absolutes ("nothing", "every") and ", so the …" clauses. A score that sums the PR habits catches 65–73% of those descriptions at a 1% false-positive rate in our own unpublished measurement, while the sample essays by Opus 5 and 5.5 score below the limit that human design documents would set. No source found compares technical documentation by Opus 4.5 or later with human documentation, and that is the text the linter reads. From the literature, one of our 30 rules should be dropped, ten changed and one recalibrated, seven can stay and eleven have no evidence on these models. We then ran the rules on Opus text, which revises ten of those verdicts ([below](#what-our-own-rules-do-on-opus-text)).

Grades used below: [peer] peer-reviewed, [pre] preprint, [vendor] a model maker or detector company, [ind] industry report or counts published by an open-source project, [own] our own unpublished measurement. Rates are per 1,000 words unless a unit is given.

## Main conclusions and how solid they are

| Conclusion | How solid |
|---|---|
| Tells differ by version and genre, so "Opus 4.5 and later" cannot be treated as one model | Solid. Four data sets read at the source (articles, blog posts, fiction, PRs) show the em dash collapsing between Opus 5 and 5.5 |
| Em dashes, "delve"-type words and additive connectives no longer mark Opus 5.5 | Solid for web articles and PRs. For 5.6 it rests on 42 PRs |
| High vocabulary variety within a document is the best-supported single feature | Moderate. The Opus figures come from one industry data set with one prompt; the direction is peer-reviewed on other models |
| Short verbs with inanimate subjects are a habit of the 5.x models | Moderate. Our PR counts, web article counts and a preprint on essays agree; documentation is untested |
| A pooled score beats single rules within one genre and fails when moved to another | Moderate for PRs, weak elsewhere |
| The std/cohesion measures separate Opus from human text better than most std/prose rules | Moderate. Our own run on PRs and paired articles agrees; each measure alone catches 0–7% at 1% false positives |
| Most std/prose and std/cohesion rules have no published test on Opus 4.5 or later | Solid as a statement about the sources found |

## Technical documentation by Opus is unmeasured

The linter's target genre is missing from the literature. No study, data set or project we found compares READMEs, design documents or reference documentation by Opus 4.5 or later with human ones. Every verdict in this report is therefore borrowed from another genre.

Three sources come near. [Clark et al.](https://arxiv.org/abs/2610.29162) [pre] compare coding replies with StackExchange answers. The linter project [vale-ai-tells](https://github.com/tbhb/vale-ai-tells) [ind] counts patterns in seven human technical corpora and in agent-written documentation, but our research notes record no model version for the agent text. The [PR corpus](https://github.com/louisabraham/load-bearing) that we counted ourselves names versions, yet its human side is unverified text from early 2025, the topics are unpaired, and people may have edited the Claude side.

We later measured one feature on documentation ourselves. The learned word score flags 97% of 307 repository documents credited to Opus 5 or later and 0.4% of 250 from 2022 or earlier ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/repo_docs.md) [own]). Layout alone also separates those two groups (AUC 0.973), so we repeated the test with form held equal. On plain sentences the score flags 96% against 2.2%. In 2026 it flags 2 of 25 projects that ban AI text and 29 of 76 that don't ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/form_leaks.md) [own]). That version missed most text by Opus 4.5 and 4.6. The current one, with 2,500 words that count once per file, catches 88% of Opus 4.6 and 97% or more from 4.7 on in repositories it never saw, at 0.5% of 548 human documents ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/improved_score.md), [notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/The current one, with 2,500 words that count once per file, catches 88% of Opus 4.6 and 97% or more from 4.7 on in repositories it never saw, at 0.5% of 548 human documents ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/strict_limit.md) [own]). The rule-by-rule verdicts below still rest on other genres.

The literature points to weaker signals in documentation than in essays. Scientific text drafted from notes is harder to detect than open-ended text ([SciDet-Bench](https://arxiv.org/abs/2612.35160) [pre], no Claude model tested), and most documentation is written from code or a spec.

## Versions differ too much to pool

Versions cannot be pooled. A rule tuned on Opus 5 is partly wrong for 5.5, and a corpus labelled only "Claude" is unusable for calibration.

In the table, "n/m" means not measured. Web articles are [Graphite's](https://graphite.io/research/ai-tells-opus-5-5-update) [ind], with paired human articles from before December 2022. Fiction is our count [own] on [EQ-Bench stories](https://eqbench.com/creative_writing.html) with identical prompts and no human side; the slop score is EQ-Bench's own [ind]. PR rows are [own]. Rows marked A use descriptions of at least 50 words ([method](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/corpora_and_baselines.md)), rows marked B at least 100 words and at most five PRs per author ([method](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/practitioner_rules_and_lexicons.md)).

| Genre | Feature | Human | 4.5 | 4.6 | 4.7 | 4.8 | 5 | 5.5 | 5.6 |
|---|---|---|---|---|---|---|---|---|---|
| Web | Em dash | 3.13 | n/m | 0.20 | n/m | n/m | 2.93 | 0.015 | n/m |
| Web | "rather than" | 0.108 | n/m | 0.890 | n/m | n/m | 2.138 | 0.890 | n/m |
| Web | "matters" | 0.052 | n/m | 0.458 | n/m | n/m | 0.794 | 0.691 | n/m |
| Web | "genuinely" | 0.009 | n/m | 0.187 | n/m | n/m | 0.617 | 0.066 | n/m |
| Web | "not X, it's Y" | 0.19 | n/m | 0.36 | n/m | n/m | 0.29 | 0.1 | n/m |
| Web | Hallmark words (crucial, delve) | 0.44 | n/m | 0.93 | n/m | n/m | 0.44 | 0.3 | n/m |
| Web | Vocabulary variety (MTLD) | 85.6 | n/m | 129.0 | n/m | n/m | 150.3 | 132.4 | n/m |
| Web | Sentence length, SD over mean | 0.64 | n/m | 0.38 | n/m | n/m | 0.46 | 0.42 | n/m |
| Web | Mannered score, 0–100 | 6.65 | n/m | 15.01 | n/m | n/m | 16.75 | 10.57 | n/m |
| Fiction | Em dash | n/m | 11.09 | 13.18 | 11.34 | 11.27 | 8.86 | 1.32 | n/m |
| Fiction | "wasn't X. It was Y" | n/m | 0.25 | 0.56 | 0.60 | 0.50 | 0.71 | 0.59 | n/m |
| Fiction | Triad "a, b, and c" | n/m | 1.15 | 1.53 | 2.00 | 1.71 | 2.77 | 2.45 | n/m |
| Fiction | Sentence length, SD over mean | n/m | 0.86 | 0.95 | 1.00 | 0.88 | 1.02 | 0.86 | n/m |
| Fiction | Slop score, lower is better | n/m | 16.23 | 12.12 | 11.09 | 13.16 | 6.59 | 10.43 | n/m |
| PR, A | Em dash | 0.05 | 2.33 | 10.12 | 12.50 | 11.07 | 9.13 | 0.72 | 0.35 |
| PR, A | "rather than" | 0.09 | 0.41 | 0.08 | 0.31 | 0.45 | 2.86 | 0.25 | 0 |
| PR, B | ", not X" | 0.10 | n/m | 0.65 | 0.95 | 1.26 | 1.87 | 0.84 | 0.79 |
| PR, B | keep(s) | 0.20 | n/m | n/m | 0.65 | 0.69 | 0.70 | 1.59 | 1.29 |
| PR, B | refuse(s/d), refusal | 0.01 | n/m | n/m | 0 | 0.09 | 0.55 | 1.19 | 1.18 |
| PR, B | "nothing" | 0.10 | n/m | n/m | 0.15 | 0.28 | 2.59 | 1.39 | 1.63 |
| PR, B | ", so the/a/it …" | 0.23 | n/m | n/m | 1.00 | 2.51 | 4.50 | 2.91 | 2.42 |

The two PR counts select descriptions differently and disagree on level: Opus 4.8 has 11.07 em dashes in A and 15.1 in B. They agree on direction.

Opus 4.5 and 5.6 are thinly covered. For 4.5 the evidence on simple features is 47 attributed PRs, the fiction set and one study of product reviews. For 5.6, released on 21 December 2026, there are 42 PRs and a vendor statement that it "writes more concisely than Claude Opus 5.5" ([Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) [vendor]). We found no independent style study of it.

Three apparent contradictions have explanations in the method:

Opus 4.6 has almost no em dashes in Graphite's articles and many in PRs and fiction. Graphite's prompt asked for "no markdown". Under a similar instruction, essays by Opus 4.6 fell from 9.09 to 0.19 em dashes ([Freeburg](https://arxiv.org/abs/2603.27006) [pre]). Opus 5 kept its dashes under Graphite's prompt, so record the prompt type beside any dash rate. Effort level changes style far less: the slop score of Opus 5.5 moved from 10.68 at medium to 9.34 at xhigh ([test](https://github.com/mrdivax/eqbench-cw-claude) [ind]).

"Rather than" is at 8 times the human rate in articles by Opus 5.5. In its PRs the rate is 0.25, below the 0.43–0.58 we count in human design documents [own]. Era also plays a part. Claude used the phrase more than ACL papers of 2019 did, and no more than arXiv papers of 2026 ([Zamaraeva et al.](https://arxiv.org/abs/2610.10092) [pre]).

Opus 5.5 looks better than Opus 5 on Graphite's mannered score and worse on EQ-Bench's slop score. One is a Claude judge rating metaphor and flourish in articles, the other a count of overused words, contrasts and trigrams in fiction.

## Which features hold, which stopped working, which reversed

Vocabulary variety has the strongest support. Within a document Opus uses more distinct words than people do, with d = +1.4 for Opus 5 and +1.1 for 5.5 ([Graphite](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-features.json) [ind]). A study of ten other models finds the same direction at about two standard deviations ([Shan et al.](https://arxiv.org/abs/2608.27855) [peer]). Studies that report low diversity use raw type-token ratio on texts of unequal length, or measure variety across a whole corpus. Words are also longer than human ones, with an effect that is shrinking (d = +0.7 for Opus 5, +0.4 for 5.5) [ind].

Contrast and salience phrases still separate web articles. "Rather than" occurs in 50% of Opus 5.5 articles and 7% of human ones, and "matters" in 45% and 3% ([Graphite](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-bigrams.json) [ind]). Coverage is a better guide for a rule than the ratio. "This matters" has the headline ratio of 116, but it occurs in only 5% of articles, about once in 18,000 words.

The short-verb habit appears in two genres. Fourteen verbs (stays, holds, carries, keeps, reads, names, asks, leaves, gains, sees, sits, lands, matters, belongs) run at 5.7 times the human rate in Opus 5 articles and 4.8 times in Opus 5.5 articles, and they separate PRs with AUC 0.84–0.90 for Opus 5 to 5.6 ([our checks](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/coordinator_checks.md) [own], article rates from Graphite [ind]). Clark et al. [pre] find 4.1–4.4 times the human rate of inanimate subjects with animate verbs in Opus essays. Those values are read off a figure, the human side is school students, and an LLM judge discarded about six in seven candidates. This supports bringing back the dropped `animate-inanimate` idea as a density of listed verbs. The AUC of 0.50 on HAP-E came from older models.

Low variation in sentence length keeps its direction in articles, with a small effect (d = −0.3). In fiction Opus varies far more.

Document structure has direct evidence on Opus 4.7 and 4.8, but measuring it takes an LLM annotator. Model introductions, Opus 4.8 among them, cover 6.1–7.4 of 10 rhetorical steps where people cover 5.3 ([CARS study](https://arxiv.org/abs/2610.01353) [pre]). Model op-eds, Opus 4.7 among them, move from support to a proposal in 29% of paragraph transitions against 12% in human ones ([Argument Collapse](https://arxiv.org/abs/2606.01736) [pre]). A lint rule cannot count either today.

Several features stopped working. Em dashes, hallmark words and "furthermore", "moreover" and "additionally" are at or below the human rate in Opus 5.5 articles [ind]. The strict "not X, it's Y" fell from 0.36 in Opus 4.6 to 0.1 in 5.5, below the human 0.19 [ind]. "Load-bearing" went from 0.13 in Opus 5 PRs to 0.007 in 5.5 and to zero in 5.6 [own]. Offers such as "let me know" fell by about two thirds or more between Opus 4.7 and 5.5 in chat [own].

Others reversed. Low lexical diversity used to be read as an AI sign, and high diversity now is. Our `stock-words` list fires about 30 times more often on human PRs than on Opus 5.5 PRs (202 against 7 per million words) [own]. "This PR adds" and "comprehensive, robust, ensure" now mark human or older text in PRs [own]. "Says" and "only", both raised in PRs, are below the human rate in articles [ind].

## Pooled features catch most PRs and fail across genres

Combining weak features works when the test text resembles the text used to choose them. The next table gives detection at a stated false-positive rate (FPR).

| Features | Text | FPR | Detected | Grade |
|---|---|---|---|---|
| Density score: 15 verbs, 7 absolutes, ", so the" clauses | PRs, length-matched | 1% | 4.6: 11%, 4.7: 27%, 4.8: 35%, 5: 73%, 5.5: 65%, 5.6: 69% | [own] |
| 25 words picked on half the authors, tested on the other half | PRs | 1% | 5: 59–62%, 5.5: 58–63% | [own] |
| 14 short verbs alone | PRs | 1% | 5: 23%, 5.5: 22%, 5.6: 19% | [own] |
| 101 words picked from web articles | PRs | 1% | 5, 5.5, 5.6: 0% | [own] |
| Word counts, random forest | Product reviews imitating a named person | 3–5% | 4.5: 96% labelled as Opus among seven classes ([study](https://arxiv.org/abs/2611.05771)) | [pre] |
| 22 style features, logistic regression | Russian articles | 1% | 4.8: 100%; on an unseen genre 3% in the final run and about 90% in an earlier one, four models pooled ([study](https://arxiv.org/abs/2611.05385)) | [pre] |
| 14 style features, logistic regression | Eight open models, five genres | 1% | 80%; 17.5% on AI-edited human text ([study](https://arxiv.org/abs/2608.27855)) | [peer] |

The density score reaches AUC 0.96–0.97 on length-matched PRs of Opus 5, 5.5 and 5.6. That figure has limits. The score was designed after looking at the same corpus, the AUC covers PR descriptions only, and the human PRs are a year older than the Claude ones. Against chunks of human design documents the detection rate falls to 57%, 46% and 37% [own]. The held-out word test in the second row is the fairer estimate.

The score weakens elsewhere. Pooled over the sample texts of Clark et al., it is 14.2 in Opus 5 essays and 11.6 in Opus 5.5 essays (12 documents each). Human design documents have a median near 6 and a 99th percentile between 19.7 and 27.2, depending on the source [own]. A limit at the 99th percentile would miss a typical Opus essay. In web articles "says" and "only" reverse, and "never" and "nothing" are at the human rate in Opus 5.5.

Published results fail in the same way. The Russian study compares machine and human text from different genres. On the one genre that has both, detection at 1% FPR is 3% in its final run and was about 90% in an earlier run on nearly the same corpus, where the validation split happened to select a stronger regularisation. At the default threshold that genre has a 31% FPR. The ranking stays good (AUROC 0.943), so the failure lies in where the limit falls. A word-frequency detector with a median of 93% on versions it was trained for catches 4% of GPT-5 text when trained on earlier versions ([LLM turnover](https://arxiv.org/abs/2610.11599) [pre], Claude excluded). The study of Opus 4.5 reviews and the Russian study of 4.8 are the only published classifiers on simple features for Opus 4.5 or later that we found. Neural detectors are no guarantee either: Pangram reports over 99% on Opus 5.5 chat text [vendor], and an independent test found 76% on Opus 5 at the vendor's own threshold ([HALO](https://arxiv.org/abs/2609.31876) [pre]).

For the linter, this argues for one summed score with a limit set per genre and length, reported beside the single rules. Treating "any rule fired" as a verdict multiplies errors: 23 detectors, each at 1% FPR, together flagged 11.9% of human abstracts ([LLM turnover](https://arxiv.org/abs/2610.11599) [pre]). In a normal model with 30 independent features, each shifted by half a standard deviation, a sum catches 66% at 1% FPR and an "any" test 5%. With an average correlation of 0.2 the sum falls to 10% (arithmetic from our notes). Ten features that measure different things are therefore worth more than fifty near-duplicates.

## Rule-by-rule verdicts

These verdicts rest on published sources and simple counts. The next section revises ten of them from a run of the rules themselves. "No evidence" means that no source found measures the rule's pattern on Opus 4.5 or later. The verdicts concern detection and characterisation. A rule can still be good writing advice. Figures for "late-2026 Claude PRs" pool all Claude models.

| Rule | What it counts | Verdict | Reason | Grade |
|---|---|---|---|---|
| `salience-flag` | Sentences opening "This matters" or "This is important" | Change | "This matters" is at 116 times the human rate in 5.5 articles. The rule misses "That distinction matters"; "that _ matters" was at 0.142 in Opus 5 and 0.037 in 5.5, human 0.001 | [ind] |
| `importance-frame` | Headings and sentences opening "Why … matters" | Keep | In 8% of 5.5 articles and 0.1% of human ones | [ind] |
| `signpost` | "here's the part/what/why", "the honest answer is" | Change | Signposts fell from 0.79 to 0.53 between 5 and 5.5, "the honest answer" to zero. The rule misses "Here is the part" and "the honest version" | [ind], [vendor] |
| `recap-marker` | Sentences opening "In short", "In summary", "To sum up", "TL;DR" | Change | "In short" rose from 9 to 100 uses per 1,000 answers. Add "Together, these" (11% of 5.5 articles, 0.2% of human ones) and "Taken together" (4%, 0.1%) | [vendor], [ind] |
| `stock-validator` | "you're absolutely right", "great question" | No evidence | No rate found. Anthropic describes 4.8 as having "minimal validation-forward phrasing" | [vendor] claim |
| `corrective-antithesis` | Paragraphs with "It's not X. It's Y." and variants | Change | The strict form is below the human rate in 5.5 articles, and the limit of 5.17 is far above every Opus rate reported. Test a presence rule for "is not a _ it is" (human 0.0002, Opus 5 0.060, 5.5 0.014) | [ind] |
| `additive-antithesis` | Paragraphs with "not X, but Y", "not only … but also" | Keep | As advice. "Not … but" is at 0.24 in 4.7 chat and 0.15 in 5.5, with no human baseline; the limit is 3.18 | [own] |
| `cleft-antithesis` | "What matters is not X but Y" | No evidence | Not measured | none |
| `fragment-antithesis` | A fragment of up to four words, then "Not Y." | Keep | "Not X." fragments are at 0.60–0.91 in fiction, without a human baseline. Sentences opening No, Nothing or Not are at 0.74 in late-2026 Claude PRs, human 0.05 | [own] |
| `countdown` | "No X. No Y. Just Z." as three sentences | Change | The exact shape is unmeasured. "No X and no Y" within a sentence is at 0.20 in 5.5 PRs, 0.003–0.006 in design documents | [own] |
| `challenges-formula` | Sentences opening "Despite its …" with "challenges" | No evidence | Not measured | none |
| `rather-than` | Sentences with "rather than" or "instead of" | Change | Direction depends on genre. After a comma (", rather than leaving …") the pattern has about 30 hits in seven human technical corpora, the bare phrases 1,750 | [ind], [own] |
| `postposed-negation` | Sentences with ", not X" | Recalibrate | The antithesis form that persists in PRs: 1.87 in Opus 5, 0.84 in 5.5, 0.79 in 5.6, human 0.10, design documents 0.16–0.23. The limit is 5.17. [AntiSlop](https://github.com/highbeampub/AntiSlop) finds it in about half of technical articles, mostly with content, and more often in human text than in models of 2022–2023 | [own], [ind] |
| `concessive-pivot` | Sentences opening "While …," | No evidence | Not measured | none |
| `caveat-marker` | Sentences with a word of `caveats` | Change | Caveat markers rose 23% from 5 to 5.5, no human baseline. Remove `perhaps` and `tends to`, which [Wikipedia's editors](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1393990439) list as human signs | [vendor]; editors' judgement |
| `bullet-density` | List items that hold a paragraph | No evidence | 13.6 bullets in 5.5 chat, limit 91. No comparison with human documentation | [vendor] |
| `em-dash` | Sentences with an em dash | Keep | Useful for 4.6 to 5, where PRs have 9–12.5 dashes. Silent on 5.5 (0.72) and 5.6 (0.35) | [own], [ind] |
| `tricolon` | Triads of single words | Keep | Triads rose from 2.71 to 3.66 in blog posts from 5 to 5.5. No human baseline, and the sources' patterns differ from ours | [ind] |
| `copula-avoidance` | "serves as", "stands as", "functions as", "boasts" | No evidence | Wikipedia's editors attribute it to GPT and Gemini and do not name Claude | editors' judgement |
| `participle-tail` | Sentences ending on ", ensuring …" and similar | No evidence | No rate on Opus. A word group with "ensure" and "enhance" is at 0.03 in late-2026 Claude PRs, human 2.62, which points against it | [own] |
| `significance-claim` | Phrases of the `significance` table | Change | GPT-4-era phrases. In 5.5 articles "reflects a broader" is at 114 times the human rate, "a meaningful difference" at 67. The entry `reflects broader` does not match "reflects a broader" | [ind] |
| `stock-vocabulary` | Sentences with a word of `stock-words` | Drop | 0.007 in 5.5 PRs, 0.20 in human PRs; AUC 0.49. Only `dependable` (23 times) and `quietly` (11 times) are raised, in articles; an article list for `overrep` could hold them | [own], [ind] |
| `abstract-verb` | Sentences with keeps, leaves, matters, belongs | Change | Extend to the 14 verbs above and set a new limit. The 99th percentile of 990 human design documents is 9.4 uses per 1,000 words | [own], [ind] |
| `sentence-rhythm` | Variation of sentence length below 0.4 | Keep | Right direction, but typical 5.5 text passes (0.475 in chat, 0.42 in articles). Use it as an input to a pooled score | [ind], [vendor] |
| `paragraph-rhythm` | Variation of paragraph length below 0.36 | No evidence | Not measured | none |
| `overrep` | 60 `baseline` words at over 10 times their human rate | Change | The words come from the older HAP-E models, and [unbot](https://github.com/aijacob/unbot) reports that newer models dropped most such words. Keep the method and use one dated list per genre, since the article words caught no 5.x PRs at 1% FPR | [ind], [own] |
| `disjoint-sentences` | Share of sentences with no content word from the one before | No evidence | Sentence overlap is unmeasured on Opus | none |
| `weak-carry` | Mean share of content words carried over | No evidence | As above | none |
| `term-drift` | Median distance until a longer word returns | No evidence | Unmeasured. High vocabulary variety makes an effect plausible | none |
| `word-variety` | Distinct words per 50-word window, warns when high | Keep | The direction matches the data for Opus and for other models. No source reports this exact measure on Opus | [ind], [peer] |

The limits themselves have a problem in short files. At `min-words` 300, one hit is 3.3 per 1,000 words, which exceeds the limits of `abstract-verb`, `additive-antithesis`, `concessive-pivot` and, just barely, `tricolon`. A single "serves as" trips `copula-avoidance` in files under 571 words, and one phrase trips `significance-claim` in files under 1,667 words. I confirmed the `abstract-verb` and `copula-avoidance` cases with the current build. A minimum hit count, which only `overrep` has, would fix this. Limits by length bin would go further, because rates vary more in short documents.

Two comments in `std/prose` are out of date. `rather-than` and `postposed-negation` are described as "at most twice" the 2019 human rate, but their limits of 6.7 and 5.17 are 50 and 105 times the rates they cite. `docs/rules.md` has the correct account, a 99th percentile of human documents.

Three edits need no further data: drop `stock-vocabulary`, add a minimum hit count, and correct those comments. The other changes should wait for a run on paired documents. For `overrep` in web articles there is a starting list, the words at four times the human rate or more in Opus 4.6, 5 and 5.5 alike: practical, meaningful, genuine, reflects, builds, broader, consistently, signals, carries, manageable, modest, quietly ([Graphite](https://graphite.io/articles/ai-tells-opus-5-5-update/explorer/index.json) [ind]). A list for documentation has to come from our own corpus.

## What our own rules do on Opus text

We ran satz 0.3.3 on 680 PR descriptions by Opus 4.6 to 5.6 and 9,306 human ones, on 211 articles by Opus 5.5 paired with their human originals, on paired fiction and books, and on 810 essays by Opus 4.8, 5 and 5.5 ([notes and full tables](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/rule_run.md) [own]). No Opus-written documentation was available, so the target genre is still untested.

With shipped settings the rules barely tell Opus 5.5 from people. A density or cohesion rule flags 47% of its longer PR descriptions and 38% of human ones. In articles the shares are 69% and 45%. Human design documents, the genre our limits were set on, are flagged at 10%. On Opus 4.8 and 5 the shares are 93% and 84%, mostly because of `em-dash`. Only one human PR description in ten reaches `min-words`, so the density rules skip most text of that kind.

The next table gives the AUC of each rule's value. At 0.5 a rule does not separate, and below 0.5 it points the wrong way. PRs are matched by length.

| Rule | PR, Opus 5 | PR, Opus 5.5 | Articles, Opus 5.5 | Verdict from the literature | Revised verdict |
|---|---|---|---|---|---|
| `word-variety` | 0.80 | 0.72 | 0.69 | Keep | Keep. Weaker on 40 PRs of 5.6 (0.57) |
| `weak-carry` | 0.80 | 0.72 | 0.67 | No evidence | Recalibrate, use in a pooled score |
| `disjoint-sentences` | 0.61 | 0.69 | 0.70 | No evidence | Recalibrate, use in a pooled score |
| `term-drift` | 0.64 | 0.68 | 0.73 | No evidence | Recalibrate by length, use in a pooled score |
| `abstract-verb` | 0.64 | 0.66 | 0.59 | Change | Unchanged. The best single rule on 5.5: 23% caught at 1% FPR |
| `postposed-negation` | 0.64 | 0.59 | 0.51 | Recalibrate | Unchanged, for PRs only |
| `rather-than` | 0.78 | 0.49 | 0.60 | Change | Unchanged |
| `em-dash` | 0.78 | 0.55 | no data | Keep | Unchanged |
| `tricolon` | 0.53 | 0.60 | 0.56 | Keep | Unchanged, weak |
| `sentence-rhythm` | 0.51 | 0.44 | 0.50 | Keep | Drop as a tell. In fiction it reverses (0.21) |
| `additive-antithesis` | 0.49 | 0.48 | 0.47 | Keep | Drop as a tell |
| `caveat-marker` | 0.41 | 0.40 | 0.47 | Change | Drop as a tell. Opus uses these words less than people |
| `bullet-density` | 0.17 | 0.35 | 0.49 | No evidence | Drop as a tell. Human PRs hold more list items |
| `concessive-pivot` | 0.50 | 0.49 | 0.44 | No evidence | Drop as a tell. In articles Opus is above its original in 1 pair and below in 23 |
| `copula-avoidance` | 0.49 | 0.49 | 0.50 | No evidence | Drop as a tell. Almost absent from Opus text |
| `participle-tail` | 0.48 | 0.48 | 0.51 | No evidence | Drop as a tell. Absent from the PRs |

"Drop as a tell" means leaving the rule out of any score that is meant to recognise Opus. It can stay as writing advice. `stock-vocabulary` is confirmed as a drop (0.48–0.52), and `overrep` flagged no Opus file in any set. `paragraph-rhythm` stays open: it reads 0.71 in articles, but the two sides differ in layout, and it reverses in fiction. Among the presence rules only `signpost` fires often, in 20–28% of the essays and 3.6% of the articles by Opus 5.5 against 1.0% of the human ones. The essays have no human side.

A logistic regression over the 20 rule values catches 73% of Opus 5 PRs and 38% of Opus 5.5 PRs at 1% FPR, on held-out folds. Trained on Opus 5.5 PRs and tested on articles it catches 13%, and in the other direction none. The density score of short verbs, absolutes and ", so the …" caught 65% of Opus 5.5 PRs, so that one feature carries more than the 20 existing rules together.

## New rules worth testing

The patterns below are absent from std/prose. Human cost is the number of hits in the seven human technical corpora of vale-ai-tells unless stated. That project is MIT-licensed, so its regular expressions can be ported with credit. The patterns shown are shortened. The originals carry exclusions, and the hit counts belong to them.

| Candidate | Pattern | Evidence | Grade | Source and licence |
|---|---|---|---|---|
| Consequence clause | `, so (the\|a\|an\|every\|each\|its\|their\|any\|these\|those) (\w+ ){0,3}\w+s\b` | 1.08, 0.83 and 0.60 in PRs of 5, 5.5 and 5.6; 0.02–0.09 in design documents. About 0.6 in agent-written documentation, model unnamed. Human cost 58 | [own], [ind] | [ConsequenceClause](https://github.com/tbhb/vale-ai-tells/blob/main/styles/ai-tells/ConsequenceClause.yml), MIT |
| Stacked absence | `with no \w+ (and\|or) no`, "no X and no Y" | 0.20 in 5.5 PRs, 0.003–0.006 in design documents. Human cost about 30 | [own], [ind] | vale-ai-tells, MIT |
| Contrast after a comma | `, (rather than\|instead of) (\w+ing\|an?\|the)\b` | Human cost about 30. No Opus rate for this form | [ind] | vale-ai-tells, MIT |
| Matters phrases | `^(this\|that) \w+ matters\b`, `\bmatters (because\|more)\b` | "Matters because" at 146 times and "matters more" at 21 times the human rate in 5.5 articles | [ind] | Graphite, no licence stated; write our own pattern |
| Closing summary | Last paragraph opening "In short", "Together, these", "The bottom line" | Opus 5.5 ended 7 of 10 chat replies with "In short:" or an offer ([claude-terse](https://github.com/lowenbjer/claude-terse/blob/main/docs/models/opus-5-5.md)). "The bottom line" at 0.130, human 0.011 | [ind] | Our own pattern |
| A real X | `\ba real \w+` as a density | 0.54, 0.41 and 0.51 in PRs of 5, 5.5 and 5.6; 0.01–0.03 in design documents | [own] | Our own pattern |
| Summing-up appositive | `, an? (cost\|fact\|distinction\|constraint\|detail\|choice) (that\|which\|the\|no\|every)`, `, which is (what\|why)` | ", which is what/why" at 0.39 in Opus 5 PRs, 0.06 in 5.5, human 0.01. Human cost 2 | [own], [ind] | vale-ai-tells, MIT |
| Attention "worth" | `\bworth (knowing\|understanding\|remembering\|naming\|stating\|taking seriously)\b` | Marked by hand in Opus 5 blog posts. Human cost 0 | [ind] | vale-ai-tells, MIT |
| Verdict on the point | `\b(is\|was) (exactly \|the whole )?the point\b`, `the (trap\|catch\|gotcha) is` | Verdict phrases fell from 1.10 to 0.38 between 5 and 5.5, "the trap is" only from 0.16 to 0.13. Human cost 2 for the first pattern | [ind] | vale-ai-tells, MIT, for the first; [claude-compare](https://github.com/jimbobbennett/claude-compare) has no licence, so write our own for the second |
| Article frames | "is more than a _ it", "the result is a _ that", "whether you are _ a" | 98, 130 and 25 times the human rate in 5.5 articles; untested in other genres | [ind] | Graphite, no licence stated; write our own pattern |

Start with the first two. They have a rate on Opus 5.5 and a low count in human technical text.

The std/typeset rule `bold-run-in-head` has better evidence than most of std/prose. Bold lead-ins appear in 45% of late-2026 Claude PRs and 10.5% of human ones [own], and bold lead-in bullets rose from 2.02 to 4.96 in blog posts between Opus 5 and 5.5 ([Arize](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/) [ind]).

Some raised features should stay out. Absolutes ("every", "only", "still") run at about 5 per 1,000 words in human design documents [own], and "only" reverses in articles. Semicolons are high in PRs of Opus 5.5 (8.6, human 1.1) [own] and far below human in its articles (0.1, human 1.39) [ind]. Test counts and "not verified" mark a Claude PR, but they help a reviewer.

Two sources must not be copied into our MIT code. Wikipedia's wording is under CC BY-SA, and the rules of [vale-agent-prose](https://github.com/dteirney/vale-agent-prose) carry a Commons Clause.

## Corrections to the field guide

| Section | The guide says | Correction |
|---|---|---|
| 9 | In Anthropic's evaluations, answers were 40% less verbose | The figure is a quote from Box, a customer, in [Anthropic's post](https://www.anthropic.com/claude-opus-5-5) [vendor] |
| 9 | Em dashes fell from 2.92 to 0.015 | Add the human rate of 3.13 [ind]. Opus 5 was at the human level in that corpus, and 5.5 is far below it |
| 9 | The importance flag is the "newest signature" of 5.5 | "This matters" was at 0.022 in 4.6 and 0.040 in 5 before 0.056 in 5.5. "Matters" as a whole fell from 0.794 to 0.691 ([term rates](https://graphite.io/articles/ai-tells-opus-5-5-update/term-rates.json) [ind]) |
| 4 | Importance flags are the strongest tell of 5.5 | They have the highest ratios among the forms the guide lists. The 116 rests on 536 uses against 4. "Rather than" reaches ten times as many articles |
| 9, 7 | Processing load fell on 19 of 21 measures | The 95% intervals are clearly apart on 8 of them ([Clark et al.](https://arxiv.org/abs/2610.29162) [pre]) |
| 7 | All nine frontier models use more inanimate subjects than humans | Shown only for essays, against students in grades 6–12. Chat and coding had no human score |
| 9 | "Claudisms" fell from 4.79 to 2.38 | An LLM judge with 59–65% recall produced this. Earlier versions of the judge gave a drop of 27–34% ([claude-compare](https://github.com/jimbobbennett/claude-compare) [ind]) |
| 9 | (missing) | Negations fell from 10.52 to 7.53 between 5 and 5.5, a drop of 28% ([Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5) [vendor]) |
| 8 | GPT-4.1 has 9.1 em dashes "even when told not to" | That was under "no markdown". With em dashes banned it kept 3.86 ([Freeburg](https://arxiv.org/abs/2603.27006) [pre]) |
| 8 | Antithesis keeps appearing in newer models | True of "rather than" in articles and ", not X" in PRs. The strict "not X, it's Y" is below the human rate in 5.5 articles |
| 8 | Essays written with InstructGPT were less lexically diverse | Add the current picture. Within a text, recent models use more distinct words than people ([Shan et al.](https://arxiv.org/abs/2608.27855) [peer], Graphite [ind]). Sameness shows across texts |
| 4, 8, 9 | Graphite cited through Progressive Robot | Cite [Graphite](https://graphite.io/research/ai-tells-opus-5-5-update) directly; the figures checked match |

The word list behind `stock-words` also needs a note. Our entries `dependable`, `multifaceted`, `prioritize` and `quietly` came from a Wikipedia list that an editor [commented out on 23 December 2026](https://en.wikipedia.org/wiki/Special:Diff/1392986660) because the cited source did not seem to contain the words. Any list copied from that page needs a revision number and an expiry date.

## What to measure next

1. Use the learned word score, now in satz as the opt-in rule `ai-wording`, and collect its false alarms. The rule holds 2,500 words and pairs, and each counts once per file. At its default limit it flags 1 in 1,200 of 81,369 unseen human texts from before ChatGPT. In files of 300 or more prose words it flags 96% of PRs by Opus 5 and later and 98% of essays by Opus 5 and 5.5, against 1.7% of human PRs. In repositories it never saw it flags 96% of documents credited to Opus 5 or later, 93% of those credited to Opus 4.5 to 4.8, and 0.5% of human ones from 2024 or earlier. A limit of 65 lowers the human rate to 1 in 12,000 and still catches 87% of the documents credited to Claude ([notes](../research_notes/Prose%20tells%20of%20recent%20Opus%20models/strict_limit.md) [own]). On 33 documents written in one session, many of them partly copied from published pages, it flags 67%. Graphite's articles remain untested, if its download folder opens.
2. Build the paired corpus of technical documents. Take at least 150 human documents or sections from each of four registers (design proposals, reference or how-to documents, READMEs, technical blogs), 600 to 1,500 words each, pinned to a commit before 30 November 2022. Have a non-Claude model extract facts as fragments, and reject briefs that share six consecutive words with the source. Generate with Opus 4.8, 5, 5.5 and 5.6 through the API, without style advice or a system prompt, and leave the format free. Split by brief, with 25% for tuning and 75% held out.
3. Add side arms of 50 briefs each: Claude Code as the harness, higher effort, and topics from after the training cutoff. Claude Code comes first, because the linted text is written there.
4. Reset the limits on human documents by genre and length. A 99th percentile needs at least 1,000 documents. Around 300 pairs of 1,000 words are enough to see a doubling for rules that fire 0.3 times per 1,000 words or more. Rules under 0.1 should be pooled or judged by presence. An AUC between 0.45 and 0.55 on fewer than 300 pairs decides nothing.
5. Fit one pooled score, for example a regularised logistic regression on length-adjusted features. Report detection at 1% FPR with one genre and one version left out in turn.
6. Repeat the fixed prompt set at each Opus release, and store a model version and an expiry date with every word list.

A cheaper start for step 2 is to add an Opus arm to [HAP-E-2](https://huggingface.co/datasets/browndw/human-ai-parallel-corpus-2), whose human chunks and prompt are public. Its prompt asks the model to continue in the human's style, which hides tells, so a pass would be strong evidence and a failure weak.

Several questions stay open. We found no published vocabulary, rhythm or contrast rates for Opus 5.6, and no word-level data on expository prose by 4.5, 4.7 or 4.8 in English beyond PRs and the Opus 4.5 reviews. The system cards of Opus 4.7 to 5.6 could not be opened, so any style evaluation in them is missing here. The Claude apps' system prompts ban different words in different versions, and no source compares app output with API output. Part of the short-verb habit may come from the work agents are given, since a PR about access checks will contain "refuses" whoever writes it. The drift of human writing since 2022 is also unmeasured for simple rules, so our human limits may already be dated.
