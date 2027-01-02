# Reference and givenness: expressions a reader cannot resolve

Each finding carries a mark for how it was checked:
- **[read]** I opened the paper, README or licence file and took the number from there.
- **[snippet]** I saw it only in a search result; the page itself is blocked here. Check it before quoting.

Terms used below:
- *Antecedent*: the earlier words an expression refers back to.
- *Bridging*: a first mention that is understood through something mentioned earlier ("a house ... the door").
- *Hearer-old*: new in this text, but the reader already knows it ("the Sun", "Linux").
- *Information status*: the label of a mention as given, inferable, known to the reader, or new.
- *F1 / κ / α*: F1 combines precision and recall. κ and α are agreement between annotators corrected for chance (1 = perfect, 0 = chance).

## 1. What makes a first mention acceptable, and what happens when it fails?

### Takeaway
"The X" without an earlier mention is normal: about half of all definite noun phrases in news text are first mentions. It fails when the reader can neither recall the referent, nor infer it from the text with one clear link, nor build it from the phrase itself. The cost of inferring a missing antecedent in reading time is classic and well known, but it varies with how predictable the link is. Readers often do not notice or do not report a failure unless they are asked about the referent.

### Cited Findings
**Theory**
- Given-new contract: the writer agrees to build each utterance so that the reader can compute from memory the *unique* antecedent intended for the given information. If there is none, the reader must build a "bridge"; the reader takes the shortest bridge consistent with the contract, and the writer must be sure the reader can find it. [read] — [Clark 1975, "Bridging"](https://aclanthology.org/T75-2034.pdf)
- A definite first mention is licensed in several ways: general knowledge (larger situation), association with an earlier entity, or content inside the phrase itself (a complement or relative clause that establishes the referent). [read] — [Poesio & Vieira 1998, review of Hawkins and Prince](https://aclanthology.org/J98-2001.pdf)
- The Givenness Hierarchy (Gundel, Hedberg, Zacharski 1993) orders statuses from "in focus" to "type identifiable". "The N" needs only *uniquely identifiable*, while demonstratives need more; a demonstrative determiner is inappropriate when the referent is identifiable but not familiar. [snippet] — [Gundel et al., scan](https://www.coli.uni-saarland.de/~korbay/Courses/esslli04/Scans/gundel-etal.pdf)
- A 2025 corpus test of that hierarchy confirms the broad links between status and form in several languages, but could not derive the status "unique" from coreference annotation and proposes merging it with "referential". [read] — [Chiarcos 2025, CRAC](https://aclanthology.org/2025.crac-1.3.pdf)

**How common acceptable first mentions are**
- 1,040 definite descriptions in Wall Street Journal text: about 50% discourse-new, 30% anaphoric with the same head noun, 18% associative/bridging (one annotator, experiment 1). In experiment 2 the discourse-new share averaged 46%; roughly half of those were hearer-old and half hearer-new, but the annotators split these two very differently. [read] — [Poesio & Vieira 1998](https://aclanthology.org/J98-2001.pdf)
- Scientific articles (8,708 definite noun phrases, 14 papers). Computational linguistics / genetics: given 51.9% / 56.0%, associative 15.7% / 15.6%, self-contained by description 14.2% / 10.2%, "unused" (known from general knowledge) 11.9% / 11.7%. [read] — [SciCorp, Rösiger 2016](https://aclanthology.org/L16-1275.pdf)

**Effects on reading and comprehension**
- Haviland & Clark 1974: a sentence with a direct antecedent ("We got some beer out of the trunk. The beer was warm.") was understood in about 835 ms, one with an indirect antecedent ("We checked the picnic supplies. The beer was warm.") in about 1,016 ms, a difference of about 181 ms. The figures come from a lecture-slide summary, not the paper. [snippet] — [slides](https://studylib.net/doc/5276818/part-2)
- The cost is not constant: an inference can be almost free (car → steering wheel) and costly elsewhere (picnic supplies → the beer). [snippet] — search summary of work on the Garrod & Sanford scenario model, e.g. [PMC3893092](https://pmc.ncbi.nlm.nih.gov/articles/PMC3893092)
- Brain responses (Burkhardt 2006): given phrases show a reduced N400; new ones an enhanced N400 and then a P600; bridged ones first pattern with given and then with new phrases. [snippet] **Contested:** a later review describes the late effect as a more general positivity whose nature and generality "remains to be established". [snippet] — [Frontiers in Human Neuroscience 2019](https://www.frontiersin.org/articles/10.3389/fnhum.2019.00398/full)
- Missing or conflicting uniqueness information lowered acceptability and was associated with longer reading times (self-paced reading, 2023). [snippet] — [Cognitive Processing](https://link.springer.com/content/pdf/10.1007/s10339-023-01150-4.pdf) **Contested:** Müller & Mari 2021 found self-paced reading and eye tracking gave incompatible results for definites in implausible contexts. [snippet] — [Frontiers in Communication](https://www.frontiersin.org/articles/10.3389/fcomm.2021.634362/full)
- Natural story reading (54,026 held-out reading times on heads of phrases that refer back, 180 readers): more earlier mentions of an entity speed reading. The effect is significant but small: −0.20 ms per mention, about 20 ms at the maximum of 90 mentions. [read] — [Jaffe et al. 2020](https://aclanthology.org/2020.coling-main.404.pdf)
- Repairing a text helps: Britton & Gülgöz 1991 rewrote every point in a 1,000-word expository text where the reader had to infer a link; free recall by 170 undergraduates was much higher. [snippet] — [bibliographic entry](https://bibbase.org/network/publication/britton-glgz-usingkintschscomputationalmodeltoimproveinstructionaltexteffectsofrepairinginferencecallsonrecallandcognitivestructures-1991)
- The gain depends on the reader: low-knowledge readers benefit from explicit links, high-knowledge readers can do better with less cohesive text. **Contested:** the reverse effect was limited to less skilled high-knowledge readers in one study, and one replication did not find the interaction on all measures. [snippet] — [PMC4090711](https://pmc.ncbi.nlm.nih.gov/articles/PMC4090711), [publication list](https://soletlab.asu.edu/cohesion-publications/)

### Inferences
- "Definite and never mentioned before" is a candidate filter, not a detector. By the corpus figures, a rule on that alone would flag around half of all "the X" phrases, most of them fine.
- The theory gives a usable test with four exits. A first mention is fine if (a) something earlier licenses it by one clear link, (b) the intended reader knows it, (c) the phrase defines itself, or (d) the situation supplies it (the repository, the reader). Opaque means all four fail. Exits (a) and (b) need meaning and a reader model; (c) is partly visible in syntax.
- Classic experiments mostly test cases where the reader *can* build the link. They support "inference costs time" more than "unresolvable phrases destroy comprehension".

### Gaps
- I found no experiment on definite phrases in technical prose whose referent cannot be recovered at all.
- Original effect sizes for Haviland & Clark, Burkhardt, Garrod & Sanford and McNamara et al. could not be read (hosts blocked).

## 2. Automatic detection: information status, anaphoricity, bridging

### Takeaway
Telling given from new works well on news text (F1 about 87 to 90 on gold mentions). The class that matters here, "new in the text but inferable", is the weakest: F1 57 on gold mentions in 2021, and 35 to 50 for end-to-end detection with the best 2026 LLM pipeline. Trained students reach 0.24 to 0.83 F1 among themselves, so part of the ceiling is human disagreement. No corpus or model labels the failure case itself in technical text.

### Cited Findings
**Information status classification**
- ISNotes (50 news texts, 10,980 mentions; 8 classes), RoBERTa-large on gold mentions: accuracy 85.1. F1 per class: old 90.3, known from world knowledge 79.3, new 87.3, bridging 56.9. [read] — [Hou 2021, Tables 3 and 6](https://arxiv.org/pdf/2109.02753)
- Same system from raw text: overall F1 78.3; old 87.0, world knowledge 72.8, new 77.1, bridging 52.4. [read] — [Hou 2021, Table 4](https://arxiv.org/pdf/2109.02753)
- Bridging F1 on ISNotes over time: 18.9 at best in 2012 with the features of [Markert et al.](https://aclanthology.org/P12-1084.pdf), 42.2 in 2013, 52.7 in 2020, 56.9 in 2021. The main error is confusing bridging with new (202 bridging mentions labelled new, 142 the other way). [read] — [Hou 2021](https://arxiv.org/pdf/2109.02753)
- Transfer to scientific text: trained on news and tested on SciCorp, bridging recognition reached P 36.0, R 47.6, F1 41.0. It found domain cases such as "the objective function", "the previous optimization", "the target mRNA". [read] — [Hou 2021, Table 5](https://arxiv.org/pdf/2109.02753)
- Human agreement on ISNotes: κ about 0.75 to 0.77 (3 coarse classes) and 0.77 to 0.80 (fine); world knowledge 0.74 to 0.82; bridging 0.61 to 0.71. [read] — [Markert et al. 2012](https://aclanthology.org/P12-1084.pdf)
- SciCorp agreement: κ 0.68 (genetics) and 0.73 (computational linguistics); bridging 0.62 / 0.63; "unused" 0.65 / 0.67. The authors say they would have liked an expert for the genetics texts because it was hard to understand what refers to what. [read] — [Rösiger 2016](https://aclanthology.org/L16-1275.pdf)
- For definite phrases, separating first from later mention gave κ 0.76; separating bridging from everything else gave only κ 0.24. [read] — [Poesio & Vieira 1998](https://aclanthology.org/J98-2001.pdf)

**Bridging resolution with LLMs (2025 to 2026)**

LLMBridge, a pipeline of rules and an LLM; best backend Gemini-3.1-pro-preview; end-to-end setting; mean of two runs [read] — [Levine & Zeldes 2026, Table 2](https://arxiv.org/pdf/2605.29048), [EMNLP Findings version](https://aclanthology.org/2026.findings-emnlp.1073.pdf)

| Corpus | Detect the phrase: P / R / F1 | Also find its antecedent: F1 | Previous best (detect / resolve) |
|---|---|---|---|
| GUMBridge | 43.3 / 60.6 / 50.4 | 30.7 | none |
| ISNotes | 37.3 / 57.2 / 45.1 | 28.7 | 39.9 / 26.2 |
| BASHI | 22.7 / 73.6 / 34.7 | 20.2 | 32.1 / 18.3 |

- Small models: Qwen2.5-7B detects at F1 29.6 on GUMBridge and 36.0 after fine-tuning; Llama-3.3-70B reaches 32.0. If the bridging phrase is given, Gemini picks the right antecedent in 56 to 58% of cases. Long-distance and abstract links are missed more often. [read] — [same paper](https://arxiv.org/pdf/2605.29048)
- Plain prompting on GUMBridge test: GPT-5 detection F1 0.40 (P 0.43, R 0.38), antecedent accuracy 0.49; Llama-3.3-70B 0.20; Qwen3-235B 0.17. Single runs. [read] — [GUMBridge, Table 4](https://arxiv.org/pdf/2512.07134)
- DiscoTrack asks yes/no whether a marked phrase is bridging: GPT-5 scores 54.3 and GPT-4o mini at most 57.3; the best model, Aya-Expanse-8B, scores 62.2. The authors say even few-shot GPT-5 reaches about half the human score on detection and antecedent choice. [read] — [DiscoTrack](https://arxiv.org/pdf/2510.17013)
- CODI-CRAC 2022 shared task (dialogue), first-ranked system: bridging detection F1 23.2 to 43.5 and resolution F1 11.9 to 27.8 on predicted mentions, depending on dataset and training setup. [read] — [Table 8](https://aclanthology.org/2022.codi-crac.4.pdf)

**Human agreement on bridging**
- GUMBridge, four annotator pairs: detection F1 0.83, 0.79 (the two authors), 0.47, 0.24; pooled 0.62. Antecedent accuracy pooled 0.84. [read] — [GUMBridge, Table 3](https://arxiv.org/pdf/2512.07134)
- In the earlier pilot, detection F1 was 0.38. Of 172 phrases that only the second annotator marked, 64 (37%) were accepted as reasonable on review. The authors conclude older corpora are probably under-annotated and that disagreement came from different understanding of the entities. [read] — [Levine & Zeldes 2025](https://arxiv.org/pdf/2506.07297)

**Known to the reader or not (hearer-old)**
- For people in news: four readers agreed on who is known at 87% (κ 0.74) and 91% (κ 0.78). A classifier using only how the person was mentioned in source documents reached 76% accuracy (baseline 54%), and 75% on new data (baseline 60.8%). [read] — [Siddharthan et al. 2011](https://aclanthology.org/J11-4007.pdf)

**What language models know about entities**
- Probes find new versus already mentioned at up to F1 0.89 when the mention is given, but only 0.51 in the hardest setup where the model must also locate it. [read] — [Loáiciga et al. 2022](https://aclanthology.org/2022.coling-1.73.pdf)
- "John doesn't own a dog. The dog is ...": GPT-2 and GPT-3 sometimes continue as if the dog existed, and are not systematic. [read] — [Schuster & Linzen 2022](https://aclanthology.org/2022.naacl-main.71.pdf)
- Llama 2, Llama 3 and two GPT base models reliably respect that a referent must exist, but struggle to see that two indefinites introduce two different entities; humans reach 75% on the harder comparison. [read] — [LIEDER 2024](https://arxiv.org/pdf/2403.06301)

**Scientific and technical text**
- STEM abstracts (110 abstracts, 10 domains): coreference CoNLL F1 61.4 with in-domain training; agreement κ 0.68. Models trained on general text or on AI abstracts alone scored far lower. [read] — [Brack et al. 2021](https://arxiv.org/pdf/2101.00884)
- Requirements documents (DAMIR, 737 pronouns): annotators judged 46% ambiguous. Of those, about 87% were "unacknowledged": neither of the two annotators marked a doubt, but they judged the same antecedent differently. A detector reached 100% recall at about 60% precision. Pronouns only. [read] — [TAPHSIR 2022](https://arxiv.org/pdf/2206.10227)

**Closest existing work to the target: annotated failures of reference**
- *LQVSumm* (1,935 extractive news summaries plus 50 from another system) labels "definite noun phrase without reference to previous mention" (958 cases) and "first mention without explanation" (792). Agreement F1 63.2 and 70.9. Only the first correlates with readability scores by judges, and weakly (r −0.122); "first mention without explanation" does not (r 0.006). [read] — [Friedrich et al. 2014](https://aclanthology.org/L14-1467.pdf)
- *SNaC* (160 generated story summaries, about 9.6k marked spans) has two matching labels. "New character without introduction": expert α 0.91, crowd 0.69; fine-tuned T5-large F1 0.80, human 0.79. "Missing reference to an event or object", where the phrasing implies it was introduced before: expert α 0.25, crowd 0.10; model F1 0.21, human 0.22. Each worker had a different sense of which events or objects need more context. [read] — [Goyal et al. 2022, Tables 5 and 6](https://arxiv.org/pdf/2205.09641)
- In that study single annotators had high precision but low recall: spans marked by only one person were usually real errors. The authors therefore took the union of three annotators. [read] — [same paper](https://arxiv.org/pdf/2205.09641)
- *Extractive summaries* (1,600): 15.4% contain an incomplete coreference, meaning a phrase whose antecedent was left out. A coreference-based check correlates with human labels at r 0.48; general faithfulness metrics reach at most 0.21. It works by comparing with the source document. [read] — [Zhang et al. 2023](https://aclanthology.org/2023.acl-long.120.pdf)
- *UnImplicit 2021*: does a wikiHow sentence need clarification? (45,908 sentences, labels from real edits confirmed by 5 raters.) Best accuracy 68.4% overall against a 50% baseline and 62.3% for word features. By type: unclear pronoun 92.7%, missing complement 81.7%, missing modifier 53.6% (chance). On board-game manuals 59.1%, below the word-feature baseline (61.4%), but only 44 sentences. [read] — [Roth & Anthonio 2021](https://aclanthology.org/2021.unimplicit-1.4.pdf)
- *SemEval-2022 Task 7*: is a proposed clarification plausible? Best system 68.9% accuracy, human ceiling 79.4%, BERT baseline 45.7%. [read] — [task report](https://aclanthology.org/2022.semeval-1.146.pdf)
- *Text-based NP Enrichment (TNE)*: for every pair of noun phrases, which preposition links them ("the president [of Country]")? 5.5k documents, over 1 million links. Best model F1 52.4 (P 65.8, R 43.5); human agreement F1 94.4 on test. Out of domain the model drops to 28.2 on Reddit. [read] — [Elazar et al. 2022](https://aclanthology.org/2022.tacl-1.44.pdf)
- *Decontextualization of scientific snippets*: 487 questions that readers needed answered split into about a third definitions, 37 to 44% "what does this refer to", and a quarter to a third more context. End-to-end LLM output was judged acceptable in 33% of cases and a question-answer pipeline in 38% (no significant difference), but human rewrites only in 42%. Errors arise in asking and answering the questions, not in rewriting. [read] — [Newman et al. 2023](https://arxiv.org/pdf/2305.14772)

**Corpora: access and licence**

| Corpus | Content | Access and licence |
|---|---|---|
| [GUM](https://github.com/amir-zeldes/gum) / [UD version](https://github.com/UniversalDependencies/UD_English-GUM) | 24 genres incl. academic, how-to, textbook; about 291k tokens (v12). Tags every mention as given (active/inactive), accessible (inferable, aggregate, common ground) or new | Annotations CC BY 4.0; texts mixed, several non-commercial (essays, fiction, wikiHow, podcasts, letters); Reddit text must be fetched separately [read, [LICENSE](https://github.com/amir-zeldes/gum/blob/master/LICENSE.md)] |
| [GUMBridge](https://github.com/lauren-lizzy-levine/gumbridge) | 5,698 bridging cases on GUM v12 with subtypes | CC BY-NC-SA 4.0 per paper [read] |
| [GENTLE](https://github.com/gucorpling/gentle) | 8 unusual genres incl. proofs, legal, medical, syllabuses; same tags; meant as a test set | Open on GitHub; I found no licence file [read] |
| [ISNotes](https://github.com/nlpAThits/ISNotes1.0) | 50 news texts, 10,980 mentions | Annotation free for research; needs the LDC OntoNotes licence for the text [read] |
| [BASHI](https://aclanthology.org/L18-1058.pdf) | 50 news texts, 459 bridging cases | Built on OntoNotes; licence not checked |
| [SciCorp](https://aclanthology.org/L16-1275.pdf) | 14 full papers, definite phrases only | "Freely available" per paper; download host blocked, licence not checked |
| ARRAU | 348k tokens, 5.5k bridging cases, several genres | Counts from the GUMBridge paper [read]; licence not checked (LDC host blocked) |
| [Phrase Detectives](https://github.com/dali-ambiguity/Phrase-Detectives-Corpus-3.0) | Wikipedia and fiction; keeps every annotator's judgement | On GitHub; no licence statement found |
| [TNE](https://github.com/yanaiela/TNE) | 5.5k documents, NP links | MIT licence file in the repository [read]; best model downloadable |
| [SNaC](https://github.com/tagoyal/snac) | 9.6k error spans; trained T5 models | Google Drive links; no licence file found |

### Inferences
- "New character without introduction" works for models and people because the label covers names, a closed set with a clear test. The label closest to our problem ("object or event phrased as known but never introduced") is hard even for three trained people on the same text. Some of that is disagreement about the span and the reader, not noise.
- The detection gap sits in the positive class: models know how to spot "already mentioned". They cannot reliably separate "new but inferable" from "new and dropped in as if known". Our target is the second group, which none of the bridging corpora label: they record successful links only.
- The TNE task is the most direct trained proxy for "the gate *of what?*". A phrase whose head noun demands a complement ("surface", "maturity", "contract") but for which no link is found in the text is a candidate. Model recall of 43.5% means a missing link is weak evidence on its own.
- Detection needs the reader's side. Clarification edits show the split clearly: unclear pronouns are solved (93%), missing modifiers are at chance.

### Gaps
- No corpus with information status or unresolved reference for READMEs, design documents or LLM-written technical prose. I searched and found none.
- No published evaluation of an LLM on full information status labelling. One search, so absence is not proven.
- I did not read the CRAC 2025 result tables; its abstract says conventional systems still led over LLMs across 22 datasets ([findings paper](https://arxiv.org/pdf/2509.17796)) [read, abstract].

## 3. Shell nouns and abstract anaphora ("this approach", "the issue")

### Takeaway
These nouns are empty containers that only mean something together with content stated elsewhere. Research covers *finding* that content when it exists, with good results for a few nouns on news text. Nobody reports a detector for shell nouns whose content is missing.

### Cited Findings
- Schmid (2000) lists 670 English nouns that can act as shells, with their typical patterns ("the fact that", "this issue"). Being a shell is a use, not a fixed property of a noun. [read] — [Kolhatkar et al. 2018 survey](https://aclanthology.org/J18-3007.pdf)
- "This issue" in medical abstracts: 84.1% of antecedents lie in the adjacent sentence. Exact-match accuracy up to 60.8% on test (previous-sentence baseline 24.0%). Annotator agreement α 0.86 between two annotators. [read] — [Kolhatkar & Hirst 2012](https://aclanthology.org/D12-1115.pdf)
- Six nouns (fact, reason, issue, decision, question, possibility), precision at rank 1: 0.35 (decision) to 0.72 (reason) in 2013 [read] — [Kolhatkar et al. 2013](https://aclanthology.org/D13-1030.pdf); 76 to 93% with a neural ranker in 2017, choosing among candidates inside the correct sentence. [read] — [Marasović et al. 2017, Table 3](https://aclanthology.org/D17-1021.pdf)
- On unrestricted abstract anaphora (600 cases, ARRAU news) the same model reaches 43.8% at rank 1; a trivial baseline gets 38.4%. [read] — [Marasović et al. 2017, Table 5](https://aclanthology.org/D17-1021.pdf)
- When the content is in the same sentence ("the fact that ..."): accuracy 62% to 83% depending on the noun, baselines 33% to 74%. Crowd workers chose "none of the above" in about 30% of cases. [read] — [Kolhatkar & Hirst 2014](https://aclanthology.org/D14-1056.pdf)
- Crowd agreement on the exact antecedent: α 0.54. Workers agreed on the sentence more easily than on the exact words; "issue" and "decision" had many low-confidence answers. [read] — [Kolhatkar et al. 2013, LAW](https://aclanthology.org/W13-2314.pdf)
- Bare "this" without a noun slows reading and makes the referent harder to identify than "this + noun" (self-paced reading). [snippet] — [Crossley et al. 2017](https://asu.elsevierpure.com/en/publications/that-noun-phrase-may-be-beneficial-and-this-may-not-be-discourse-)

### Inferences
- A usable signal for our case: a shell noun with a definite or demonstrative determiner, no content clause in its own phrase, and no plausible content in the one or two sentences before. Distance helps because most real antecedents are adjacent.
- High published scores come from six nouns, with the right sentence given. On unrestricted cases the gain over a trivial baseline is about 5 points, so a pure resolver will not separate "resolvable" from "opaque" well.
- "The alternative we tried" fits this class; "the gate" and "provisioning maturity" do not. Shell nouns cover only part of the problem.

### Gaps
- No shell noun corpus of technical documentation, and no result after 2018 with current LLMs found.

## 4. Can writers, experts or models predict what a reader will not understand?

### Takeaway
Poorly. Experts reading for the audience catch a small share of real reader problems, and they disagree with one another. Direct feedback from readers helps, even in minimal form. Current LLMs show the same bias when asked to play a less informed reader.

### Cited Findings
**People**
- Fifteen technical writers marked expected reader problems in a public brochure, compared with thirty target readers: they predicted only a small proportion of the reader feedback, added many problems no reader had, and agreed little with one another. [snippet, abstract] — [De Jong & Lentz 1996](https://research.utwente.nl/en/publications/expert-judgements-versus-reader-feedback-a-comparison-of-text-eva/)
- A 2003 Dutch review puts it at no more than 15% of reader problems predicted across three studies; in two of them over 70% of predictions were made by one expert only. The same article reports 88% and 63% for a structured method (CCC model), so the method matters. [snippet] — [Tijdschrift voor Taalbeheersing 25](https://dbnl.org/tekst/_tij009200301_01/_tij009200301_01_0025.php)
- Speakers overestimate how well listeners understand their ambiguous sentences; overhearers who know the intended meaning do not make that error. [snippet, abstract] — [Keysar & Henly 2002](https://pubmed.ncbi.nlm.nih.gov/12009039/)
- Hinds 1999: experts mispredict novice performance, and the debiasing methods tried did not work. [snippet, secondary] — [summary](https://www.psychologytoday.com/us/blog/choke/201103/the-curse-expertise)
- In 45 expert-layperson pairs, learning suffered when experts over- or underestimated the layperson's knowledge; overestimated laypersons asked more comprehension questions. [snippet] — [Instructional Science](https://link.springer.com/article/10.1007/s11251-007-9021-x)
- Writers who were told only one number, how many readers identified the described figure, improved their descriptions; writers without feedback did not improve reliably. The task was describing Tangram figures, not expository prose. [snippet, abstract] — [Traxler & Gernsbacher 1992](https://pmc.ncbi.nlm.nih.gov/articles/PMC4266402)
- Tapping study (Newton 1990): tappers expected 50% of listeners to name the song, 2.5% did. [snippet] — [Wikipedia](https://en.wikipedia.org/wiki/Curse_of_knowledge) An unpublished thesis often retold; weak evidence for writing.
- Agreement between readers is better on "should this question be answered?": α 0.63 to 0.75 for the importance of reader questions. A fine-tuned 7B model reaches Spearman 0.62 with people, GPT-4 with few-shot examples 0.42. [read] — [Wu et al. 2024, QSalience](https://arxiv.org/pdf/2404.10917)

**Language models as stand-in readers**
- Predicting how hard exam items are for people: Spearman correlation averages 0.28 over all models (GPT-5 0.34, GPT-4.1 0.44) and is lowest in medicine (0.13). Telling the model to act as one specific student helps or hurts unpredictably; averaging over several simulated students helps somewhat (average 0.35, GPT-5 0.47). Items hard for people are often trivial for models. [read] — [Li et al. 2026](https://arxiv.org/pdf/2512.18880)
- Role play: across 11 open models, characters used speech they could not understand or hear at 67 and 72 percentage points above a guessing baseline, although most models correctly stated what the character perceives. Giving the model *only what the character can observe* stopped the leak. Single-author preprint. [read, abstract] — [Zhang 2026](https://arxiv.org/pdf/2610.17327)
- In a picture-matching game with repeated reference, vision-language models could not build common ground with a partner the way human pairs do. [read, abstract] — [Zeng et al. 2026](https://aclanthology.org/2026.acl-long.410.pdf)

### Inferences
- A prompt like "mark what a newcomer would not understand" is the weakest design: the model already knows, or guesses, what is meant. Withholding information is better: show a model only the text up to the phrase, ask what it refers to, and compare answers across samples or with the full context.
- If simulated readers are used at all, averaging several is better supported than trusting one persona.
- Labels from one expert will miss most real reader problems. Labels should come from several readers, and a phrase marked by only one of them should not be dropped as noise.

### Gaps
- I found no study in which authors of technical documentation predicted which *expressions* their readers would fail to resolve.
- Primary numbers for De Jong & Lentz, Keysar & Henly, Hinds, and Hayes & Bajzek were not readable here.

## 5. Unclear reference: what readers do, and how far people agree

### Takeaway
Readers often leave an unclear reference unresolved and read on without slowing down. People also disagree without noticing. So neither reading speed nor a single annotator's "looks clear to me" is a safe measure; asking readers what the phrase means, and comparing the answers, is.

### Cited Findings
- Ambiguous pronouns were read as fast as unambiguous ones when comprehension questions were shallow, and slower only when the questions asked about the referent. [snippet, abstract] — [Stewart et al. 2007](https://pure.mpg.de/pubman/item/item_541556_7/component/file_2397820/Stewart_Holler_Kidd_2007.pdf); replicated in concept by [Creemers & Meyer 2022](https://www.mpi.nl/publications/item3376237/processing-ambiguous-pronominal-reference-sensitive-depth-processing) [snippet]. **Contested:** Grant et al. 2020 report a reading *advantage* for ambiguous pronouns. [snippet]
- 18 people annotating the same dialogue: 20.8% of phrases in the first half and 10.5% in the second were marked ambiguous by at least one person. The authors stress a second kind, *implicit* ambiguity: nobody notices, but annotators pick different referents. [read] — [Poesio & Artstein 2005](https://aclanthology.org/W05-0311.pdf)
- Phrase Detectives: 64.3% of 107,971 phrases received more than one interpretation, and 47.3% still had two or more after filtering by peer validation. The authors warn this is not the rate of true ambiguity. In OntoNotes, unclear interpretation or reference explains 31% of disagreements, about 7% of all phrases. [read] — [Poesio et al. 2019](https://aclanthology.org/N19-1176.pdf)
- A practical definition exists in requirements engineering: an ambiguity is harmful ("nocuous") if different readers read it differently, measured by the share of 13 or more judges who agree and a chosen threshold. At thresholds of 0.9 and above, more than 60% of the pronoun cases count as harmful. [read] — [Yang et al. 2010](https://aclanthology.org/C10-1137.pdf)
- LLMs rarely flag an unclear referent by themselves. Three 7B to 8B models sometimes knew the possible referents but failed to identify ambiguity without a direct hint. [read, abstract] — [2025 BlackboxNLP paper](https://aclanthology.org/2025.blackboxnlp-1.16.pdf). Five larger and smaller models mostly committed to one reading or listed all instead of asking. [read, abstract] — [2025 preprint](https://arxiv.org/pdf/2509.16107)

### Inferences
- The best supported operational definition of "opaque" is *divergence*: several readers, or several independent model samples, state in their own words what the phrase refers to, and the answers differ or stay empty. It needs no list of words and it matches how harmful ambiguity is measured in requirements work.
- For evaluation, report agreement per type. Expect names and acronyms to be easy, and abstract "known object" phrases to have low agreement (α 0.1 to 0.4 in SNaC). Compare the model with the human ceiling, not with 1.0.

### Gaps
- No test yet of whether sample divergence of an LLM predicts human failure to resolve a phrase in technical text. This is the experiment the project would have to run.

## Summary for the model design (inferences only)

| Construct | Evidence that it hurts readers | Measured how | Trained model or data to reuse | Expected difficulty |
|---|---|---|---|---|
| Missing antecedent, inferable | Good (reading time), size varies | Reading time, recall | GUM, GUMBridge, ISNotes; F1 35 to 50 | High |
| Known object that was never introduced | Weak to moderate (readability r −0.12) | Marked spans, several readers | LQVSumm, SNaC; F1 about 0.2 to 0.3 on "object or event" | Very high, people disagree |
| Unknown to this reader | Moderate | Ask readers; agreement κ 0.74 to 0.78 for people in news | Hearer-old classifier, 75% accuracy | Medium for names, unknown for project terms |
| Missing complement ("the gate of what?") | Indirect (edits by wiki authors) | Clarification edits | TNE, F1 52; UnImplicit, 54 to 82% by type | High |
| Empty shell noun | Limited (bare "this") | Find the content | Kolhatkar corpora; 44% unrestricted | High outside listed nouns |
| Divergent reading | Good in requirements work | Share of readers who agree | DAMIR, Phrase Detectives | Untested for noun phrases in documentation |

## Blocked sources

I did not work around any of these. "Refused" means the network settings rejected the host in this session. "Not tried" means I only saw the page in search results.

| Host | Status | What it holds | Why it matters |
|---|---|---|---|
| research.utwente.nl, dbnl.org | not tried | De Jong & Lentz 1996; Lentz & De Jong 2005; Elling & Lentz 2003 | The "at most 15%" figure for experts; **most valuable to confirm** |
| journals.sagepub.com | refused | Journal version of De Jong & Lentz 1996 and related work | Same |
| web.stanford.edu | refused | Clark's archive: Haviland & Clark 1974, Clark & Haviland 1977, Clark & Sengul 1979 | Original reading times for missing antecedents |
| pmc.ncbi.nlm.nih.gov | refused | Traxler & Gernsbacher 1992/1993; definiteness reading studies | Writer calibration, feedback effects |
| pubmed.ncbi.nlm.nih.gov | not tried | Keysar & Henly 2002 abstract | Speakers' overestimation |
| link.springer.com | refused | Uniqueness study 2023; expert-layperson study; Crossley et al. 2017 | Effect sizes |
| www.frontiersin.org | refused | Müller & Mari 2021; 2019 review of brain responses to definites | The contested findings |
| pure.mpg.de, www.mpi.nl | not tried | Stewart et al. 2007; Creemers & Meyer 2022 | Readers leaving references unresolved |
| psycnet.apa.org, www.sciencedirect.com | refused | Hinds 1999; Burkhardt 2006; Garrod & Sanford | Expert prediction, processing cost |
| catalog.ldc.upenn.edu | refused | ARRAU, OntoNotes | Licence terms and cost |
| gucorpling.org | refused | GUM and GENTLE pages | GENTLE licence |
| www.ims.uni-stuttgart.de | not tried | SciCorp and BASHI downloads | The only open scientific corpus with these labels |
| export.arxiv.org, api.semanticscholar.org, api.openalex.org, api.crossref.org | refused | Literature search interfaces | Systematic search instead of single queries |
