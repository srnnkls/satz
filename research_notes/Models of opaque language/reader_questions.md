# Questions readers ask while reading, and detection of clarification needs

Status of every claim is tagged:

- **[read]** I read it in the paper's full text or in the repository.
- **[measured]** I computed it on 2027-01-02 from the released data file. The method is stated.
- **[snippet]** I saw it only in a search result.

"Span" means the words a reader highlighted. "Two-agree" means the share of tokens marked by at least one annotator that a second annotator also marked.

## What is the ceiling, and what works, across all five areas?

### Takeaway
Readers who mark unclear spans independently rarely mark the same ones: 11–27% two-agree for "unclear reference", 8% exact span match for free questions. The same readers accept about 80% of each other's marks when shown them. Two things work repeatedly: narrow, named types of gap instead of one "unclear" class, and fine-tuning on in-domain labels instead of one zero-shot prompt.

### Cited Findings

**How far humans agree when they mark freely**

| Dataset | What was marked | Agreement | Source |
|---|---|---|---|
| INQUISITIVE | span that triggered a question (news) | one reader vs another: exact match 0.075, token precision 0.265. Pairwise span F1 0.25. Of highlighted tokens, 80% were chosen by one annotator only, 17% by two | [Ko 2020, Table 7, §4.3](https://aclanthology.org/2020.emnlp-main.530.pdf) [read] |
| SNaC, RefE (unclear reference) | spans in LLM-written book summaries | expert α 0.25, crowd α 0.10; two-agree 27% / 11% | [Goyal 2022, Table 5](https://arxiv.org/pdf/2205.09641) [read] |
| SNaC, CharE (new character not introduced) | same texts | expert α 0.91, crowd α 0.69; two-agree 86% / 67% | same table [read] |
| MedReadMe | complex spans, trained annotators, medical | token κ 0.631 before adjudication | [Jiang & Xu 2024](https://arxiv.org/pdf/2405.02144) [read] |
| StackExchange clarification questions | single "best" question among 10 | κ 0.15. One expert's "best" is at least "valid" for the other: 0.87 | [Rao & Daumé 2018, §4.2](https://aclanthology.org/P18-1255.pdf) [read] |
| Decontextualization | needs an edit / is fine / infeasible | Fleiss κ 0.51 experts, 0.30 crowd. Only about 32.5% of single edits were matched by another annotator | [Choi 2021](https://arxiv.org/pdf/2102.05169) [read] |

**How far humans agree when they judge a mark or question shown to them**

- BooookScore: readers accepted 79.7% of other readers' confusing spans and 78.2% of GPT-4's — [Chang 2024, §3–4](https://arxiv.org/pdf/2310.00785) [read].
- QSalience: trained linguists rating how much an answer would help: Krippendorff's α 0.63–0.75 — [Wu 2024](https://aclanthology.org/2024.emnlp-main.1114.pdf) [read].

**Same texts, both protocols: BooookScore re-analysed** [measured]

The repository holds the span marks of one human per summary and GPT-4's sentence marks for the same GPT-4-written summaries ([files](https://github.com/lilakk/BooookScore/tree/main/annotations)). I split summaries into sentences and matched marks by text.

| | Incremental (92 summaries, 4,367 sentences) | Hierarchical (84 summaries, 2,926 sentences) |
|---|---|---|
| sentences the human marked | 24.6% | 14.3% |
| sentences GPT-4 marked | 19.6% | 11.1% |
| human marked it, given GPT-4 marked it | 35.1% | 25.0% |
| human marked it, given GPT-4 did not | 22.1% | 13.0% |
| Cohen's κ | 0.12 | 0.11 |
| lift over within-document chance | 1.27 (z 6.3) | 1.82 (z 6.8) |
| lift, also matched on sentence length and position | 1.16 (z 5.3) | 1.17 (z 3.1) |

- So for the incremental summaries GPT-4's marks score 35% against one reader and 78% when readers check them (35% counts sentences, 78% counts marks, "partially agree" included).
- Limit: each summary has one human reader, so these files cannot show how often a second human would match the first. κ 0.12 is not a human–human ceiling.
- Strict "Agree" only, without "Partially agree": human marks 65% (499/768), GPT-4 marks 54% (359/669) [measured].

**Narrow types are detectable; a catch-all "unclear" class is not**

| Dataset (metric) | Narrow type | Catch-all or subtle type | Source |
|---|---|---|---|
| WikiSQE (F1, balanced) | Who? 88.7, When? 87.4, Which? 86.0 | Clarification needed 74.8, Vague 74.1 | [Ando 2024, Table 6](https://arxiv.org/pdf/2305.05928) [read] |
| UnImplicit (accuracy per type, balanced) | pronouns 92.7, "do" verbs 95.1, missing complements 81.7 | missing modifiers 53.6, quantifiers/modals 54.2 | [Roth & Anthonio 2021, Table 5](https://aclanthology.org/2021.unimplicit-1.4.pdf) [read] |
| SNaC (F1, fine-tuned T5-large) | CharE 0.80 (human 0.79) | RefE 0.21 (human 0.22) | [Table 6](https://arxiv.org/pdf/2205.09641) [read] |
| ClaimRev, 4 classes, natural mix (F1) | typo 47.0 | needs clarification 15.3, below the random baseline of 20.8 | [Skitalinskaya 2023, Table 8](https://arxiv.org/pdf/2305.16799) [read] |

**Fine-tuned small models beat prompted large ones**

| Task | Fine-tuned | Prompted | Source |
|---|---|---|---|
| Question salience (Spearman) | Mistral-7B 0.623, Flan-T5-base 0.542 | GPT-4 zero-shot 0.229, best few-shot 0.417 | [Wu 2024, Table 6](https://aclanthology.org/2024.emnlp-main.1114.pdf) [read] |
| "Clarification needed" (accuracy) | DeBERTa 74.0 | GPT-4 4-shot 66.0 | [Ando 2024, Table 7](https://arxiv.org/pdf/2305.05928) [read] |
| "Which?" (accuracy) | DeBERTa 85.7 | GPT-4 4-shot 62.0 | same table [read] |
| Term unfamiliar to this reader (F1) | LoRA, per reader 77.9 | GPT-4 64.2 (precision 47.6, recall 98.7) | [arXiv 2505.16227, Table 1](https://arxiv.org/pdf/2505.16227) [read] |

**Transfer across domains is poor**

- UnImplicit, wikiHow to board-game manuals: best system 68.8% → 59.1%, below bag-of-words logistic regression at 61.4%. The out-of-domain set has only 44 sentences — [Table 4](https://aclanthology.org/2021.unimplicit-1.4.pdf) [read].
- Complex-span models trained on general text reach entity F1 28.7–29.0 on medical text, against 80.2 when trained in domain — [MedReadMe, Table 9](https://arxiv.org/pdf/2405.02144) [read].
- Term familiarity for an unseen reader: F1 64.7, against 77.9 with that reader's own labels — [arXiv 2505.16227](https://arxiv.org/pdf/2505.16227) [read].

### Inferences
- The project's result for one LLM reading (near chance against one reviewer's questions) fits this literature. Single-reader labels score a model far below its checked precision. Silence from one reviewer is not evidence of clarity.
- The 78–80% acceptance figure is not a clean ceiling. The validators were the same four annotators, they saw a leading question, and no random spans were mixed in as a control. A yes-bias cannot be excluded.
- "Mentioned as known, never introduced" is the definition humans agree on (CharE α 0.91). "Confusing" is not. "The gate" and "internal design contract" can be restated as the first kind.
- A realistic target against one fresh reader is a lift of about 1.2–1.8 over matched controls. A realistic target for checked precision is 65–80%. F1 near 0.8 is plausible only for narrow types with in-domain training.
- Evaluation should pool marks from several readers and systems, mix in matched random spans, and ask blind readers to judge each one.

### Gaps
- I found no dataset in which several readers independently mark unclear spans in READMEs, design documents or other LLM-written technical prose.
- I found no study that reports both free-marking agreement and controlled validation with decoys.

## Which datasets hold reader questions (inquisitive questions, Questions Under Discussion), and how well are spans and salience predicted?

### Takeaway
INQUISITIVE is the only large set of free reader questions with trigger spans; span prediction there matches a second human, but both are low. Salience of a given question is learnable (Spearman 0.62 after fine-tuning). Questions of the form "what does X mean?" are only about 3% of reader questions in news.

### Cited Findings

**INQUISITIVE (Ko et al. 2020)**
- About 19K questions on the first five sentences of 1,500 news articles; average span 3.2 tokens — [paper](https://aclanthology.org/2020.emnlp-main.530.pdf) [read].
- Span prediction, exact / token precision: model 0.121 / 0.309, random 0.002 / 0.118, one human 0.075 / 0.265, four pooled humans 0.115 / 0.391 — Table 7 [read].
- Manual sample of 120 questions: why 38.7%, elaboration 21.6%, definition 12.6%, instantiation ("which ones?") 8.1% [read].
- From [questions.txt](https://github.com/wjko2/INQUISITIVE) (19,816 rows, 7,099 sentences) [measured]:
  - Explicit meaning questions ("what does X mean", "what is 'X'", "refer to", "stand for"; regex, some false hits): 591, or 3.0%. "Which / who is / what kind": 1,981, or 10.0%.
  - Two questions on the same sentence have overlapping spans 30% of the time, against 20% for random placement. Exact match 8%.
  - When both are meaning questions: overlap 58%, exact 35%. Only 52 such pairs, so treat this as a hint.
  - If one reader asks a meaning question, another question on that sentence is also one 7.7% of the time, against a 3.0% base rate.
- Many of the meaning questions are about rare words or idioms ("rapprochement", "red tape"), not coined project terms [measured, from a sample of 25].

**QSalience (Wu et al. 2024)**
- 1,766 (context, question) pairs, mostly LLM-generated questions, salience 1–5, with written rationales. MAE 0.579 and α 0.615 for the best model; GPT-4 zero-shot α −0.141 — [paper](https://aclanthology.org/2024.emnlp-main.1114.pdf) [read].
- Salience correlates with the question being answered later in the text: ρ 0.65 [read].
- Score 5 includes "it clarifies a concept introduced in the anchor sentence", so the scale covers this project's need [read].

**Others**
- DCQA: 22,394 questions over 606 articles. Questions by two people for the same answer sentence: 41.8% highly similar, 40.7% different in meaning. When near-identical, they name the same anchor sentence 69.8% of the time — [Ko 2022](https://aclanthology.org/2022.emnlp-main.806.pdf) [read].
- QUDeval: 2,190 judged questions; α 0.48–0.56. Best automatic judge against human pairwise F1: answer compatibility 0.60 vs 0.61, givenness 0.37 vs 0.60, relevance 0.57 vs 0.60. Judging whether a question brings in something the reader does not yet know is the weak point — [Wu 2023, Tables 2, 4, 5](https://aclanthology.org/2023.emnlp-main.325.pdf) [read].
- TED-Q: questions evoked at 460 points in TED talks by 111 participants; agreement on relatedness AC2 0.46. "Where/who" questions are often clarification questions and appear to be among the least answered later; the authors note low statistical power for these classes — [Westera 2020](https://aclanthology.org/2020.lrec-1.141.pdf) [read].
- ElabQUD: 2,878 questions for 1,299 elaborations. Given the elaboration, annotators agree well: anchor κ 0.61, target overlap 62.4%. 34% of the questions ask for a concept definition — [Wu 2023](https://arxiv.org/pdf/2305.10387) [read].
- Dialogue, 2026: 7,124 generated questions; salience α 0.55, answerability α 0.65; salience–answerability correlation clearly weaker than in written text — [arXiv 2609.31130](https://arxiv.org/pdf/2609.31130) [read].
- MQUD, 2026: 1,250 questions on figures in 56 papers, judged by the papers' authors; fine-tuning raised the share of salient questions from 56.7% to 62.2% — [arXiv 2604.23733](https://arxiv.org/pdf/2604.23733) [read in part].
- LinkNav, 2026: an LLM generates questions per segment and looks for the answer elsewhere in the paper. As motivation the authors show that reviewers ask about things the text already answers: of 261 PeerQA questions answered in the final paper, 52.1% were already answered in the submitted version — [ACL 2026 demo](https://aclanthology.org/2026.acl-demo.45.pdf) [read in part].

### Inferences
- Span location is the weak link, judging a given question is the strong one. That favours a two-step design: propose candidate expressions, then score "would a reader need this answered?" with a trained model.
- The QSalience result is the closest published analogue to the project's failed single LLM reading. Zero-shot GPT-4 also failed there, and about 1,800 labelled pairs were enough to fix it.
- Whether the document itself answers the question is a second, checkable signal. Clarification questions are the ones authors tend not to answer.

### Gaps
- All the free reader questions are on news or talks. None are on technical documentation.
- INQUISITIVE has no worker ID, so per-reader habits cannot be modelled.

## Which work on underspecified text predicts where clarification is needed, and how well?

### Takeaway
Sentence-level detection on balanced data reaches 67–75% accuracy and collapses at natural rates. Token-level detection of clarity edits reaches F1 about 34 on mixed real revisions. Plausible fillers for a known gap are much easier (68.9%, human bound 79.4%).

### Cited Findings

**wikiHow revisions**
- Bhat 2020: will this sentence be revised? BERT F1 68.4, Naive Bayes 64.0; recall on lexically vague modifiers 56.7% (93/164) — [paper](https://aclanthology.org/2020.emnlp-main.675.pdf) [read].
- UnImplicit 2021: 45,908 sentences; best 68.8%, logistic regression 62.4%, chance 50%. The authors say a realistic upper bound was not studied — [report](https://aclanthology.org/2021.unimplicit-1.4.pdf) [read].
- Debnath & Roth: telling the vague from the clarified version of the *same* instruction: 78.4% — [arXiv 2309.12107](https://arxiv.org/pdf/2309.12107) [read]. This is a pair comparison, not detection.
- SemEval-2022 Task 7: the place of the gap is given and systems rate fillers. Best 68.9%, human bound 79.4%, majority 39% — [paper](https://aclanthology.org/2022.semeval-1.146.pdf) [read].
- Its data, CLAIRE, covers bare noun compounds ("gloves" → "garden gloves"), metonymy, implicit references and fused heads. The best SemEval system tells with 75.2% accuracy whether a context has two or more plausible clarifications, per the SemEval report. In CLAIRE's own check, 159 development sentences had several plausible clarifications, 2.4 on average — [Anthonio 2022, Table 4](https://aclanthology.org/2022.lrec-1.354.pdf) [read].

**Wikipedia clean-up tags (WikiSQE)**
- 3.4M sentences with 153 tags, including Clarification needed (138,739), Which? (23,387), Vague (13,373), Jargon (636) — [paper](https://arxiv.org/pdf/2305.05928) [read].
- "Clarification needed": DeBERTa 74.0%, non-expert humans 61.0% when choosing between a tagged and an untagged sentence (chance 50%) [read].
- Negatives are random untagged sentences and the test is balanced. The authors name this as a limitation [read].
- The `vague` test file has only `text` and `label`; the position of the tag is lost [measured].
- Current Wikipedia keeps it: a wikitext search finds about 12,950 articles with `{{Clarify|…reason=` and about 940 with `text=`, which marks the exact words — [search API](https://en.wikipedia.org/w/index.php?search=insource%3A%2F%5C%7B%5C%7B%5BCc%5Dlarify%5C%7C%5B%5E%7D%5D*reason%2F) [measured; regex searches can return partial counts]. Example reason, article "Linux": "Some IBM mainframes run Linux; does this mean…".

**Text revision for clarity**
- IteraTeR: clarity edits, agreement over all intents κ 0.50 after a second round; 1,023 of 1,601 clarity labels had no consensus. Classifying an edit *once it is known*: clarity F1 0.69 — [Du 2022](https://aclanthology.org/2022.acl-long.250.pdf) [read].
- DELIteraTeR predicts where to edit, per token: clarity F1 34.1 at best on IteraTeR, 49.9 on the task-specific test, fluency 67.4 — [Kim 2022, Table 4](https://arxiv.org/pdf/2212.01350) [read].
- CoEdIT performs edits on instruction and does not say where they are needed — [Raheja 2023](https://arxiv.org/pdf/2305.09857) [abstract level].

**Clarification questions**
- Trienes & Balog 2019 label a StackExchange post unclear if someone asked for clarification. AUC about 0.72 on Stack Overflow; F1 0.794, against 0.787 for always answering "unclear" — [paper](https://arxiv.org/pdf/1901.06168) [read].
- ClariQ has only 187 human clarification-need labels for training. On AmbigNQ, prompted LLMs reach weighted F1 24.6–54.3 — [Zef-CNP, Table 2](https://arxiv.org/pdf/2503.00179) [read].
- CLAMBER: ChatGPT 54.3% accuracy at spotting ambiguous queries — [Zhang 2024](https://arxiv.org/pdf/2405.12063) [read].
- DUST: with paired prompts, Mistral recognises underspecified sentences at 0.74, Llama 2 at 0.65, and referential ambiguity stays very low — [Wildenburg 2024](https://arxiv.org/pdf/2402.12486) [read].

### Inferences
- Revision history is a noisy label for "unclear": it records what an editor happened to fix.
- Balanced-set scores must not be quoted as expected precision. With 2% true spans, a detector with 75% recall and 25% false alarms has about 6% precision.
- Wikipedia `{{Clarify|text=…|reason=…}}` is the best free, large source of "span plus question" outside code review. It includes computing articles. Related tags (Which?, Vague, Jargon, Definition needed) extend it.

### Gaps
- ArgRewrite was not read at source.
- I found no published work that trains on the span and reason parameters of Wikipedia's clarify tag.

## How does decontextualization work detect what an outside reader is missing, and how accurately?

### Takeaway
It mostly rewrites and does not output a detector. Where the steps were separated, asking the right question was a major source of error. About two thirds of Wikipedia sentences need some edit to stand alone, so "not standalone" alone is far too broad a criterion.

### Cited Findings
- Choi 2021: 15,180 Wikipedia sentences plus 100 expert ones. 60–68% need an edit, 20–31% stand alone, 9–12% cannot be fixed — [Table 3](https://arxiv.org/pdf/2102.05169) [read].
- Most edits replace a pronoun or definite noun phrase (40.5%), add a bridging modifier (13%) or complete a name or acronym (11.5%) [read].
- T5-11B adds the right words at SARI-add F1 43 (precision 69, recall 31); humans reach 56. Experts judged 67.5% of model outputs and 78.5% of human outputs sufficient [read].
- Newman 2023 (QaDecontext), scientific snippets: 289 snippets, 487 reader questions. Questions split into definitions (31%), coreference (37–44%) and wanting more context (25–32%) — [paper, Table 6](https://arxiv.org/pdf/2305.14772) [read].
- Replacing the LLM's questions with human questions raised SARI-add by 48–73%; replacing its answers raised it by 67–92%. Two co-authors found 38% of pipeline outputs convincing, 33% end to end (not significant, p = 0.57), and only 42% of the human-written references. They agreed on 70% of items [read].
- LLM questions failed in two ways: asking what the text already says, and depending on the reader's background ("What is ROUGE score?") [read].
- The question-first pipeline did not help on Wikipedia (about 1 point worse) [read].
- Molecular Facts: names the ambiguity first, then adds the minimum. On 25 checked claims, 52% were minimal and unambiguous, against 16% and 24% for two baselines. Detection of ambiguity itself was not scored — [Gunjal & Durrett 2024](https://arxiv.org/pdf/2406.20079) [read].
- Claimify 2025: an LLM prompt that lists missing context was valid in 76 of 80 reviewed outputs (95%). It labelled 5.4% of sentences "cannot be disambiguated" — [Metropolitansky & Larson](https://arxiv.org/pdf/2502.10855) [read]. This is a check of outputs by the authors, not recall.
- DnDScore studies added context in fact checking and reports no detector — [arXiv 2412.13175](https://arxiv.org/pdf/2412.13175) [skimmed].

### Inferences
- For technical prose the useful test is narrower than "stands alone": the referent cannot be found *anywhere in the document*. That needs the whole document and a lookup step.
- "Define / coreference / more context" is a ready label set with observed proportions in technical text. Only the first two fit "cannot tell what is meant".

### Gaps
- No decontextualization paper I read reports precision and recall for "which expression needs context".
- I did not find a download link for the 289 annotated scientific snippets in the repository.

## What does work on explicitation, elaboration and background knowledge show about detection?

### Takeaway
Writers add explanations rarely, and nobody predicts the place well from context alone. Knowledge gaps are personal: readers from one field disagree on most terms.

### Cited Findings
- Explicitation in translation (Han 2023): final explicitations are 0.2–0.4% of sentence pairs. Annotator κ 0.66–0.74. Of the annotated rule-based candidates, 116/460 French, 67/244 Polish and 44/220 Spanish were real (20–27%, my division) — [paper, Table 1](https://arxiv.org/pdf/2312.01308) [read].
- The rule asks whether an entity is tied to the source culture and little known elsewhere, using Wikidata links and Wikipedia page statistics [read].
- Elaborative simplification (Srikanth & Li 2021): 1,299 elaborations; 32% of candidate sentences were real. Predicting how context-specific an elaboration must be, *from context alone*, was "particularly difficult"; with the elaboration, accuracy 56.8% over three classes — [paper](https://arxiv.org/pdf/2010.10035) [read].
- Jargon familiarity (Guo 2024): 956 terms, 11 computer scientists, 10,571 ratings. All agree on only 19% of terms; 15% split evenly — [paper](https://arxiv.org/pdf/2311.09481) [read].
- MedReadMe: complex-span detection F1 86.8 per token and 80.2 per entity, in domain, 4,520 sentences — [paper](https://arxiv.org/pdf/2405.02144) [read].

### Inferences
- MedReadMe shows that span marking can work when the target is defined by a taxonomy and annotators are trained. Its target is hard vocabulary, not vague reference.
- External familiarity (is this phrase known outside the document?) separates standard terms from coined ones. It is a feature, not a detector: candidate precision was 20–27%.

### Gaps
- No dataset combines "phrase unknown outside the document" with "never explained inside it".

## What is known about confusion in peer review, code review and documentation?

### Takeaway
Reviewers' comments are a proven label source, but published classifiers mostly find confusion *in the comment*, not the text that caused it. One peer-review study ranks the paragraphs reviewers will refer to and clearly beats chance.

### Cited Findings

**Code review**
- Ebert 2017: 800 Android comments; Fleiss κ 0.59 general, 0.49 inline. Best precision 0.875 / 0.615 with very low recall; best recall 0.944 / 0.988 with precision near the base rate; balanced 0.696 / 0.542 and 0.434 / 0.583 — [ICSME 2017 paper](https://aserebre.win.tue.nl/ICSME2017Felipe.pdf) [snippet].
- The released gold file has 72 confusion comments of 396 general and 84 of 396 inline (18% and 21%) — [spgroup/confusion](https://github.com/spgroup/confusion) [measured].
- Most frequent coded reason for confusion: missing rationale (66 of 507 coded cards), then non-functional aspects of the solution (49) and unfamiliar existing code (47). Lack of documentation: 29 — [dataset](https://github.com/felipeebert/confusion-code-reviews) [measured].
- Of 492 labelled intents of review questions, 24 (5%) are "request for clarification"; 163 are suggestions — same repository [measured].

**Peer review**
- NLPEER turns "line 123" references in reviews into labels for paper paragraphs: 229 ARR papers with 743 passages, 87 ACL-17 papers with 308. SciBERT MRR 0.41 on ACL-17 and 0.34 on ARR, reported as 0.23 above random. At k = 3 about half of the passages are found, with precision about 21% — [Dycke 2023, §5.4](https://arxiv.org/pdf/2211.06651) [read].
- PeerQA: 579 question–answer pairs from 208 papers, questions taken from reviews. The reader question is given, the passage that triggered it is not — [paper](https://arxiv.org/pdf/2502.13668) [read].
- I found no dataset that pairs manuscript spans with "this is unclear" comments [one targeted search, so weak evidence of absence].

**Documentation**
- Five API documentation smells on 1,000 Java method descriptions: BERT F1 lazy 0.97, bloated 0.93, tangled 0.83, excess structure 0.76, fragmented 0.75. Rules already reach 0.95 on lazy and 0.90 on bloated — [Khan 2021](https://arxiv.org/pdf/2102.08486) [read].
- "Lazy" means the text says no more than the method name; "tangled" means hard to follow. No smell covers opaque terms [read].
- I found no classifier for unclear passages in READMEs or design documents [one targeted search, so weak evidence of absence].

**Learner forums**
- Stanford MOOCPosts: 29,604 posts with confusion rated 1–7, on request only — [snippet](https://escholarship.org/uc/item/90067717). It measures confusion in the post.

### Inferences
- The project's 595 "what does X mean?" cases are the same kind of label as NLPEER's links, and sharper. I found nothing larger that is public for technical prose.
- Ranking within a document, scored by recall and precision at k, suits single-reader labels better than classification with fixed negatives.
- Missing rationale outranks unclear wording as a cause of confusion in code review. A model of opaque expressions covers a minority of reader trouble.

### Gaps
- The Ebert papers were not read in full text.
- Agreement between reviewers on *which passage* is unclear is not reported anywhere I looked.

## Which datasets can be downloaded, and under which licence?

### Takeaway
Most useful and reachable now: INQUISITIVE questions, QSalience, WikiSQE, CLAIRE, UnImplicit, BooookScore. Several have no stated licence, which matters if a trained model ships with a product.

### Cited Findings
I checked the file listing of each repository on 2027-01-02.

| Dataset | Size and labels | Location checked | Licence |
|---|---|---|---|
| INQUISITIVE | 19,816 questions with sentence and span; full articles by e-mail only | [github.com/wjko2/INQUISITIVE](https://github.com/wjko2/INQUISITIVE) `questions.txt`, 4.8 MB | none stated; "unknown" on [HF](https://huggingface.co/datasets/UT-CompLing/inquisitive_qg) |
| QSalience | 1,766 pairs, rationales, splits | [github.com/ritikamangla/QSalience](https://github.com/ritikamangla/QSalience) `data/salience/salience.csv` | repo MIT; paper says annotations CC-BY |
| DCQA | 22,394 questions | [github.com/wjko2/DCQA-…](https://github.com/wjko2/DCQA-Discourse-Comprehension-by-Question-Answering) `train.json` etc. | CC BY-SA 4.0 (datasheet); Newsela texts excluded |
| QUDeval | 2,190 judged questions | [github.com/lingchensanwen/QUDeval](https://github.com/lingchensanwen/QUDeval) `data/data-collection.csv` | MIT; articles on utexas.box.com |
| TED-Q | evoked questions, highlights | [github.com/amore-upf/ted-q](https://github.com/amore-upf/ted-q), [LeidenNLP/ted-qdb](https://github.com/LeidenNLP/ted-qdb) | no licence file for the data |
| ElabQUD | 2,878 questions with targets | [github.com/sheffwb/elabQUD](https://github.com/sheffwb/elabQUD) | none stated; Newsela text needed |
| BooookScore | human spans with questions, GPT-4 marks, validation | [github.com/lilakk/BooookScore](https://github.com/lilakk/BooookScore) `annotations/` | repo MIT, but README says the dataset is released to academic labs only, by form |
| SNaC | 9.6K error spans in 150 summaries | [github.com/tagoyal/snac](https://github.com/tagoyal/snac): data and models are links to drive.google.com, not opened | CC BY-SA 4.0 (paper) |
| WikiSQE | 3.4M tagged sentences; balanced splits | [HF ando55/WikiSQE](https://huggingface.co/datasets/ando55/WikiSQE), [WikiSQE_experiment](https://huggingface.co/datasets/ando55/WikiSQE_experiment); one file downloaded | CC BY-SA 4.0 |
| CLAIRE / SemEval-2022 T7 | fillers with ratings | [github.com/acidAnn/claire](https://github.com/acidAnn/claire) `data/*.tsv` | CC BY-NC-SA 3.0 (non-commercial) |
| UnImplicit 2021 | 45,908 sentences, revision type | [github.com/unimplicit/unimplicit.github.io](https://github.com/unimplicit/unimplicit.github.io) `data/*.tsv.gz` | not stated; wikiHow text is CC BY-NC-SA 3.0 |
| wikiHowToImprove | 2.7M sentences | github.com/irshadbhat/wikiHowToImprove: not reachable by git from here | wikiHow terms |
| ClaimRev extended | 410,204 claims | [github.com/GabriellaSky/revnorev](https://github.com/GabriellaSky/revnorev) `data/extension.zip` | none stated |
| IteraTeR | edits with intent | [github.com/vipulraheja/IteraTeR](https://github.com/vipulraheja/IteraTeR), [HF](https://huggingface.co/datasets/wanyu/IteraTeR_human_sent) | Apache-2.0 |
| CoEdIT | instruction edits | [HF grammarly/coedit](https://huggingface.co/datasets/grammarly/coedit) | Apache-2.0 |
| Decontextualization | 15,180 sentences | [official README](https://github.com/google-research/language/tree/master/language/decontext) links to storage.cloud.google.com; mirror [HF nfliu/decontextualization](https://huggingface.co/datasets/nfliu/decontextualization) | mirror states none |
| WikiExpl | explicitations fr/pl/es | [github.com/h-j-han/automatic_explicitation](https://github.com/h-j-han/automatic_explicitation) `wikiexpl/*.json` | MIT |
| Elaborative simplification | 1,299 elaborations, positions only | [github.com/nehasrikn/elaborative-simplification](https://github.com/nehasrikn/elaborative-simplification) | none stated; Newsela text needed |
| MedReadMe | 4,520 sentences with spans | [github.com/chaojiang06/medreadme](https://github.com/chaojiang06/medreadme) `dataset/jargon.json` | none stated |
| PeerQA | review questions | [HF UKPLab/PeerQA](https://huggingface.co/datasets/UKPLab/PeerQA) | CC BY-NC-SA 4.0 |
| NLPEER v1, v2 | reviews with papers | [README](https://github.com/UKPLab/nlpeer) points to tudatalib.ulb.tu-darmstadt.de, on request | per-dataset licences |
| Confusion in code review | 792 comments, reasons, question intents | [github.com/felipeebert/confusion-code-reviews](https://github.com/felipeebert/confusion-code-reviews), [spgroup/confusion](https://github.com/spgroup/confusion) | none stated |
| API documentation smells | 1,000 method descriptions | [github.com/disa-lab/SANER2021-DocSmell](https://github.com/disa-lab/SANER2021-DocSmell) `.xlsx` | none stated |
| Unclear StackExchange posts | five communities | [github.com/jantrienes/ecir2019-qac](https://github.com/jantrienes/ecir2019-qac) links to gustav1.ux.uis.no | text CC BY-SA 3.0 |
| DUST | underspecified sentence pairs | [github.com/frank-wildenburg/DUST](https://github.com/frank-wildenburg/DUST) `experiment_*.csv` | CC BY-NC-SA (paper) |

### Inferences
- For commercial or open-source release, the cleanest sources are WikiSQE and a fresh extract of Wikipedia clarify tags (CC BY-SA), plus IteraTeR (Apache-2.0). The wikiHow sets are non-commercial.

### Gaps
- "None stated" means no licence file or README statement was found. It does not mean free use.

## Blocked sources

Refused by the network here:
- `felipeebert.github.io`: full text of the Ebert papers (classifier tables, reasons for confusion).
- `api.github.com`: refuses repositories that are not attached to this session. I listed files with plain `git` from github.com instead, which the task names as open.
- `github.com/irshadbhat/wikiHowToImprove`: git asks for a login, so the repository is private, moved, or not served here. It holds the 2.7M-sentence source of the wikiHow tasks.

Not on the open list, so not tried:
- `aserebre.win.tue.nl`: ICSME 2017 and SANER 2019 PDFs; would turn the [snippet] numbers above into read ones.
- `drive.google.com`: SNaC spans and trained T5 models. **Most valuable**: span marks by three readers on LLM-written text, which allows a direct agreement test.
- `tudatalib.ulb.tu-darmstadt.de`: NLPEER. Valuable: line-anchored reviewer comments on technical papers, from which "unclear" comments could be extracted.
- `storage.cloud.google.com`: official decontextualization files (a Hugging Face mirror exists).
- `gustav1.ux.uis.no`, `archive.org`: StackExchange posts with clarification comments.
- `utexas.box.com`: QUDeval articles.
- `newsela.com`: source texts for ElabQUD and elaborative simplification (needs a licence).
