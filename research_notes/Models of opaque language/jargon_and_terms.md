# Jargon, unexplained terms and words unknown to a reader

How to read the marks:

- **[read]**: I opened the paper or repository and took the number from it.
- **[snippet]**: I saw it only in a search result. Treat it as a lead.
- **[measured]**: I computed it here from the published data. Scripts are in `scripts/` next to this file.

"Coined term" below means a term the document's author made up. "Ordinary-word term" means a common word used in a private or field-specific sense.

Short answer across all questions:

1. No paper or dataset I found covers the project's exact target: terms coined inside one document or project, and ordinary words in a project-private sense, marked by readers as unclear. The nearest labelled data is medical (MedReadMe).
2. The approach with the best evidence is a span tagger fine-tuned on a few thousand sentences annotated by lay readers in the target genre. It reaches token F1 86.8 on MedReadMe. The same model trained on general complex-word data gets 46.4 on the same test set, so genre-specific labels are needed.
3. Rarity alone gets token F1 0.57 on that same test split [measured], against 0.868 for the tagger.
4. Zero-shot LLM prompting over-flags (precision 0.33 to 0.48) or sits near chance on "is this jargon here?".
5. Detecting that a term is *never defined* is an open problem. Definition detectors miss about half the definitions in a full paper, and the best LLM found at most 26% of planted terminology errors in standards documents.

## Complex word identification and lexical complexity prediction

### Takeaway
The task is mature for single words read by language learners, and there frequency and length are strong features. It transfers badly to technical text. People agree only weakly on which words are hard, and models fitted to one reader beat pooled models.

### Cited Findings

**Scores**
- SemEval-2016 Task 11: best F-score 0.353 (PLUJAGH SEWDFF, precision 0.289), best G-score 0.774 (SV000gg, precision 0.147). Annotator agreement was Krippendorff's alpha 0.244. [read] — [Paetzold & Specia 2016](https://aclanthology.org/S16-1085.pdf)
- CWI 2018, English, macro-F1 of the best system (Camb) against a baseline that uses only frequency and length: News 0.8736 vs 0.7579; WikiNews 0.84 vs 0.7106; Wikipedia 0.8115 vs 0.7179. [read] — [Yimam et al. 2018](https://aclanthology.org/W18-0507.pdf)
- LCP 2021 (CompLex 2.0, 5-point scale), Pearson: single words 0.7886 (JUST BLUE, transformer ensemble) vs 0.5287 for the frequency baseline; two-word expressions 0.8612 (DeepBlueAI) vs 0.6571. A purely feature-based system (length, frequency, WordNet, sentence readability) came third on single words with 0.7790. [read] — [Shardlow et al. 2021](https://aclanthology.org/2021.semeval-1.1.pdf)
- MLSP 2024 (10 languages), Pearson: best overall 0.6241 (TMU-HIT, GPT-4 based). For English the frequency baseline reaches 0.7480 and the best system 0.8497 (GMU). [read] — [Shardlow et al. 2024](https://aclanthology.org/2024.bea-1.51.pdf)
- LLMs on CWI 2018 English News, F1: GPT-4o 65.9 zero-shot, 72.9 with zero-shot chain of thought, 63.8 few-shot; Llama-3-8b fine-tuned 82.1; the 2018 feature ensemble (Camb) 87.4. The authors conclude that LLMs "cannot or barely outperform existing methods, which are usually much smaller". [read] — [Smădu et al. 2024](https://arxiv.org/pdf/2411.01706)
- Unknown-word detection for 20 readers of English as a second language (EyeLingo, CHI 2025): F1 71.1 with text and gaze, 68.5 without gaze, 16.2 without the text encoder. The text model carries the result; gaze adds the reader-specific part. In real-time use F1 was 56.5. [read] — [Ding et al. 2025](https://arxiv.org/pdf/2502.10378)

**Agreement and the reader's background**
- CWI 2018 English: native annotators agree at 84% and above among themselves, but agreement between native and non-native annotators is 70%, which the authors call very low. [read] — [Yimam et al. 2018](https://aclanthology.org/W18-0507.pdf)
- The CompLex authors deliberately did not compute inter-annotator agreement; they average the ratings. [read] — [Shardlow et al. 2020](https://aclanthology.org/2020.readi-1.9.pdf)
- Personal models: active learning per reader gives F1 0.751 and kappa 0.503. The group average gives 0.669 and 0.379, a sequence CWI model 0.677 and 0.395, frequency 0.534 and 0.189. [read] — [Gooding & Tragut 2022](https://aclanthology.org/2022.findings-naacl.27.pdf)
- 20 annotators rating 1,030 German technical compounds: Spearman 0.614, but Fleiss' kappa 0.291 on four classes. The authors say people agree on easy vs difficult, and that a finer scale "is not meaningful". [read] — [Bettinger et al. 2020](https://aclanthology.org/2020.lrec-1.537.pdf)

**Datasets (files checked)**

| Dataset | Content | Licence | Location |
|---|---|---|---|
| CompLex 2.0 / LCP 2021 | about 10,800 rated instances, Bible, biomedical, Europarl | CC BY 4.0 (README) | [GitHub](https://github.com/MMU-TDMLab/CompLex), train/test TSV present |
| CWI 2018 | EN, DE, ES, FR, binary and share of annotators | CC BY 4.0 on this mirror | [HF mirror](https://huggingface.co/datasets/H-Huang/complex_word_identification) |
| MLSP 2024 | 10 languages | CC BY-SA 4.0, gated (automatic approval) | [HF](https://huggingface.co/datasets/MLSP2024/MLSP2024) |
| Personal CWI | per-reader labels | none stated | [GitHub](https://github.com/siangooding/personal_CWI) holds **only a README**; the data is not there |

### Inferences
- Pretrained scores for "word difficulty" are largely a smoothed frequency signal. This fits the project's finding that frequency fails on real cases such as "pool" or "the surface".
- Ask annotators a binary question (clear / not clear), with several readers per item, and keep the share of readers as the label. Finer scales cost effort and do not add agreement.

### Gaps
- I found no CWI data on READMEs, design documents or LLM-written prose.

## Jargon identification

### Takeaway
Fine-tuned span taggers on domain data work well in their own field and collapse elsewhere. LLM prompting over-predicts. Who the reader is explains much of the remaining error, and a model that knows nothing about the reader barely beats always answering "unfamiliar".

### Cited Findings

**MedReadMe (Jiang & Xu, EMNLP 2024): the closest match to the project's task**
- 4,520 sentences from 180 article pairs. Lay annotators highlighted any word or phrase they found hard and gave a reason from 7 categories. Token-level Cohen's kappa 0.631 before adjudication. [read] — [paper](https://arxiv.org/pdf/2405.02144)
- Two categories matter here. "Google-Hard" means terms that need extensive research even if they contain short or common words, such as "processive nucleases" (7.5% of spans). "Multi-sense" means ordinary words with a different medical meaning, such as "vector" (0.5%). [read] — [paper](https://arxiv.org/pdf/2405.02144)
- RoBERTa-large tagger, binary: token F1 86.8, span F1 80.2 (partial match), 74.9 (exact match). With all 7 categories, token F1 drops to 68.6. PubMedBERT is no better (85.7). 2,587 training sentences. [read] — [paper](https://arxiv.org/pdf/2405.02144)
- **Transfer fails.** The same model trained on SemEval-2016 data gets token F1 38.6, and on CWIG3G2 (news and Wikipedia) 46.4, both tested on MedReadMe. [read] — [paper](https://arxiv.org/pdf/2405.02144)
- **Rarity baseline on the same test split:** flag a token if its Zipf frequency is below 3.80 (threshold tuned on train). Token F1 0.573, precision 0.612, recall 0.539. The ranking looks better than it is: AUC 0.869, because function words are easy negatives. [measured, `scripts/jargon_frequency_baseline.py`] — [data](https://raw.githubusercontent.com/chaojiang06/medreadme/main/dataset/jargon.json)
- **Limits of this data for the project:** the file holds only 47 multi-sense spans, led by "stool" (14) and "vector" (7). Only 12% of the 699 Google-Hard spans consist entirely of reasonably common words (Zipf 3 or more). Most hard spans contain a rare word. [measured] — [data](https://raw.githubusercontent.com/chaojiang06/medreadme/main/dataset/jargon.json)

**Familiarity of a given reader**
- Guo et al. (NAACL 2024): 11 computer scientists rated 956 terms from 100 abstracts outside their field (over 10,000 ratings). F1 for "unfamiliar": always answering "unfamiliar" 62.9; GPT-4 zero-shot 63.1 (recall 100, precision 46.1); GPT-4 with the reader's abstracts 64.2 (precision 47.6); per-reader Lasso 60.6 (precision 67.2); ratings of the most similar reader 71.9. [read] — [paper](https://aclanthology.org/2024.naacl-long.255.pdf)
- For 15% of the terms the readers split 5 to 6. GPT-4's errors were mostly false alarms on terms with guessable meaning, such as "coffee production". [read] — [paper](https://aclanthology.org/2024.naacl-long.255.pdf)
- Agreement between the 11 readers, which the paper does not report: Krippendorff's alpha 0.365 on familiar / not familiar, 0.448 on the full scale. The share of terms marked unfamiliar runs from 14% to 72% per reader. [measured, `scripts/jargon_reader_agreement.py`] — [data](https://github.com/talaugust/PersonalizedJargon)
- Mismatch to know about: the paper describes a 1 to 5 scale, the CSV holds 0 to 4. Cutting the CSV at "below 3" gives 46.1% unfamiliar, which matches the paper's base rate of 45.9. [measured]
- Wu et al. 2025, same data, LoRA fine-tuning of a small open model: F1 77.9 when trained on that reader's labels; 77.0 with 10% of the labels plus the reader's own papers; **64.7 when the reader is unseen**. Training on the reader's papers without labels gives 54.6. [read] — [paper](https://arxiv.org/pdf/2505.16227)
- GPT-4 picking jargon in 64 arXiv abstracts against two annotators: median recall 0.68, precision 0.33. It also explained "CodeContests" (a dataset name) as code contests in general. [read] — [Nishal et al. 2024](https://arxiv.org/pdf/2410.12069)

**Other jargon work**
- CLEF 2024 SimpleText Task 2, "terms that require specific background knowledge", 39 runs from 12 teams. Best overall F1 on *difficult* terms 0.576 (a GPT run, recall 0.565, precision 0.587); next best 0.492. A rarity (IDF) run got F1 **0.040** on difficult terms, although its precision on all terms was 0.959. Most Llama-2 runs scored near 0. [read] — [Di Nunzio et al. 2024](https://ceur-ws.org/Vol-3740/paper-306.pdf)
- MedJEx: a tagger for medical jargon in health records, trained on 18,178 sentences. Pretraining on Wikipedia link spans raises the plain models' F1 by 0.6 to 1.2 points; for the two biomedical models that gain is not significant (p = 0.11 and 0.07). With extra features and an ensemble the total gain is 1.2 to 2.4 points, and the best F1 is about 79. Frequency and masked-language-model scores added only marginally. Look-up in the UMLS medical dictionary gets F1 32 to 38. Annotators agreed well (Fleiss' kappa 0.781). [read] — [Kwon et al. 2022](https://aclanthology.org/2022.emnlp-main.805.pdf)
- Llama-3.1-8B asked whether a term works as jargon in its context: accuracy 58.8% with chance at 50%. Its medical fine-tune gets 53.1%. Choosing the right definition out of five works better (76.1%). Of the cases where only the general model erred, 196 of 197 were missed jargon. [read] — [2026 preprint](https://arxiv.org/pdf/2609.13556)
- De-Jargonizer: word lists from 90 million words of BBC text; words are sorted into frequent, intermediate and jargon. It is a frequency method. [snippet] — [Rakedzon et al. 2017](https://doi.org/10.1371/journal.pone.0181742)

**Files checked**

| Resource | Licence | Location |
|---|---|---|
| MedReadMe data (`dataset/jargon.json`, 5.2 MB) | none stated in the repository | [GitHub](https://github.com/chaojiang06/medreadme) |
| MedReadMe span tagger (`pytorch_model.bin`, 1.4 GB) | MIT | [HF](https://huggingface.co/chaojiang06/medreadme_medical_complex_span_identification_CWI) |
| PersonalizedJargon (13 MB CSV) | Apache 2.0 | [GitHub](https://github.com/talaugust/PersonalizedJargon) |
| Llama jargon benchmarks (JSONL) | CC BY-NC 4.0 for the medical part | [GitHub](https://github.com/darinkeng/domain-jargon-llm) |
| MedJEx | code and a sample only; the paper says the data needs a licence agreement | [GitHub](https://github.com/MozziTasteBitter/MedJEx) |

### Inferences
- A usable plan from this evidence: annotate 2,500 to 5,000 sentences of README and design-document prose with lay-technical readers, then fine-tune an encoder tagger. Reuse MedReadMe's guideline, which asks for a *reason*, and replace its categories with the project's (coined, ordinary-word, established jargon).
- Wikipedia link spans are cheap extra training data: a link marks a span that an editor thought needed an explanation. The measured gain is small, and they cannot teach project-coined terms.
- The personalisation results cap a one-size-fits-all model for *established* jargon. Coined terms may be easier in this respect, since no outside reader knows them. That is untested.
- Report precision first. The LLM failures above are mostly false alarms.

### Gaps
- I found no transfer test between two technical fields for a span tagger, only general text to medicine.

## Terms that are used but never defined

### Takeaway
Definition detection is well studied, and "this term has no definition in the document" is not. Sentence-level scores look good and collapse on whole documents through low recall, which is the error that would create false "undefined" warnings.

### Cited Findings
- HEDDEx: macro-F1 73.4 on single sentences (W00 data), but 50.4 on two complete papers annotated sentence by sentence (precision 55.3, recall 46.7). For term spans alone, recall is 34.0. Agreement on full papers: Krippendorff's alpha 0.626 for terms, 0.527 for definitions. [read] — [Kang et al. 2020](https://arxiv.org/pdf/2010.05129)
- DEFT (SemEval-2020 Task 6): the term-to-definition linking subtask had a median F1 of 0.9043. The organisers say it was too easy, because each three-sentence window mostly held one term and one definition, and recommend whole documents. [read] — [Spala et al. 2020](https://aclanthology.org/2020.semeval-1.41.pdf)
- SciDef (CIKM 2026), 268 definitions from 75 papers, 16 LLMs: the best overall score is 0.397 (69.7% of definitions found). The highest-coverage setting finds 86.4% but proposes 39 definitions per paper on average. [read] — [Kučera et al. 2026](https://arxiv.org/pdf/2602.05413)
- **GB/T-Bench (August 2026) is the only benchmark I found with an explicit error type "use of undefined terms".** It plants 7,306 errors in 488 Chinese national standards. Recall on terminology errors (undefined, unused, inconsistent, several terms for one concept, numbering) across 14 LLMs is 0.12 to 0.26: Gemini-3.5-Flash 0.2597, GPT-5.4-mini 0.2540, Claude-Fable-5 0.2477, GPT-5.6-sol 0.2294. For most models this is the weakest of the five dimensions. [read] — [paper](https://arxiv.org/pdf/2608.06312)
- ScholarPhi calls terms and symbols defined inside one paper "nonce words" and shows their definitions to readers. Its authors name the reverse tool as future work: one that tells an author "when they left a nonce word undefined". [read] — [Head et al. 2021](https://arxiv.org/pdf/2009.14237)
- Acronyms are the easy case. SciAI (17,506 sentences, alpha 0.80 for short and 0.86 for long forms): rule-based macro-F1 84.1, LSTM-CRF 86.6, human 96.1. [read] — [Veyseh et al. 2020](https://arxiv.org/pdf/2010.14678)
- Which items need an explanation has been studied in two neighbouring tasks. In translation, added explanations occur in 0.2 to 0.4% of sentences, with kappa about 0.7 on candidates. [read] — [Han et al. 2023](https://arxiv.org/pdf/2312.01308). In news simplification, experts reach kappa 0.75 on added explanations while 13 students reach alpha 0.37. [read] — [Srikanth & Li 2021](https://arxiv.org/pdf/2010.10035)
- Contract tools (Definely Proof, Contract Tools, Litera) flag undefined or unused defined terms. They rely on visible marks such as capitals and quotation marks, which ordinary prose lacks. [snippet] — [Definely](https://definely.com/proof), [Contract Tools](https://contract-tools.helpscoutdocs.com/article/160-finding-defined-terms)
- Requirements engineering has glossary-term extraction with recall gains of 20% or more over older tools. [snippet] — [Arora et al. 2017](https://orbilu.uni.lu/handle/10993/28943)

**Files checked**

| Resource | Licence | Location |
|---|---|---|
| DEFT corpus | CC BY-NC-SA 4.0 | [GitHub](https://github.com/adobe-research/deft_corpus) |
| DefExtra, DefSim | CC BY 4.0. DefExtra ships markers only; the text must be rebuilt from the PDFs | [HF](https://huggingface.co/datasets/mediabiasgroup/DefExtra), [HF](https://huggingface.co/datasets/mediabiasgroup/DefSim) |
| ScholarPhi with definition-detection code | Apache 2.0; I did not locate the model weights | [GitHub](https://github.com/allenai/scholarphi) |
| SciAI acronyms | MIT | [GitHub](https://github.com/amirveyseh/AAAI-21-SDU-shared-task-1-AI) |

### Inferences
- If a detector misses half the definitions, about half of all properly defined terms would be reported as undefined. The check should therefore run per term ("does any sentence here say what X is?"), tuned for recall, rather than extract all definitions first.
- The planting method in GB/T-Bench can be copied: remove the defining sentence from a document that defines its terms well, and the term becomes a labelled positive. This gives training data without annotators. Removal covers only coined terms that once had a definition.

### Gaps
- I found no benchmark for undefined terms in English prose, mathematics or software documents. The GB/T-Bench paper gives no download link that I could find, and reports no score for "undefined terms" alone.

## Ordinary words in a special sense

### Takeaway
Comparing a word's meaning in the field with its meaning in general language works when there are large corpora for both. Detecting a new sense from a few uses, which is the project's case, is still weak.

### Cited Findings
- German technicality (technical term, basic term, non-term; four domains; kappa 0.50). F1: frequency, length and character n-grams 0.57; general and domain embeddings joined 0.81; adding the *difference* between the two spaces 0.88; two-channel network 0.89. The domain corpora have 0.7 to 4.9 million words. [read] — [Hätty et al. 2020](https://aclanthology.org/2020.acl-main.258.pdf)
- German physics words with an everyday meaning: the best embedding comparison correlates 0.60 with the ratings of 14 physicists on 48 nouns (relative frequency: 0.58). On Wiktionary labels it reaches AUC 0.83 (relative frequency: 0.68). [read] — [Lacerda Fontanella & Wartena 2023](https://aclanthology.org/2023.iwcs-1.26v2.pdf)
- "Words as Gatekeepers" (12 million abstracts): splits word uses into senses with a masked language model, then scores how specific each sense is to a field. It recovers more Wiktionary field senses than word-level scoring: area under the recall curve 0.0675 vs 0.0434. The authors report no precision, because Wiktionary is incomplete. [read] — [Lucy et al. 2023](https://arxiv.org/pdf/2212.09676)
- Uses whose sense is missing from a dictionary: compare the use with every dictionary sense (XL-LEXEME embeddings) and flag it if none is close. The share of real hits rises from 9.5% in a random sample to 14.0% in the flagged set for English, and from 16.6% to 64.7% for Swedish. The authors say the two English rounds are not fully comparable, because the first round left out secondary dictionary senses. [read] — [Lautenschlager et al. 2024](https://arxiv.org/pdf/2403.02285)
- AXOLOTL'24 shared task: the winner by both average scores (ARI 41.3, F1 75.0) detected no novel senses at all. The organisers call the problem "far from being solved". [read] — [Fedorova et al. 2024](https://arxiv.org/pdf/2407.04079)
- Qualitative errors of a fine-tuned LLM on the Guo data start with "polysemous common words" such as "domains" in geology. [read] — [Wu et al. 2025](https://arxiv.org/pdf/2505.16227)

**Files checked:** [Words as Gatekeepers](https://github.com/lucy3/words_as_gatekeepers) (CC BY-NC 4.0, scored lists per field); [AXOLOTL'24](https://github.com/ltgoslo/axolotl24_shared_task) (GPL 3.0; Finnish, Russian, German); [non-recorded senses](https://github.com/ChangeIsKey/non-recorded-sense-detection) (repository reachable, contents not inspected).

### Inferences
- One repository is far smaller than the corpora these methods use, so a per-project embedding space is unlikely to be stable. The transferable idea is the *comparison with dictionary senses*: score how well any recorded sense of "pool" fits this sentence. The English result (9.5% to 14.0%) says it can be a feature and not a detector on its own.
- Wiktionary sense labels are a free resource for established special senses. A private sense is, by definition, in no dictionary.

### Gaps
- I found no evaluation on software terms and none on senses private to one project.

## Term extraction, termhood and unithood

### Takeaway
Extraction is good enough to propose candidates: LLMs now match human agreement. The scores say "this is a term of the field". They do not separate coined from established terms or clear from unclear ones.

### Cited Findings
- TermEval 2020 (ACTER, heart-failure test set): best English F1 46.7 and 45.0 against the two versions of the gold list, with and without named entities (TALN-LS2N, BERT; recall about 71 to 73, precision about 33 to 35). The other four systems scored 18 to 41. [read] — [Rigouts Terryn et al. 2020](https://aclanthology.org/2020.computerm-1.12.pdf)
- GPT-5 and Mistral on ACTER, 4 domains and 3 languages: F1 0.36 to 0.72, against a human agreement figure of 0.59. Few-shot examples added at most 0.004 F1. The models' own confidence scores differ by only 6 points between correct and wrong terms. [read] — [Rigouts Terryn 2026](https://aclanthology.org/2026.lrec-1.605.pdf)
- ACTER labels terms as Specific, Common or Out-of-Domain, which is close to "how much expert knowledge is needed". LLMs handle this split badly: 36% of false positives get the Out-of-Domain label, which is at most 6.8% of the gold labels. [read] — [Rigouts Terryn 2026](https://aclanthology.org/2026.lrec-1.605.pdf)
- DiSTER: Llama-3-8B fine-tuned on GPT-4o pseudo-labels from general and scientific text. Mean F1 over seven domains 51.5, against 25.0 for a supervised cross-domain tagger, 38.0 for few-shot Llama and 51.7 for the zero-shot GPT-4o teacher. It beats earlier approaches on 5 of the 7 domains. [read] — [Senger et al. 2025](https://arxiv.org/pdf/2510.06838)
- Difficulty of German compounds: for easy vs difficult, general-language frequency alone gives micro-F1 0.732 (baseline 0.604). For four levels, contrast features and information on the parts of the compound are needed, and the best feature group reaches 0.510. [read] — [Hätty et al. 2021](https://aclanthology.org/2021.starsem-1.24.pdf)

**Files checked:** [ACTER](https://github.com/AylaRT/ACTER) (CC BY-NC-SA 4.0); [SynTerm training data](https://huggingface.co/datasets/ElenaSenger/SynTerm) (CC BY-NC 4.0, 4.4 MB); [DiSTER model](https://huggingface.co/ElenaSenger/DiSTER-Llama-3-8B-Instruct) (Llama 3 licence, about 32 GB).

### Inferences
- Use term extraction as the first stage (propose noun phrases) and never as the verdict.
- DiSTER is the best evidence here that LLM pseudo-labels spread over many domains fix the transfer problem. The same recipe could be tried for opaque spans, with human labels kept for testing only.

### Gaps
- I found no paper that tests termhood or unithood scores on coined vs established terms.

## Is the term established? Knowledge tests

### Takeaway
Language models carry a usable signal for "I have seen this name", with AUC above 0.9 for real against invented concepts. The tests use names and specialist concepts. I found no test on transparent compounds such as "generation loop", and there is reason to expect the signal to be weaker there.

### Cited Findings
- SELF-FAMILIARITY: the model explains a concept, the name is masked, and the model must recover the name from the explanation. Concept-7 data (180 test concepts, 106 real and 74 invented, seven fields): AUC 0.909 to 0.927 on five open models, for deciding whether an instruction rests on a concept the model does not know. Perplexity of a greedy answer is unstable, 0.639 to 0.885 depending on the model. [read] — [Luo et al. 2024](https://aclanthology.org/2024.findings-emnlp.204.pdf)
- Probes on hidden states (12 models, 1,200 real and 240 invented Polish names): they separate real from invented in every model family, while tracking popularity only weakly (Spearman 0.28 to 0.57 in models adapted to Polish, at most 0.11 in the others). The author warns that the probe may partly react to how natural the name looks. [read] — [Brzezinka 2026](https://arxiv.org/pdf/2607.13568)
- KEEN: a probe on the entity's representation correlates 0.58 to 0.68 with the model's accuracy on questions about it. [read] — [Gottesman & Geva 2024](https://arxiv.org/pdf/2406.12673)
- **Counter-evidence for compounds:** GPT-3 paraphrases rare or novel noun compounds such as "chocolate crocodile" better than people do. A fluent paraphrase therefore does not show that a compound is established. [read] — [Coil & Shwartz 2023](https://arxiv.org/pdf/2305.10568)
- Real compound or accidental word pair, for pairs seen once in a 100-million-word corpus: best accuracy 72.3% (word counts, association and context combined), baseline 56.3%, human kappa 0.80. 57.7% of the pairs seen once were valid compounds, so "never seen before" says little. [read] — [Lapata & Lascarides 2003](https://aclanthology.org/E03-1073.pdf)
- Chinese compounds: mean perplexity 5.62 for existing words, 7.20 for plausible new ones, 8.32 for rejected ones. The order is right, but the spread within each group is large for single models. [read] — [AACL 2026](https://aclanthology.org/2026.aacl-long.164.pdf)
- LLMs judging standard software-engineering definitions (ISO 24765) reject many correct ones. The best model accepts 74.6% of correct definitions, GPT-5.2 without reasoning 16.3%. Asking an LLM "is this the accepted meaning?" therefore needs calibration. [read] — [2026 preprint](https://arxiv.org/pdf/2607.06004)

**Files checked:** [Concept-7 and the self-familiarity code](https://github.com/soap117/Self-evaluation) (`data/data_knowledge_7_general_multi.csv`, `run_exp_self_familiarity.py`; no licence file).

### Inferences
- The masking test can be adapted to the project's question, and this is the most promising untested idea in these notes. Ask for an explanation of the term **without** the document, then ask for one **with** it, and compare. If the two differ, the word is used privately. If several samples without the document disagree with each other, the term has no fixed meaning.
- The "CodeContests" error and the compound result point to the main risk: a model fills in a plausible reading and reports no problem. Scoring should therefore use disagreement between samples. The model's stated confidence is not enough.
- A Wikipedia or Wiktionary hit shows that a term exists. It does not show that the reader knows it or that it is used in that sense here.

### Gaps
- No published test of any knowledge score on coined compounds made of common words.

## Approaches that failed

- Rarity or IDF as the detector: F1 0.040 on difficult terms at CLEF 2024; token F1 0.573 on MedReadMe [measured]. It remains a useful *feature* for general word difficulty.
- Models trained on general complex-word data, applied to technical text: token F1 38.6 and 46.4 instead of 86.8.
- Zero-shot "is this jargon?" with small models: 58.8% where chance is 50%.
- Zero-shot GPT-4 for a given reader: no better than always answering "unfamiliar" (F1 63.1 vs 62.9).
- Self-supervised training on a reader's papers without labels: F1 54.6.
- Domain dictionaries as the detector: F1 32 to 38 (UMLS).
- Medical fine-tuning of an LLM for jargon: worse than the general model (53.1% vs 58.8%).
- Few-shot examples for term extraction: almost no effect (at most 0.004 F1).
- Fine-grained difficulty scales: annotators do not agree on them.

## Blocked sources

| Host | What is there | Why it matters |
|---|---|---|
| `journals.plos.org` | De-Jargonizer paper (Rakedzon et al. 2017) | Its validation numbers and stated limits are only known from snippets |
| `iris.cnr.it` | Ferrari & Esuli, words that differ in meaning between domains in requirements documents | Closest requirements-engineering work on ordinary words with private senses |

GitHub: `git clone` and `raw.githubusercontent.com` work, but the repository web pages and `api.github.com` answer 403 here. I checked the listed repositories by cloning them without file contents; for `ChangeIsKey/non-recorded-sense-detection` I only confirmed that its README loads.

Not blocked, but worth checking before a download: the Hugging Face weights redirect to `us.aws.cdn.hf.co`. I did not test that host. `cas-server.xethub.hf.co`, which also serves Hugging Face files, was refused during this session.
