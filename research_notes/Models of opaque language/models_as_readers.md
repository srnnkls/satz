# Language models as readers: which signals show where a text is opaque

Research date: 2027-01-02 (UTC). Every number carries its reading depth:

- **[S]** I opened the paper's text and read the passage or table with the number (not always the whole paper).
- **[A]** I read only the abstract, at the source.
- **[N]** Search snippet only, not opened.
- **[I]** My own inference or calculation.

**Overall answer**

- Reading-time signals (surprisal, perplexity) describe effort. I found no study in prose where they predict failed understanding.
- Prompting a large model to point at bad places fails repeatedly, as in our own test.
- Small models trained on human judgements beat large prompted ones in six comparisons below.
- "Does this sentence need clarification or revision?" reaches 67 to 75% on balanced test sets, in five studies. Crowd workers reach 61% on the one dataset where they were measured.

## 1. Surprisal, entropy, information density and comprehension

### Takeaway
Surprisal is the best single text measure of reading *speed*, but a poor stand-in for *understanding*. The one study here that tested perplexity against comprehension questions found no effect; a question-answering measure did have one. Larger models fit human reading worse, because they know too much.

### Cited Findings

**What surprisal explains**
- Eye tracking on OneStop, original against simplified texts: readability formulas, supervised NLP scores, commercial scores and LLM ratings (GPT-4o, GPT-5) have low and often non-significant correlations with reading ease. Word length, frequency, entropy and surprisal do as well or better; surprisal is best overall. Idea density, integration cost and embedding depth are mostly not significant. [S] — [Gruteke Klein et al., Computational Linguistics, accepted 2026](https://arxiv.org/pdf/2502.11150)
- Linear models of reading time reach R² of 0.6 to 0.8 across languages, but most of it is not context. Once surprisal is made independent of word frequency, context explains only a small share. Word length alone explains about 10 to 21% after removing frequency. [S] — [Opedal et al., EMNLP 2024](https://aclanthology.org/2024.emnlp-main.179.pdf)
- Large models fit human reading *worse* as they get better at prediction. The reasons given are superhuman factual knowledge and superhuman memory of the text. Some training on domain text improves the fit to expert readers; too much of it harms the fit. [S] — [Oh & Linzen, 2025/2026](https://arxiv.org/pdf/2510.05141)
- Models whose predictions resemble simple n-gram statistics predict natural reading time best. [A] — [arXiv 2603.09872](https://arxiv.org/pdf/2603.09872)

**What it misses**
- Sentences that first mislead the reader ("garden path"): GPT-2 small, the best untuned model, captures about 7%, 19% and 15% of the human slowdown in three constructions. After fine-tuning on human reading times it captures 73%, 83% and 73% on held-out items. [S] — [Yoshida et al., 2026](https://arxiv.org/pdf/2604.18293)
- Limiting how many readings a model keeps in parallel raises the predicted effect, "but not nearly enough". [A] — [arXiv 2605.15440](https://arxiv.org/pdf/2605.15440)
- A process model with separate steps for misreading and repair fits reading *and* end-of-sentence comprehension data better than surprisal alone. Adding surprisal improves it further. [A] — [Paape et al., 2026](https://arxiv.org/pdf/2602.04489)

**Comprehension itself**
- Predicting whether one reader answers one question correctly (OneStop, balanced accuracy, chance 50%): text-only RoBERTa 58.7, best model with text and eye movements 59.2. For new texts: 54.8 against 55.5. Even measured eye movements barely show understanding. [S] — [Shubi et al., EMNLP 2024](https://arxiv.org/pdf/2410.04484)
- Crowd study on medical plain-language summaries (459 rigorous responses, multiple-choice accuracy): **GPT perplexity, BLEU, ROUGE, METEOR and LENS did not predict comprehension.** Only the question-answering metric QAEval did (β = 0.039, p = 0.035). Two coherence scores were close (p = 0.053). Human ratings had similarly small effects (β = 0.037 to 0.048, all significant). [S] — [Guo et al., 2025](https://arxiv.org/pdf/2505.10409)
- Same study: readers rated LLM-written and human-written summaries alike, but answered more questions correctly after the human ones. Rated clarity is not understanding. [S] — [Guo et al.](https://arxiv.org/pdf/2505.10409)
- Large differences in reading ease often give negligible differences in comprehension scores for adult native readers (three studies cited). [S] — [Gruteke Klein et al.](https://arxiv.org/pdf/2502.11150)

**Closest positive case: source code**
- 24 programmers, 72 snippet pairs, EEG. Peak model perplexity in a code region correlates with the brain response linked to confusion: ρ = 0.47 (p < 0.001) in confusing code, ρ = 0.05 (p = 0.66) in clean code. [S] — [Abdelsalam et al., 2025](https://arxiv.org/pdf/2508.18547)
- Marking perplexity peaks found 46 of 72 known confusing constructs, but also marked 112 regions in clean snippets against 115 in confusing ones. Correlation in the marked regions: 0.37 and 0.31. [S] — [same paper](https://arxiv.org/pdf/2508.18547)

**LLM-written prose**
- Nine frontier models use more rare word sequences and more inanimate subjects with animate verbs than people do. Most also use more stacked nouns, longer dependencies and reduced relative clauses, in conversation. The proposed cause is pressure towards information density. **No reader was tested.** [S] — [Clark, Martin & Mahowald, 2026](https://arxiv.org/pdf/2610.29162)

### Inferences
- [I] "The gate" and "provisioning maturity" are easy words. What fails is the link to a thing, not the prediction of the word. Surprisal is the wrong quantity for that, which fits our null result for surface features.
- [I] Surprisal is still worth one column in a trained model: a *difference* between a small general model and a large model (or one given the repository) estimates "knowledge the reader lacks". I found no paper that tested this for comprehension.

### Gaps
- No study found that relates word- or phrase-level surprisal to "I do not know what this refers to" in expository or technical prose.
- The effect sizes in the readability paper are in heat maps, which I could not read reliably from the PDF text.

## 2. Disagreement about meaning as a signal

### Takeaway
Comparing several *interpretations* of a passage detects ambiguity better than chance (AUROC mostly 0.58 to 0.73, in one setting 0.89). Comparing several *answers* often does not, because models settle on one reading. I found **no study showing that model disagreement predicts human confusion** about a phrase. The nearest evidence, on human label disagreement, shows weak correlations.

### Cited Findings

**Works, modestly**
- Generate clarifications of a question, group them by meaning, take the entropy. Mean AUROC over three datasets and three models: 63.3, against 60.9 for the best answer-based method. Best case (Claude Sonnet 4.5, AmbigQA): 71.5. Directly asking the model for its confidence is weaker (51.7 to 66.7). [S] — [Findings of EMNLP 2026](https://arxiv.org/pdf/2609.04543)
- CLARA: spread of generated clarifying questions, five calls per item. o4-mini: AUROC 0.727 on ambiguous questions and **0.891 on ambiguous instructions**. Four other models: 0.645 to 0.658 and 0.751 to 0.808. For those four, answer-based uncertainty was better on instructions (up to 0.836). [S] — [arXiv 2612.36830](https://arxiv.org/pdf/2612.36830)
- Code generation: if several programs written from one requirement behave differently, treat the requirement as ambiguous and ask. GPT-4 rose from 70.96% to 80.80% solved on MBPP-sanitized with human answers. [A] — [ClarifyGPT, 2023](https://arxiv.org/pdf/2310.10996)

**Fails**
- AUB-Wiki (ICLR 2027): semantic entropy and P(True) on the answers stay **at or below chance** for telling ambiguous questions from controls (AUROC 0.41 to 0.51, one exception at 0.59). Answer entropy falls rather than rises with the number of readings: models "commit to one interpretation". Paraphrasing the question does not help, since it keeps the ambiguity. [S] — [arXiv 2612.24203](https://arxiv.org/pdf/2612.24203)
- Same benchmark, what works: a direct ambiguity probe 0.59 to 0.70; clarification-based methods with a frontier model 0.88 to 0.90. But simply **counting** the generated clarifications also gives 0.90. [S] — [same](https://arxiv.org/pdf/2612.24203)
- AmbiEnt: GPT-4's disambiguations were judged correct 32% of the time, against 90% for those in the dataset. [S] — [Liu et al., 2023](https://arxiv.org/pdf/2304.14399)
- DUST: the best open model of 2024 tells underspecified sentences from specified ones in 74% of pairs (GPT-2: 53%), but shows "little uncertainty" when interpreting them. [S] — [Wildenburg et al., 2024](https://aclanthology.org/2024.findings-acl.572.pdf)
- Ambiguity in financial document questions: frontier models over-report. GPT gave several answers for 100% of the 73 unambiguous questions. Agreement between models: κ = 0.002 to 0.33. "Any single model's flag for ambiguity should not be considered reliable." [S] — [FinNLP 2026](https://aclanthology.org/2026.finnlp-1.37.pdf)

**Does model uncertainty follow human disagreement?**
- Entailment with five annotators per item: predictive entropy correlates "only weakly" with human uncertainty, median ρ = 0.235 (0.147 for image-text entailment). [S] — [arXiv 2611.17954](https://arxiv.org/pdf/2611.17954)
- Trained on the full spread of 100 labels per item (ChaosNLI), a small model's entropy correlates at **r = 0.643** with human disagreement. Trained with plain label smoothing: 0.45 to 0.49. It takes 20 to 50 annotators per item to converge. [A] — [arXiv 2605.29797](https://arxiv.org/pdf/2605.29797)
- LLM judges of text quality: spread of the scores against spread of human ratings is a weak correlation or none. Chain-of-thought narrows the spread and often harms accuracy; the *mean* over the score distribution beats the single most likely score in all settings. [S] — [Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1259.pdf)
- "Does this term cover this case?" (legal interpretation, human survey data): at best moderate fit (highest R² about 0.5 to 0.6), only for some models and wordings. Small changes of the question flip the verdict. [S] — [Purushothama et al., 2026 version](https://arxiv.org/pdf/2510.25356)

**Recovery of a phrase from context**
- SemEval-2022 Task 7, which of several fillers is plausible at a place that editors had clarified: best system 68.9%, human upper bound 79.4%. An additional test, recognising places with more than one plausible filler: 75.2%. [S] — [SemEval-2022 Task 7](https://arxiv.org/pdf/2309.12102)

### Inferences
- [I] For our task the prompt should not ask "is this unclear?". It should ask independent samples "name the concrete thing this refers to: file, command, function, rule, person" and compare the answers, with "the text does not say" as a permitted answer.
- [I] Two cheap controls are needed: the plain count of distinct answers, and the same procedure on other phrases of the same sentence. Without them a good score may only mean that the phrase is abstract.
- [I] Expect AUROC around 0.60 to 0.75. That is a useful input to a trained model, not a finished detector.

### Gaps
- Masked-phrase recovery with and without context as a detector of opaque phrases: nothing found.
- No paper compares LLM interpretation spread with *where readers stopped*. Our 595 cases would be a first test.

## 3. LLMs as simulated readers

### Takeaway
Models are too knowledgeable and too certain. Role prompts ("you are a beginner") change little. Three remedies have evidence: allow "I don't know", use weaker models, and fine-tune on real reader judgements.

### Cited Findings

**Failure: they know too much**
- More than 20 models on item difficulty, Spearman ρ with human difficulty: averages below 0.50; 0.41 for SAT Math, **0.13 for medical knowledge**. GPT-5 (0.34) is worse than GPT-4.1 (0.44). Models agree more with each other than with people. Prompting for a low-ability student does not meaningfully reduce their ability. Averaging over several roles helps some (GPT-5: 0.34 to 0.47). [S] — [Findings of ACL 2026](https://arxiv.org/pdf/2512.18880)
- On SAT Math, 32.2% of items hard for people were trivial for nearly all models. [S] — [same](https://arxiv.org/pdf/2512.18880)
- Simulated readers of science news, distance to human answers (KL, lower is better): plain prompt 4.95; with roles 4.90; with a memory limit 4.61; **with an "I don't know" option 0.38**; with stated probabilities 0.02. Correlation with the human learning gain rises from −0.06 to only 0.27. [S] — [KnowledgeGain, 2026](https://arxiv.org/pdf/2605.31099)
- Selecting articles with this simulator improved readers' accuracy in a second human study. [A] — [same](https://arxiv.org/pdf/2605.31099)
- LLM answer probabilities against item difficulty in reading tests: significant correlations mostly in reading items, "not strong overall". [S] — [BEA 2025](https://arxiv.org/pdf/2506.09796)

**Remedy: weaker models**
- Simulated classrooms on US school mathematics: correlations with real difficulty up to 0.75, 0.76 and 0.82 (grades 4, 8, 12). Models *weaker* in mathematics predicted better than strong ones. [A] — [arXiv 2601.09953](https://arxiv.org/pdf/2601.09953)

**Predicting which terms a reader does not know**
- 11 researchers, 100 abstracts, over 10,000 familiarity ratings. Familiarity varies widely even within one subfield. [A] — [Guo et al., 2024](https://arxiv.org/pdf/2311.09481)
- Same data, F1: GPT-4 with the reader's papers **64.2**; the most similar human annotator 71.9; a small model fine-tuned per reader **77.9**; with 10% of the labels plus the reader's own papers 77.0. Extra profile text in the prompt did not help. [S] — [arXiv 2505.16227](https://arxiv.org/pdf/2505.16227)
- GPT-4 naming jargon for two journalists: median recall 0.68, median precision 0.33. It over-predicts for everyone and never returns an empty list. [S] — [arXiv 2410.12069](https://arxiv.org/pdf/2410.12069)
- Trained span detection works when annotators share guidelines: complex medical terms, RoBERTa-large, F1 80.2 (spans). The same model trained on Wikipedia or news data: about 29. Agreement between annotators: κ = 0.63. [S] — [MedReadMe, 2024](https://arxiv.org/pdf/2405.02144)

**Simulated readers inside writing systems**
- NRLB uses three LLM "readers" who report unknown words, missing background and confusing sentences. People preferred its summaries in 55 to 76% of cases. The authors state that the reader reports "are not grounded in real-world reader data". [S] — [ACL 2026](https://arxiv.org/pdf/2605.28836)

### Inferences
- [I] A term list fits *some* of our cases (about one in six is an abbreviation or product). Ordinary words with open reference, about four in ten, are not a familiarity problem. Jargon models will miss them.
- [I] Our earlier test ("pick the three least clear sentences") forced a choice and had no "nothing is unclear" answer and no knowledge limit. By this evidence, it was the weakest variant.

### Gaps
- No evaluation found where a small or knowledge-limited model, used as a reader, was checked against *places* that people marked as unclear.

## 4. Systems and LLM judges that mark unclear passages

### Takeaway
LLM ratings of a whole text agree fairly well with human readability ratings. Pointing at the right *place* is much harder, and there prompted frontier models are near chance or far below people.

### Cited Findings

**Whole text: acceptable**
- 4,724 excerpts: GPT-4 Turbo r = 0.76 with human readability ratings, GPT-4o mini 0.74. Two random halves of the corpus correlate at 0.63. [S] — [Trott & Rivière, 2024](https://aclanthology.org/2024.tsar-1.13.pdf)
- 60 summaries of scientific papers: best model r = 0.56; Flesch-Kincaid 0.16. [S] — [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1225.pdf)
- Five datasets: LLM judges rank highest, with correlations up to 0.73 (Kendall's τ-b is the paper's measure). [S] — [arXiv 2510.15345](https://arxiv.org/pdf/2510.15345)

**Places: poor**
- "Slop" spans marked by professional editors (150 texts, GPT-5): character precision 0.14 and recall 0.11 in the table, 0.08 and 0.12 in the running text of the same paper. Examples in the prompt barely help. **A fine-tuned Qwen-7B reaches 0.32 and 0.30.** Document-level agreement of LLMs with people: κ ≈ 0. [S] — [Shaib et al., COLM 2026](https://arxiv.org/pdf/2509.19163)
- Problem spans in LLM prose (18 professional writers, 8,035 edits): best prompted model has precision 0.46, agreement among three experts 0.57. Going from 2 to 25 examples does not help. This is the best prompted result I found, and it concerns style more than meaning. [S] — [Chakrabarty et al., 2025](https://arxiv.org/pdf/2409.14509)
- Writing-quality pairs (4,729 judgements): GPT-4o 40.9%, with five examples 54.3%, the best prompted model (o3) 64.3% (chance 50%). **ModernBERT-large, trained on about 1,000 edited paragraphs, 74.3%.** LLM judges prefer AI text over human text. [S] — [Chakrabarty et al., COLM 2025](https://arxiv.org/pdf/2504.07532)
- Paper reviews: for 15% of the papers, human reviewers and meta-reviewer agreed that the writing was unclear. LLM reviews praised the writing of all of them. [S] — [ReviewCritique, 2024](https://aclanthology.org/2024.emnlp-main.292.pdf)
- Panels do not fix it: eight pooled LLMs miss 33 to 47% of the weaknesses that people raised, and their errors are two to four times more correlated than those of people. [A] — [arXiv 2612.05742](https://arxiv.org/pdf/2612.05742)
- Code review: GPT-5.6 Luna raises all issues of the human reviewer in 45.8% of cases, but solves them in 86.0% once they are stated. Finding the place is the hard part. [A] — [FineCR, 2026](https://arxiv.org/pdf/2612.01019)

**"Can the question be answered from the text?"**
- The only automatic metric that predicted comprehension in Guo et al. (section 1) is of this kind. [S] — [Guo et al.](https://arxiv.org/pdf/2505.10409)
- Against: in text simplification, the QA-based metric QAFactEval correlates only weakly with human comprehension scores (0.395 at best). [S] — [Agrawal & Carpuat, TACL 2024](https://arxiv.org/pdf/2312.10126)
- Concept explanations: automatic metrics correlate about 0.2 with human judgement. Half of the reading difficulties came from unfamiliar concepts. [S] — [EMNLP 2024](https://arxiv.org/pdf/2410.20763)

**Readers' own marks**
- Scientists from other fields marked difficult places in computer-science summaries: most often "multi-noun compounds, unexplained abbreviations, and domain-specific terminology". Counts and agreement are not reported. [S] — [arXiv 2607.25630](https://arxiv.org/pdf/2607.25630)

### Inferences
- [I] Our 32% against 33% fits this pattern. Where prompted models were checked against places that people marked, they were near chance (slop), over-reported (jargon, precision 0.33) or stayed below agreement between people (style edits, 0.46 against 0.57).

### Gaps
- No user study found that measures whether authors or readers gain from automatic marks on unclear references in technical documents.

## 5. How far people agree about what is unclear, and the ceiling

### Takeaway
People agree that a text has problems, sometimes on the document or sentence grade, but little on the exact place. A single reviewer comment is therefore a weak label, and no detector can come close to 100% against it.

### Cited Findings

| What people judged | Agreement | Source |
|---|---|---|
| Was this Wikipedia edit a clarification? | Krippendorff α = **0.17** (citations: 0.59) | [Asthana et al. 2021](https://arxiv.org/pdf/2108.02252) [S] |
| Which of two sentences carried "clarification needed"? | crowd right in **61%**; GPT-4 66%; trained DeBERTa 74% | [WikiSQE](https://arxiv.org/pdf/2305.05928) [S] |
| Which was tagged "vague"? | crowd 64.5%; GPT-4 66%; DeBERTa 73.5% | [WikiSQE](https://arxiv.org/pdf/2305.05928) [S] |
| Which words make a reader ask a question? | two spans overlap in 60%, F1 only **0.25** | [INQUISITIVE](https://arxiv.org/pdf/2010.01657) [S] |
| How vague is this sentence, 1 to 5? | 3 of 5 agree for 47%, 4 of 5 for 12.5% | [Lebanoff & Liu 2018](https://aclanthology.org/D18-1387.pdf) [S] |
| Which spans are "slop"? | pairwise span precision 0.64 to 0.80, document label AC1 0.07 to 0.21 (κ -0.12 to 0.11) | [Shaib et al.](https://arxiv.org/pdf/2509.19163) [S] |
| How much does this question matter to the reader? | α = 0.63 to 0.75 (trained annotators) | [QSalience](https://arxiv.org/pdf/2404.10917) [S] |
| How readable is this medical sentence? | α = 0.74; complex spans κ = 0.63 | [MedReadMe](https://arxiv.org/pdf/2405.02144) [S] |

- INQUISITIVE, predicting the marked span (token precision): chance 0.118, **one person against another 0.265**, trained model 0.309, one person against four others pooled 0.391. The trained model equals a second person. 12.6% of a labelled sample of these questions ask what a term means. [S] — [Ko et al., 2020](https://arxiv.org/pdf/2010.01657)

### Inferences
- [I] **Rough ceiling for our test.** A second reader beats chance by a factor of about 2.2 and four pooled readers by 3.3 (INQUISITIVE). Chance in our "three sentences" test is 18%, so about 40 to 60% would be the level of other people. The units differ (words in a sentence, sentences in a document), so this is an orientation only.
- [I] The bar is not 32% against 18%, since any commented line attracts attention. It is the gap to *other* comments.
- [I] **Our test was too small.** At a base rate of 33%, 60 against 60 documents has 80% power only for differences of 24 points or more. (The 17 points in our own results file is the smallest difference that would reach significance, not one we would reliably find.) All 595 cases against 1,785 controls would show 6 points. If a method gained 10 points, the old test would most likely have missed it.
- [I] Two to five more readers on 100 to 150 of our documents would give our own ceiling. That is the most useful single measurement to buy.
- Agreement rises with trained annotators and a narrow question ("does the text say what X refers to?") instead of "is this unclear?". [I, from the table]

### Gaps
- No agreement study found for unclear phrases in software documentation.
- None of these sources reports a formal ceiling for detection of unclear places. The UnImplicit organisers say it is unknown.

## 6. Training from positive-only, noisy labels

### Takeaway
Pairs "before and after a clarification" and comparisons inside one document are the best-supported training signal. About 1,000 to 2,000 judged examples were enough for small models to beat prompted frontier models. Scores on balanced sets overstate practical precision.

### Cited Findings

**The same task, already tried**

| Data and label | Model | Result | Source |
|---|---|---|---|
| Wikipedia tag "clarification needed", 138,739 sentences, random unlabelled sentences as negatives | DeBERTa-v3-base | F1 74.8 (balanced) | [WikiSQE](https://arxiv.org/pdf/2305.05928) [S] |
| Wikipedia clarifying edits, negatives from best-rated articles | recurrent network | F1 0.75, AUROC 0.83 | [Asthana et al.](https://arxiv.org/pdf/2108.02252) [S] |
| wikiHow sentences later revised (any reason) or never | BERT-base | precision 70.9, recall 66.1, F1 68.4 | [Bhat et al. 2020](https://aclanthology.org/2020.emnlp-main.675.pdf) [S] |
| wikiHow sentences that needed clarification, **paired with negatives of similar grammar** | transformers | 68.8%; outside the domain **59.1%**, below plain logistic regression (61.4%) | [UnImplicit 2021](https://aclanthology.org/2021.unimplicit-1.4.pdf) [S] |
| Debate claims later revised (any reason) or final | DeBERTa with parent claim | 68.6% (67.1% without context) | [Skitalinskaya & Wachsmuth 2023](https://arxiv.org/pdf/2305.16799) [S] |
| The same, four classes at natural frequency (18% clarification) | DeBERTa | **F1 15.3 for clarification** | [same](https://arxiv.org/pdf/2305.16799) [S] |
| Two versions of one claim, which is better | SBERT | 76 to 78%; seeing one version only: 58 to 60% | [Skitalinskaya et al. 2021](https://arxiv.org/pdf/2101.10250) [S] |

- In UnImplicit the best system found over 90% of unclear pronouns and of vague "do", but was near chance (53.6 to 56%) where a modifier was missing. [S] — [UnImplicit](https://aclanthology.org/2021.unimplicit-1.4.pdf)
- A clean small sample works: 11,462 claims with a long revision distance trained a model almost as good as the full set (65.6 against 65.8%). [S] — [Skitalinskaya & Wachsmuth](https://arxiv.org/pdf/2305.16799)
- Ranking loss against classification: +7.2 points on wikiHow, −2.3 points on Wikipedia edits (older recurrent model). [S] — [Bhat et al.](https://aclanthology.org/2020.emnlp-main.675.pdf)

**Small trained models against prompted large ones**
- Importance of a reader's question, trained on 1,228 questions, agreement with people (α): Mistral-7B **0.615**, TinyLlama-1.1B 0.496, GPT-4 few-shot 0.358, GPT-4 zero-shot −0.141. [S] — [QSalience](https://arxiv.org/pdf/2404.10917)
- Same pattern: writing quality (74.3 against 64.3%), jargon per reader (77.9 against 64.2), slop spans (0.32 against 0.14 precision), "clarification needed" (74 against 66%). Sources in sections 3 to 5.
- Sentence memorability: prompted models uncorrelated with people; fine-tuned R² 0.45 to 0.49. Reading times gain far less (0.15 to 0.21 on Natural Stories). [S] — [arXiv 2603.12105](https://arxiv.org/pdf/2603.12105)
- Against: on length-matched *creative* writing, classifier-type reward models reach 52.7%, prompted judges 53.9%, and reasoning reward models 81.8%. Explanations may matter for subjective quality. [A] — [WritingPreferenceBench](https://arxiv.org/pdf/2510.14616)

**Positive-unlabelled learning**
- Names from dictionaries, CoNLL English F1: dictionary alone 44.9, unbiased PU loss 72.3, bounded and non-negative variants 79.2 to 80.7, with iterative extension of the dictionary **82.9**, full supervision 90.0. [S] — [Peng et al., 2019](https://aclanthology.org/P19-1231.pdf)
- Product descriptions: PU 68.95, with grammar-based labels and relabelling 72.02. [S] — [ECNLP 2020](https://aclanthology.org/2020.ecnlp-1.1.pdf)
- When annotations are missing, sampling only some unlabelled spans as negatives helps, especially uncertain ones with a low chance of being unmarked positives. [A] — [Li et al., ACL 2022](https://aclanthology.org/2022.acl-long.497.pdf)
- Contrastive PU loss (unlabelled items weighted by the assumed share of positives) improves over contrastive baselines, in vision and text. [A] — [puNCE](https://arxiv.org/pdf/2206.01206)

**Learning from review comments**
- Keep only comments that led to a fix: an LLM filter identifies them with precision 88.9 and recall 80.4. Fine-tuning on the kept part, less than half of the data, beats the full set in finding and describing issues. Adding the rejected comments as negative feedback helps slightly more. [S] — [Desiview, 2024](https://arxiv.org/pdf/2412.20340)
- LLM cleaning of review comments (precision 66 to 85%) made generated comments 12.4 to 13.0% more similar to valid human ones. [A] — [arXiv 2502.02757](https://arxiv.org/pdf/2502.02757)

**Distilling a large model**
- Training a small model on the large model's *reasons* as a second task: a 770M T5 beats prompted PaLM 540B with 80% of the data of one benchmark. [A] — [Hsieh et al., 2023](https://arxiv.org/pdf/2305.02301)
- Adding generated reasons to the training input raised Llama-70B on writing quality from 57.6 to 70.2%; asking it to write reasons gave 67.3%. The encoder without reasons was better still (74.3%). [S] — [Chakrabarty et al., COLM 2025](https://arxiv.org/pdf/2504.07532)

**Data available now**
- WikiSQE splits are on Hugging Face under CC BY-SA 4.0: [ando55/WikiSQE_experiment](https://huggingface.co/datasets/ando55/WikiSQE_experiment) (I read the card and the metadata, not the data).
- INQUISITIVE is listed there as [UT-CompLing/inquisitive_qg](https://huggingface.co/datasets/UT-CompLing/inquisitive_qg) (seen in a search of the site, not opened).

### Inferences
- [I] **Base rate decides usefulness.** Precision and recall of 0.75 on a balanced set mean 25% false alarms. If 1 in 20 sentences is opaque, only about 14% of marks would be right. So report precision among the top few marks per document, not F1 on a balanced set.
- [I] **Distilling the direct judgement is a poor bet**: on our cases the large model showed no gap over control lines (32 against 33%, in a test too small to exclude a gain of about 20 points), and a small copy would inherit that. Distil the *answers to "what does this refer to?"* and their disagreement, and let human labels decide what counts.
- [I] **Recipe with the best support:**
  1. Candidate phrases: all noun phrases and a few verbs per document.
  2. Inputs from models: sampled referents and their spread, share of "the text does not say", the count of distinct answers, and the surprisal gap between a small and a large model.
  3. First training stage on public data: Wikipedia tags and clarifying edits, wikiHow clarifications, INQUISITIVE spans. Negatives from the *same* document, otherwise the model learns topic and style.
  4. Second stage on our 595 cases and, if they can be mined, the text before and after the author's reply to such a comment. Ranking loss within the document. Unmarked sentences count as unlabelled, not as clear.
  5. Model: an encoder of ModernBERT-large size; a 7B model as comparison.
  6. Test: split by repository, so that no case used in step 4 is also a test case. Compare with "other comments" and with a second human reader.
- [I] Realistic aim: 65 to 75% in pairwise ranking inside a document, and a top-three hit rate of 40 to 50% against 33% for control lines. If step 2 alone shows no gap on all 595 cases, training on it will not rescue it.

### Gaps
- Nothing found that trains on positive-only *reader confusion* spans. The PU gains are from names and products, where the class is far better defined.
- WikiSQE and Asthana et al. use negatives from other articles. How much of their 0.75 is topic or style is not reported. The drop to 59% outside the domain in UnImplicit suggests: a lot.

## Blocked sources

Tried once and refused:

| Host | What I needed | Why it matters |
|---|---|---|
| `par.nsf.gov` | Studies on students marking confusing passages in course texts, e.g. [10193681](https://par.nsf.gov/servlets/purl/10193681) | The closest known data on *places where readers were confused*; would give agreement and detection numbers |
| `www.nature.com` | OneStop dataset paper (Scientific Data) | Comprehension accuracy for original against simplified texts |
| `www.pnas.org` | Shain et al. 2024 on predictability and reading time | Standard effect size for surprisal |
| `github.com`, repositories `ken-ando/WikiSQE`, `wjko2/INQUISITIVE`, `acidAnn/claire`, `ritikamangla/QSalience` (403) | Code and data of the papers | The answer says each repository must be added to the session (`add_repo`). I did not do that. All four addresses come from the papers. The wikiHow clarification data matters most |

The proxy also reported refusals for hosts that I did not request myself: `cas-server.xethub.hf.co` (by its name, large files of Hugging Face, so dataset or model downloads may need it), `journals.plos.org`, `iris.cnr.it`, `felipeebert.github.io` and `export.arxiv.org`.

Not tried: `www.sciencedirect.com` (Huang et al. 2024, size of garden-path effects) and `direct.mit.edu` (Open Mind, TACL).
