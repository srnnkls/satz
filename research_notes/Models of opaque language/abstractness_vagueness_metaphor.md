# Computational models of abstractness, specificity, vagueness, metaphor and new noun compounds

How to read the evidence marks:

- **[read]**: I opened the paper, README, model card or data file and took the number from it.
- **[snippet]**: only a search summary or an abstract quoted in search results. Check before citing as fact.
- "File checked" means the URL returned HTTP 200 on 2027-01-02. Only file existence was tested; no dataset was downloaded in full or inspected for quality.

## Which constructs are measurable, and which fit a detector for opaque language?

### Takeaway
None of these constructs is the same thing as "the reader cannot tell what is meant", and I found no dataset that labels that in technical prose. The evidence nearest to the goal is (a) token-level vagueness in context, where a context model beat a word-level model by 60.1 to 19.7 F1, and (b) resolving abstract nouns to what they stand for. Sentence specificity and concreteness are usable only as weak ranking features. General metaphor detection targets the wrong thing.

### Cited Findings

| Construct | Unit | Best score found | Human agreement | Link to comprehension | Use for the detector |
|---|---|---|---|---|---|
| Sentence specificity | sentence | Spearman about .68 to .75 (tweets, reviews) | Cronbach's alpha .68 to .70 | indirect, mixed sign | ranking feature only |
| Specificity in technical docs | sentence | Spearman .48 and .72 against pooled labels, 40 sentences per corpus | weighted kappa .07 to .49 | not tested | weak; needs own labels |
| Referent granularity (Granuscore) | referring unit | 83.8% pairwise accuracy (Wikidata-type entities) | not reported for free text | not tested | try as feature; unstable on docs |
| Concreteness in context | word | Pearson .838 (N=100) | "usually not very high" per the author | recall and comprehensibility [snippet] | feature; wrong construct alone |
| Vague words, privacy policies | word | F1 60.1 in context; 19.7 without | 46.1% of kept words chosen by 3+ of 5 | not tested | closest span-level precedent |
| Weasel cues, Wikipedia | phrase | F1 36.5 (2010) | not noted | not tested | shows difficulty |
| Ambiguity in requirements (LLM) | sentence plus source | precision about 50%, recall 65 to 100% (weakest model: about 30%) | n/a | degrades generated code | prompt-only judging over-flags |
| Metaphor, all | word | F1 72 to 74 (VUA-20) | kappa .85 in one full-text corpus | small or none on real comprehension [snippet] | poor fit |
| Novel metaphor | word | AUC .90 from word frequency alone | continuous crowd ratings | not tested | mostly a frequency signal |
| Compound interpretation | compound | 83.8% acceptable paraphrases for rare compounds | majority of 3 | not tested | no opaque class exists |
| Compound plausibility | compound | 84.7% accuracy vs random corruptions | small human check | not tested | proxy only |
| Abstract noun to antecedent | noun phrase | success@1 76 to 93 (news shell nouns), 51.9 (ARRAU) | not noted | not tested | closest to "the gate", "the limitations" |
| Density/vagueness spans in LLM text | span | GPT-5 character precision .14, recall .11; tuned 7B model .32/.30 | kappa .17, AC1 .55 | not tested | direct precedent; fine-tuning beats prompting |

Sources for each row are in the sections below.

- Resolving abstract nouns to their referent. Shell nouns are "abstract nouns, such as fact, possibility, or issue, which can only be interpreted jointly with their shell content". A mention-ranking LSTM reached success@1 of 76.09 to 93.14 on six shell nouns in news, but only 51.89 on nominal abstract anaphors in ARRAU. [read] — [Marasović et al. 2017](https://arxiv.org/pdf/1706.02256)
- The same paper says the shell noun data of Kolhatkar et al. "was not publicized"; the authors got it in person. ARRAU is a separate corpus. [read] — [Marasović et al. 2017](https://arxiv.org/pdf/1706.02256)
- Annotating problem spans in LLM text ("slop" taxonomy, COLM 2026). Experts' "Vagueness" code was merged into "Density". Agreement for Density: kappa .17, Gwet's AC1 .55. Pairwise span-level precision between annotators, ignoring the code: .80, .64, .67. Agreement on the binary document label was near zero (kappa -.12, .11, .01). [read] — [Shaib et al.](https://arxiv.org/pdf/2509.19163)
- In that study GPT-5 extracted spans with character precision .14 and recall .11 zero-shot, with no real gain from 5 examples (.13/.10). A fine-tuned Qwen-7B reached .32/.30. The running text gives different GPT-5 numbers (.08/.12), so the paper is inconsistent here. [read] — [Shaib et al., Table 4](https://arxiv.org/pdf/2509.19163)
- The repository for that data says only "Coming soon!" in its README, though other pages describe the data as public. [read] — [cshaib/slop README](https://raw.githubusercontent.com/cshaib/slop/main/README.md)
- LAMP corpus: 1,057 LLM paragraphs edited by professional writers in seven categories, one of them "Lack of Specificity and Detail". Mean span precision among three writers: .57. Few-shot LLM detection: .38 to .46 for spans, .14 to .21 when the category must also match. Domain: creative writing, not technical. [read] — [Chakrabarty et al.](https://arxiv.org/pdf/2409.14509); code link given in the paper: [salesforce/creativity_eval](https://github.com/salesforce/creativity_eval/tree/main/Writing_Alignment) (file not checked)
- LLMs as span annotators in general: 49.5% of LLM annotations were judged fully correct in a manual check of 216 samples. On propaganda spans the best LLM reached gamma .16 against .31 between human experts. [read] — [Kasner et al.](https://arxiv.org/pdf/2504.08697)

### Inferences
- The user's examples fall into different constructs, so one score will not cover them:
  - "the gate", "the same knobs", "this mirrors the limitations of": a definite or demonstrative abstract noun whose referent is missing or not recoverable. This is abstract anaphora or missing-antecedent detection, not vagueness of a word.
  - "the endpoint surface", "internal design contract": a new compound whose relation is not recoverable. This is compound interpretation with an abstention option.
  - "UIs present but do not invent": a personified subject plus verbs with omitted objects. This is underspecified argument structure.
- A detector that asks "what concretely does this refer to, given the document?" and scores whether the answer is stable and supported fits these cases better than any abstractness scale. This is my design inference; I found no paper that tests it on technical prose.
- Prompt-only LLM detectors fail in three ways here: they over-flag (Orchid), miss most issues (requirements quality), or misplace the spans (slop). Tuned models beat prompting on slop spans, vagueness in signal requirements, MIPVU metaphor and full-text metaphor. The exception is verb metaphor on MOH-X and TroFi, where elaborate GPT prompting beat encoders trained on another corpus. On balance this argues for collecting own span labels and tuning.
- Human agreement is low throughout. Expect kappa of about .2 to .5 on such labels, and evaluate against several readers rather than one gold label.

### Gaps
- No dataset found with reader-comprehension labels for opaque expressions in READMEs, design documents or docs.
- No published test found of any of these models on phrases of the user's type.

## Sentence and word specificity, and concreteness: models, scores, data, links to comprehension

### Takeaway
Sentence specificity can be predicted moderately well in general prose, but on technical documentation the two public predictors disagree with each other (rank correlation from -.07 to .51). Concreteness in context barely beats a static word lookup on the one English test set. Specificity has mixed links to quality and no direct evidence on comprehension of technical text.

### Cited Findings

**Sentence specificity**
- Ko et al. 2019: 984 tweets, 845 Yelp and 920 movie-review sentences rated 1 to 5 by at least 5 workers; Cronbach's alpha .68 to .70. Full system Spearman about .68 (Twitter), .74 to .75 (Yelp), .70 to .71 (movies). [read] — [Ko et al.](https://arxiv.org/pdf/1811.05085)
- Length is a strong confound. Sentence length alone gives Spearman .445, .676 and .581 on the same sets, and beats Speciteller on Yelp (.633) and movies (.575). [read] — [Ko et al., Table 2](https://arxiv.org/pdf/1811.05085)
- **The closest study to our setting** (October 2026) applied both predictors to GitHub, Ansible and Python documentation. [read] — [D'Antonio et al.](https://arxiv.org/pdf/2610.01046)
  - Same-sentence rank agreement between the two predictors: .510 Wikipedia, .070 GitHub, -.066 Ansible, .443 Python.
  - Three non-expert annotators, 40 sentences per corpus: quadratic-weighted kappa about .20 to .30 (Ansible) and .07 to .49 (GitHub).
  - Speciteller against pooled labels: Spearman .480 [.126, .723] Ansible and .715 [.518, .844] GitHub. Qwen3-14B as judge: .653 and .611.
  - Choosing among LLM revisions by Speciteller raised correct-direction picks from 71.7% to 83.3% in one candidate set; in the other (+5.0 points) the interval included zero.
  - The authors say scores are "most defensible for comparisons within a characterized document family", not for cross-corpus thresholds or automatic rejection.
  - They could not reproduce Ko et al. with the public code: Spearman .262 to .614 against the published .676 to .750.
- Downloads and licences:
  - Ko et al. code and ratings: [twitters.txt](https://raw.githubusercontent.com/wjko2/Domain-Agnostic-Sentence-Specificity-Prediction/master/dataset/data/twitters.txt), [twitterv.txt](https://raw.githubusercontent.com/wjko2/Domain-Agnostic-Sentence-Specificity-Prediction/master/dataset/data/twitterv.txt) and yelpv.txt (files checked). No LICENSE file at the root. README warns of wrong results on PyTorch 1.7.1. [read]
  - Speciteller: [README](https://raw.githubusercontent.com/jjessyli/speciteller/master/README.md). Python 2.7, liblinear, lexicons hosted separately at UPenn (not checked). No LICENSE file at the root. [read]
  - SpecTech (the documentation study): [MIT](https://raw.githubusercontent.com/DocSpectra/SpecTech/main/LICENSE). Its README says that raw corpora and completed human review workbooks are excluded. [read]
  - 7,000+ tweets with specificity scores: [yznlp/specificityTwitter](https://huggingface.co/datasets/yznlp/specificityTwitter), card says MIT. [read]
  - Climate disclosure paragraphs, specific vs non-specific, expert labels, 1,000 train and 320 test: [dataset, CC BY-NC-SA 4.0](https://huggingface.co/datasets/climatebert/climate_specificity) and [model, Apache-2.0](https://huggingface.co/climatebert/distilroberta-base-climate-specificity). The card warns that it may fail on sentences. Score not seen. [read]

**Granularity of referents**
- Granuscore (2026) splits text into referring units and scores how coarse each is. On GRANOLA-EQ: 83.76% global pairwise accuracy, 89.03% within one hierarchy, 74.36% exact order. GPT-4.1 mini: 76.76 / 81.58 / 58.21. WordNet depth: 58.12 and only 17.61% coverage. [read] — [Ellinger et al.](https://arxiv.org/pdf/2605.26620)
- It adds .04 to .12 explained deviance over length when predicting human specificity ratings. [read] — [Ellinger et al., Table 2](https://arxiv.org/pdf/2605.26620)
- On technical docs its correlation with human specificity labels was .612 for Ansible but .017 for GitHub. [read] — [D'Antonio et al.](https://arxiv.org/pdf/2610.01046)
- Package on [PyPI](https://pypi.org/project/granuscore/), version 1.1.0, [MIT](https://raw.githubusercontent.com/lukasellinger/granuscore/main/LICENSE). Default encoder: Hierarchy-Transformers/HiT-MiniLM-L12-WordNetNoun. [read]

**Word specificity norms**
- Italian norms: about 1,000 words by best-worst scaling. Low correlation with WordNet-based specificity and with concreteness, so the two are separate dimensions. [snippet] — [Bolognesi & Caselli 2023](https://link.springer.com/10.3758/s13428-022-01974-6)
- English counterpart on the ANEW words. [snippet] — [Ravelli et al. 2024](https://link.springer.com/article/10.1007/s10339-024-01239-4)

**Concreteness in context**
- Predicting concreteness of a word in its sentence (CONcreTEXT, English, N=100): best tuned model Pearson .838 / Spearman .830; earlier best (ANDI) .834 / .833. A plain lookup in the Brysbaert norms already gives .759 / .752. [read] — [Wartena 2024](https://aclanthology.org/2024.konvens-main.9.pdf)
- The same paper: RoBERTa scores verbs such as "hit, kick, eat" too high when they do not mean a physical action, which is the figurative use we care about. The author suspects that agreement among raters caps the score. [read] — [Wartena 2024](https://aclanthology.org/2024.konvens-main.9.pdf)
- 5,814 verb-object expressions in English, German and Slovene, best-worst scaling; split-half reliability .92 for English. Best-worst and rating-scale methods agree only at Spearman .64, and they disagree most on abstract items (43 to 44% of pairs). Lower concreteness goes with figurative use. [read] — [Knupleš et al., TACL 2026](https://aclanthology.org/2026.tacl-1.54.pdf)
- Licence of that repository: [CC BY-NC 4.0](https://raw.githubusercontent.com/urbikn/multilingual-concreteness-vo/master/LICENSE). Data sits on a separate host named in the [README](https://raw.githubusercontent.com/urbikn/multilingual-concreteness-vo/master/README.md) (not checked). [read]
- Brysbaert norms (about 40,000 lemmas): [text file, 1.6 MB, file checked](https://raw.githubusercontent.com/ArtsEngine/concreteness/master/Concreteness_ratings_Brysbaert_et_al_BRM.txt); also [on Hugging Face](https://huggingface.co/datasets/StephanAkkerman/concreteness-ratings), where the uploader states MIT. That is the uploader's claim; I did not see the original licence. [read]

**Links to comprehension or quality**
- News summaries: specificity correlated negatively with content coverage (Pearson -.16, p = .0006), while summaries with the best linguistic quality were more specific. More specific is not simply better. [read] — [Louis & Nenkova 2011](https://aclanthology.org/W11-1605.pdf)
- Dialogue: training data filtered by specificity gave replies preferred for informativeness over length filtering (38.9% vs 29.0%, 32.1% ties). [read] — [Ko et al.](https://arxiv.org/pdf/1811.05085)
- Concreteness (ease of imagery) was the variable most related to comprehensibility and recall in Sadoski and colleagues' text studies. [snippet] — [search result for the 1993 study](https://www.bohrium.com/paper-details/concreteness-effects-in-text-recall-dual-coding-or-context-availability/812099592496611328-7455)

### Inferences
- "Endpoint surface" and "gate" are fairly concrete words used abstractly, so a static concreteness lookup would miss them. A context model could help, but the gain over lookup is about .08 on 100 sentences, which is thin evidence.
- Technical identifiers and numbers raise specificity scores. A sentence can be full of identifiers and still hide the one thing the reader needs, so a sentence score can mask an opaque phrase.

### Gaps
- No study found that ties automatic specificity or concreteness scores to comprehension of technical documentation. The documentation study says explicitly that it does not measure documentation quality.
- Norm files for the Bolognesi/Ravelli specificity ratings and CONcreTEXT: location and licence not confirmed (hosts blocked).

## Vagueness, ambiguity and underspecification detection: span data, scores, human agreement

### Takeaway
Context matters decisively: a per-word classifier finds most vague words but at 11% precision, while a context model triples the F1. Current LLMs recognise that something is vague but flag clear text about as often, and dictionary methods reach about 59% precision at best on average.

### Cited Findings

**Privacy policies**
- Lebanoff & Liu 2018: 133,000 words in 4,500 sentences, 5 crowd workers each. Same word label everywhere: P 11.30, R 78.15, F1 19.71. Context-aware BiLSTM: P 68.39, R 53.57, **F1 60.08**. [read] — [paper, Table 4](https://arxiv.org/pdf/1808.06219)
- Nouns are 47.64% of the missed vague words. Sentence-level classes: best F1 52.34; the "vague" and "extremely vague" classes were hardest. [read] — [Tables 6 and 7](https://arxiv.org/pdf/1808.06219)
- Agreement: 47.2% of sentences have the same score from 3+ of 5 workers. Words picked by one worker only were dropped; of the rest, 46.1% were picked by 3+. The authors chose not to report kappa. [read] — [same paper](https://arxiv.org/pdf/1808.06219)
- Download link in the paper: loganlebanoff.github.io/data/vagueness_data.tar.gz. Host blocked here, so existence and licence are unconfirmed. [read for the link]

**Weasel words and hedges**
- CoNLL-2010 adopts Wikipedia's definition of a weasel word: it "creates an impression that something important has been said, but what is really communicated is vague, misleading, evasive or ambiguous". Best cue-level F1: 36.5 (P 63.0, R 25.7) on Wikipedia against 81.3 for hedge cues in biology papers. [read] — [Farkas et al. 2010](https://aclanthology.org/W10-3001.pdf)

**Requirements engineering**
- Femmer et al., dictionary and grammar rules for "requirements smells": average precision 59%, recall 82%, high variation. Inter-rater kappa on false positives .53, then .72 after discussion. Practitioners found it useful, but "some smells were not clearly distinguishable". [read] — [paper](https://arxiv.org/pdf/1611.08847)
- Paska (2023) reports 89% precision and recall on its own, different set of smells. [snippet] — [arXiv 2305.07097](https://arxiv.org/pdf/2305.07097)
- Ten OpenAI and Anthropic models against an expert ground truth (INCOSE criteria): the best Anthropic model finds a median 47% of expert issues and wrongly flags 11%. Median F1 .40 (Claude Opus 4.7) and .43 (GPT-5). Newer models are not reliably better. Flagging nothing would score 74% accuracy. [read] — [Shefa et al. 2026](https://arxiv.org/pdf/2609.03230)
- Orchid (ASE 2026): 1,304 coding tasks rewritten with lexical, syntactic, semantic and vagueness ambiguity. Precision is about 50% for nearly all models; recall for vagueness is 80 to 100% outside CodeLlama. Claude-3.5: P 51.3, R 98.8 on the HumanEval part. [read] — [Yang et al., Table 6](https://arxiv.org/pdf/2604.21505)
- Ambiguous wording also degrades the generated code and makes repeated generations disagree: conflict rate 14.09% to 28.29% for GPT-4 on the HumanEval part. [read] — [Table 5](https://arxiv.org/pdf/2604.21505)
- Orchid data: [Hugging Face, Apache-2.0](https://huggingface.co/datasets/SII-YDD/Orchid). Paired original and vague versions of each task. [read]
- ClarifySTL, vagueness in signal requirements: a tuned detector reaches F1 91.0 / 91.6 / 90.4 on three sets; prompted frontier models 54 to 72; non-expert humans 79.5 / 82.2 / 80.4. Training data are synthetic perturbations of the same kind, so the score is probably optimistic. [read] — [Table 5](https://arxiv.org/pdf/2605.01209)
- Industrial study (ICSME 2025): ten in-context examples improved classification of ambiguous requirements by 20.2% on average over none. [snippet] — [Bashir et al.](https://www.ipr.mdu.se/publications/7221-Requirements_Ambiguity_Detection_and_Explanation_with_LLMs__An_Industrial_Study)
- James Webb telescope requirements: judging sentences one at a time gives many false positives on well-written requirements; adding project context reduces them. [snippet] — [Cambridge/DESIGN 2026](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E3685BED3A8F7EC801E42CA699D392A7)

**Underspecified sentences and queries**
- DUST: 2,123 underspecified sentences with more specified partners. Mistral 7B identified the underspecified one with .74 accuracy, Llama 2 .65, GPT-2 .53. Models did better when words were more concrete. Interpreting them in natural prompts worked worse than identifying them. [read] — [Wildenburg et al. 2024](https://arxiv.org/pdf/2402.12486); licence [CC BY-NC-SA](https://raw.githubusercontent.com/frank-wildenburg/DUST/main/README.md)
- VagueBench (November 2026): takes a complete query, splits it into units of intent and detail, then removes units to create vague versions with known missing content. Human agreement on units: kappa .87; LLM against humans .83 and .81. [read] — [Zhang et al.](https://arxiv.org/pdf/2611.01878)
- UNDER: 855 questions labelled underspecified or not; best classifier .71 accuracy, .70 macro F1. [snippet] — [arXiv 2602.11938](https://arxiv.org/pdf/2602.11938)

### Inferences
- The 19.7 against 60.1 result is the clearest published argument against a word list: vagueness is a property of a word in its sentence.
- In Orchid's Table 6 the four levels sum to 100%, so "localization" counts only answers that stop there. Adding "tackling" gives the share that found the right source: for Claude-3.5 on vagueness about 70% (7.9 + 62.2) on HumanEval and 35% (4.3 + 30.5) on BigCodeBench. The paper's "rarely exceeding 23%" understates how often the source was found. The real failure is precision.
- Two data recipes transfer well: (1) degrade clear text by removing known units, as VagueBench and Orchid do, which gives exact labels for what is missing; (2) ask whether repeated readings by a model disagree, as Orchid's conflict rate does. Synthetic degradation will not match natural LLM opacity by itself, so a natural test set is needed.
- Agreement is much higher when annotators judge "is this unit of information present?" (.87) than when they judge "is this vague?" (roughly .1 to .5). That is a strong hint for the annotation question to use.

### Gaps
- No span-level agreement figures found for requirements ambiguity.
- Legal vagueness: no annotated English benchmark found in this pass.
- A Hugging Face model named [Jaki01/vagueness-detection-large](https://huggingface.co/Jaki01/vagueness-detection-large) exists, but its card is an empty template: no data, scores or licence. Do not rely on it. [read]

## Metaphor detection in context, conventional technical metaphors, and effects on comprehension

### Takeaway
Supervised encoders reach F1 of about 72 to 74 on VUA-20, and prompted small or mid-size LLMs are far below that. The systems label ordinary dead metaphors as metaphor by design, while LLMs tend to miss conventional ones, so metaphor detection neither isolates nor ranks opaque uses such as "gate" or "surface".

### Cited Findings

**Supervised models**
- MelBERT: F1 78.5 (VUA-18), 72.3 (VUA-20), 73.9 with bagging. By genre on VUA-18, academic prose is easiest (83.9); by part of speech, nouns are weakest in recall (66.5; F1 70.7). [read] — [Choi et al. 2021](https://arxiv.org/pdf/2104.13615)
- DeBERTa-large on VUAM: F1 73.79, P 79.95, R 68.50, token-level, Apache-2.0, ready to download. [read] — [HiTZ model card](https://huggingface.co/HiTZ/deberta-large-metaphor-detection-en)
- Cross-dataset transfer is weak: on balanced 300-item samples MelBERT got 77.88 (MOH-X) and 62.36 (TroFi). [read] — [Lin et al. 2024, Table II](https://arxiv.org/pdf/2412.17332)

**LLMs**
- DMD prompts GPT with dictionary senses plus hints from MelBERT: F1 86.06 / 70.43 (GPT-3.5) and 91.71 / 73.73 (GPT-4o) on those MOH-X / TroFi samples. Zero-shot GPT-3.5: 66.43 / 58.58. These are verb-only, balanced sets, so easier than running text. [read] — [Lin et al. 2024](https://arxiv.org/pdf/2412.17332)
- Following the MIPVU manual procedure step by step with Llama 3.1, GPT-4o-mini and Mistral-Small: F1 15 to 43 on VUA, against 64 for MelBERT in the same table. [read] — [Reimann & Scheffler 2025](https://aclanthology.org/2025.analogyangle-1.2.pdf)
- Full-text identification with a custom codebook (94 texts, human kappa .85): fine-tuned GPT-4.1 mini median F1 .79, o3 with prompting .75, zero-shot o3 .73. [read] — [Fuoli et al. 2025](https://arxiv.org/pdf/2509.24866)
- The same paper cites GPT-4 at F1 30.4 at best on conventional metaphors in VUA (Liang et al. 2025). [read as a citation]

**Conventional metaphors**
- "Degree of conventionality" was the largest single reason for misses in Fuoli et al.: 59 of 189 false negatives, against 12 of 129 false positives. Personification was also missed. [read] — [Fuoli et al., Table 4](https://arxiv.org/pdf/2509.24866)
- Reimann & Scheffler also report "heavily conventionalized" words such as "make" among the most common misses. [read] — [paper](https://aclanthology.org/2025.analogyangle-1.2.pdf)

**Novel metaphor**
- Language-model surprisal correlates with human novelty ratings on VUA at Spearman up to .50 (AUC .84); smaller models do better than larger ones. [read] — [Momen et al., EACL 2026](https://arxiv.org/pdf/2601.02015)
- The follow-up finds that plain word frequency does better: Spearman .66, AUC .90. [read] — [The Frequency Confound](https://arxiv.org/pdf/2605.06506)
- Novelty scores exist for 15,155 metaphoric words, 353 of them novel at the .5 cut. [snippet] Copies: [CreativeLang/ukp_novel_metaphor](https://huggingface.co/datasets/CreativeLang/ukp_novel_metaphor) (no licence stated), [omarmomen/metaphor-novelty](https://huggingface.co/datasets/omarmomen/metaphor-novelty) (MIT, empty card). [read]

**Data**
- VUA-20: [CreativeLang/vua20_metaphor](https://huggingface.co/datasets/CreativeLang/vua20_metaphor), card states CC BY 2.0. That is the uploader's label; the VU corpus licence was not checked. [read]

**Software engineering**
- "Shedding Light on Software Engineering-specific Metaphors and Idioms" (ICSE 2024) covers figurative language in GitHub comments. Tuning on it improved emotion, incivility and bug-priority classification by 6.66%, 7.07% and 3.71% on average. It does not detect metaphors or measure comprehension. [read] — [Imran et al.](https://arxiv.org/pdf/2312.10297)

**Comprehension**
- 510 readers, three environmental concepts: metaphors slightly raised perceived comprehensibility, with no effect on actual comprehension. [snippet] — [VU Amsterdam record](https://research.vu.nl/en/publications/the-differential-effects-of-metaphor-on-comprehensibility-and-com/)
- Jaeger & Wiley (2015): readers of a metaphorical science text scored lower on tests. Jaeger et al. (2016): metaphors interleaved through the text helped, metaphors only at the start did not. [snippet, cited second-hand] — [JCOM 2025 article](https://jcom.sissa.it/article/pubid/JCOM_2404_2025_A01/)

### Inferences
- "Feels clear but is not understood better" is the metaphor finding most relevant to us: reader ratings of clarity alone would miss such cases. A comprehension question is a safer label.
- VUA marks "thread", "stack" or "branch" as metaphorical in principle, although developers read them without trouble. The useful question is whether the mapped referent is recoverable, not whether the word is a metaphor.
- Frequency beating surprisal on novelty fits the caller's report that surface features fail on real cases: a novelty score is largely a frequency score, and "gate" or "knob" is not rare.

### Gaps
- No evaluation found of metaphor detectors on software documentation, and none on conventional technical metaphors as a class.
- No experiment found on metaphor and comprehension in software documentation.

## Noun compounds: transparency norms, interpretation of new compounds, and telling interpretable from opaque

### Takeaway
Models can paraphrase rare compounds acceptably (83.8% for GPT-3), but choosing the right relation for new ones stays around 50 to 66%. No dataset found contains a class "readers cannot tell what this means", so the question of telling interpretable from opaque new compounds is still open.

### Cited Findings

**Compositionality and transparency norms**
- Reddy et al. 2011: 90 compounds, about 30 judgments per task. Average Spearman between annotators .522 for the whole phrase, .570 and .616 for the constituents. [read] — [paper](https://aclanthology.org/I11-1024.pdf)
- Cordeiro et al. 2019: distributional models reach Spearman .812 on the Reddy set. Agreement among those who rated the full Portuguese set: alpha .44 for the whole compound. [read] — [paper](https://aclanthology.org/J19-1001.pdf)
- LADEC: over 8,000 English compounds with ratings of meaning retention and predictability, as CSV and Stata files at the University of Alberta; the licence text was not visible. [snippet] — [ERA record](https://era.library.ualberta.ca/items/dc3b9033-14d0-48d7-b6fa-6398a30e61e4), [paper](https://link.springer.com/article/10.3758/s13428-019-01282-6)

**Interpretation and paraphrase**
- Coil & Shwartz 2023: GPT-3 paraphrases judged acceptable for 95.64% of known compounds and 83.81% of rare or new ones; human paraphrases of the latter 73.33%. [read] — [paper, Table 4](https://arxiv.org/pdf/2305.10568)
- Their test of rare compounds kept only those "for which we could come up with a plausible interpretation". Opaque ones were removed by design. [read] — [Section 4.1](https://arxiv.org/pdf/2305.10568)
- 97% of word sequences copied from the web were in correct paraphrases for known compounds, but 80% for new ones. [read] — [same paper](https://arxiv.org/pdf/2305.10568)
- Rambelli et al. 2024, nine relations as multiple choice. New compounds: Mistral-7B .578 (same head) and .469 (same modifier), one-shot; Llama-2 .156 and .141; Falcon .047 and .079. Compounds with concrete referents were easier. [read] — [paper, Table 7](https://aclanthology.org/2024.acl-long.637v2.pdf)
- Ye et al., EMNLP 2025, same new-compound sets, three-shot. GPT-4o: 61.3 and 52.8. With event-based descriptions of each relation: 66.4 and 58.3. Weakest relations were purpose and topic, which omit the implied event. [read] — [paper, Tables 3 and 4](https://aclanthology.org/2025.emnlp-main.1315.pdf)
- Shwartz & Dagan 2018 code for paraphrasing: [vered1986/panic](https://raw.githubusercontent.com/vered1986/panic/master/README.md); no LICENSE file at the root. [read]

**Plausibility of unseen compounds**
- Dhar & van der Plas 2019: attested later compounds against ones with a randomly replaced noun. Best accuracy 84.69%. Raters scored "service ramp" 4 and "funeral fish" 0. [read] — [paper, Tables 2 and 3](https://aclanthology.org/W19-5105.pdf)

### Inferences
- Random corruption ("funeral fish") is not what LLMs write. "Endpoint surface" is topically coherent and would probably pass a plausibility model. This is a prediction, not a tested result.
- A model's own fluent paraphrase is not evidence that a reader understands: models outperform people at this task, so "the LLM can explain it" will under-flag. Better signals would be disagreement among several sampled paraphrases, or a check of the paraphrase against the document.
- The purpose and topic relations fail because the event is left out. That matches "design contract" and "endpoint surface", where the missing verb is exactly what the reader needs.

### Gaps
- No detector of uninterpretable new compounds, and no scores for one, found.
- The repository named in Coil & Shwartz (jordancoil/noun-compound-interpretation) returned 404 for a README and LICENSE at the root of main and master; the repository itself was not confirmed either way.

## Nominalization, light verbs, "zombie nouns" and personified subjects: measured effects on comprehension

### Takeaway
Evidence is thin, old and mixed: one study reports better recall with fewer nominalizations, one eye-tracking study finds no effect of such edits, and legal-language work blames center-embedding most. Everything in this section comes from search snippets, because the papers sit on blocked hosts.

### Cited Findings
- Spyridakis & Isakson (1998): recall of important ideas was better for a text with fewer nominalizations, as cited by Balling. [snippet, second-hand] — [Balling manuscript](https://research-api.cbs.dk/ws/files/57294517/laura_winther_balling_no_effect_acceptedmanuscript.pdf)
- A study of the advice to replace nominalizations by verbs (probably the same one; authors not shown) reports a benefit for native speakers, while nominalized text "may work quite well" for non-native speakers. [snippet] — [adlr record](https://katalog.adlr.link/Record/ai-49-aHR0cDovL2R4LmRvaS5vcmcvMTAuMjE5MC8wMWhkLW1odTEtcW54OS1yM3ll)
- Balling's eye-tracking study of common writing advice found no effect on comprehension and suggests that cohesion and coherence matter more than single constructions. [snippet] — [Balling manuscript](https://research-api.cbs.dk/ws/files/57294517/laura_winther_balling_no_effect_acceptedmanuscript.pdf)
- Legal text (Martínez, Mollica & Gibson 2022): center-embedding had the largest effect on difficulty, and unnecessary jargon also contributed; passive voice did not hurt. [snippet] — [MIT News](https://news.mit.edu/2022/legal-writing-understanding-0307), [DSpace record](https://dspace.mit.edu/handle/1721.1/148805)
- Inanimate subjects of action verbs slow reading, though the sentence can still be understood. The cost depends on sentence structure, and natural forces behave like animate subjects. [snippet] — [Lowder & Gordon 2012](https://petercgordon.web.unc.edu/wp-content/uploads/sites/17516/2018/08/LowderGordon-JML-2012.pdf), [2015](https://petercgordon.web.unc.edu/wp-content/uploads/sites/17516/2018/08/LowderGordon-Cognition-2015.pdf)

### Inferences
- A rule that flags nominalizations or personified subjects as such has weak support as a comprehension measure. Balling's explanation (cohesion) again points to recoverable reference rather than word form.

### Gaps
- No experiment found on light verbs, on "zombie nouns" under that name, or on personified software components as subjects ("the gate refuses", "UIs present").
- Effect sizes for all studies above: not seen.

## Measured differences between LLM and human text, 2023 to 2026

### Takeaway
Two differences are well measured: LLMs use nominalizations at 1.5 to 2.1 times the human rate, and their essays make more generic statements. I found no direct 2023 to 2026 comparison of concreteness or sentence specificity, and nothing on technical documentation.

### Cited Findings
- Nominalizations at 1.5 to 2 times the human rate in instruction-tuned models; GPT-4o 2.1 times (Cohen's d = 1.23). GPT-4o also uses present participial clauses 5.3 times as often (d = 1.38). [read] — [Reinhart et al., PNAS 2025](https://arxiv.org/pdf/2410.16107)
- Genericity, 61,600 argumentative essays (ACL 2026): human texts peak at scores of .5 to .6, LLM texts at .7 to .8; the pattern holds for models up to GPT-5.2. Adult expert essays also peak at .5 to .6. [read] — [Fomsgaard et al.](https://aclanthology.org/2026.acl-long.1521.pdf)
  - The clause classifier behind it has F1 .841 for genericity. The text score correlates with human ratings of "how specific is the text" at Kendall's tau .41, with 80% overlap among the 20 most generic texts. [read]
  - Code: [MIT](https://raw.githubusercontent.com/SorenKF/general_machines/main/LICENSE). Data on Zenodo, [10.5281/zenodo.19594487](https://doi.org/10.5281/zenodo.19594487) (not checked). [read]
- Scientific abstracts by GPT-4o, Llama 3.1 and Qwen 2.5: LLMs favour nouns, compounds and dense noun phrases; humans use more function words and vary more in syntax. [read] — [Bagdasarov & Alves 2025](https://aclanthology.org/2025.lm4dh-1.4.pdf)
- That paper cites Liao et al. (2023) for more general vocabulary and lower specificity in LLM text in specialised registers. [read as a citation, original not opened] — [same paper](https://aclanthology.org/2025.lm4dh-1.4.pdf)
- Counter-evidence: ChatGPT narratives scored higher in word concreteness than texts by Chinese intermediate learners of English (2023). The comparison group is learners, not professionals. [snippet] — [arXiv 2303.11812](https://arxiv.org/pdf/2303.11812)

### Inferences
- The genericity classifier works at clause level, in context, with MIT-licensed code, and tracks human specificity ratings moderately. It is a candidate feature, though it was trained on news and Reddit and tested on essays.
- Nominalization separates LLM from human text clearly but has little support as a cause of incomprehension. It can indicate authorship; it should not serve as an opacity label.

### Gaps
- No 2023 to 2026 study found that measures Brysbaert-style concreteness or Speciteller-style specificity in LLM against professional human prose.
- No study found on READMEs, design documents or docs by LLMs against humans.

## Blocked sources

All failed because this session's network settings do not allow the host. I did not try other routes.

| Host | What it holds | Why it matters |
|---|---|---|
| link.springer.com | Specificity norms (Bolognesi & Caselli; Ravelli et al.), LADEC paper | agreement figures, correlations with reading times, data links and licences |
| loganlebanoff.github.io | Lebanoff & Liu vagueness corpus (vagueness_data.tar.gz) | **highest value**: the only word-level vagueness labels in context found |
| pmc.ncbi.nlm.nih.gov | CONcreTEXT norms paper; open copies of the LADEC and specificity norm papers | concreteness-in-context data, licence |
| research-api.cbs.dk | Balling eye-tracking manuscript | the direct test of nominalization advice |

Not requested, but needed to finish the open points (they are outside the hosts named as open):

| Host | What it holds |
|---|---|
| era.library.ualberta.ca | LADEC data files and licence |
| petercgordon.web.unc.edu | Lowder & Gordon on inanimate subjects |
| dspace.mit.edu | Martínez et al. on legal language |
| research.vu.nl, jcom.sissa.it | metaphor and comprehension experiments |
| www.cambridge.org | requirements ambiguity with project context (DESIGN 2026) |
| zenodo.org, osf.io | genericity data; Brysbaert norms (original); Rambelli et al. compound data |
| resources.urbikn.workers.dev | verb-object concreteness norms |

github.com web pages also refuse repositories that are not attached to the session (HTTP 403). Files were checked through raw.githubusercontent.com, which is open.
