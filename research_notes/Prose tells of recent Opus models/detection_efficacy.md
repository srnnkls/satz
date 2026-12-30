# Detection efficacy on recent frontier models, with emphasis on lightweight interpretable detectors

Compiled 2026-12-30. Conventions used on every number:

- **[S]** = read in the source text. **[X]** = taken from a search extract only; the page was blocked or not fetched. Treat [X] as a lead.
- **Vendor** = run or co-authored by a company whose detector is being scored. **Independent** = no such tie found. **Rival** = independent of the named vendor, but the authors promote a competing detector.
- TPR at a fixed FPR is quoted wherever the source gives it. AUROC and accuracy are flagged, because they hide behaviour in the low-FPR tail.
- Most 2026 items are preprints.

## 1. Which detectors work on Opus >= 4.5 and other recent models, and which degraded?

### Takeaway
Vendor tests put Pangram and GPTZero above 99% on every Opus version they list. Independent tests are few and lower: 76% on Opus 5 general output and 12–25% on Opus 5.5 passages written to match a scientific paper. Zero-shot likelihood detectors (Binoculars, Fast-DetectGPT) fail at low FPR in most recent tests, with student essays as an exception.

### Cited Findings

**Coverage by Opus version**

| Version | Independent result | Vendor result |
|---|---|---|
| Opus 4.5 | **Bag-of-words random forest** (section 2); zero-shot scores (TriBet) | GPTZero |
| Opus 4.6 | Zero-shot scores only (TriBet) | GPTZero; Pangram anecdote, no number |
| Opus 4.7 | Neural style embedding, AUROC only | **none found** |
| Opus 4.8 | **22 style features, logistic regression, Russian** (section 2); Epoch AI benchmark, pooled with two other models | Pangram 4 and 4.1 |
| Opus 5 | HALO paper | Pangram, GPTZero |
| Opus 5.5 | SnapJudge paper (rival) | Pangram, GPTZero |
| Opus 5.6 | **none found** | Pangram 4.2 only |

**Table 1a. Results on named Claude Opus versions**

| Detector | Type | Model | Genre and length | FPR of the operating point | Detected | Run by | Source |
|---|---|---|---|---|---|---|---|
| Pangram 4.2 | neural | Opus 5.6 (n=11,598) | LMSYS chat prompts | .0107% on 1M FineWeb docs | 99.2% [S] | Vendor | [Pangram 4.2 card](https://www.pangram.com/research/model-card/pangram-4-2) |
| Pangram 4 | neural | Opus 5.5 | Arena prompts, mean 640 words | vendor default | 997/1000 AI, 2 mixed, 1 human [S] | Vendor | [Pangram blog, Sep 2026](https://www.pangram.com/blog/can-pangram-detect-opus-5-5) |
| GPTZero 5.0b / 4.11b | neural | Opus 5.5 (n=4,710) | mixed vendor set | vendor default | 99.83 / 99.34% [S] | Vendor | [GPTZero report, Table 5](https://arxiv.org/abs/2602.13042) |
| Pangram 4 | neural | Opus 5.5 | math-paper **proofs**, LaTeX; regenerated in the paper's style | vendor labels | **12.2%** AI or mixed (0.0% AI) [S] | Rival | [SnapJudge, Table 16](https://arxiv.org/abs/2610.21062) |
| Pangram 4 | neural | Opus 5.5 | math-paper **prose**, LaTeX | vendor labels | **25.0%** AI or mixed (12.0% AI) [S] | Rival | [SnapJudge, Table 16](https://arxiv.org/abs/2610.21062) |
| SnapJudge, never saw the model | neural | Opus 5.5 | same, proofs / prose, LaTeX | .005% | 42.9 / 41.5% [S] | Own detector | [SnapJudge, Table 16](https://arxiv.org/abs/2610.21062) |
| SnapJudge, retrained with 881 Opus 5.5 passages | neural | Opus 5.5 | same | .005% | 68.4 / 42.0% [S] | Own detector | [SnapJudge, Table 16](https://arxiv.org/abs/2610.21062) |
| Pangram 4 | neural | Opus 5 | four benchmarks (creative, factual, instruction, health), ~500 words | vendor labels | **76%** AI + 7% mixed [S] | Independent | [HALO, Table 4](https://arxiv.org/abs/2609.31876) |
| Pangram 3.3.2 | neural | Opus 5 | same | vendor labels | 78% AI + 6% mixed [S] | Independent | [HALO](https://arxiv.org/abs/2609.31876) |
| EditLens (open) | neural | Opus 5 | same | default | 55% [S] | Independent | [HALO](https://arxiv.org/abs/2609.31876) |
| Binoculars | zero-shot | Opus 5 | same | threshold .854 | **0%** [S] | Independent | [HALO](https://arxiv.org/abs/2609.31876) |
| Pangram 3.3.2 → 4 | neural | Opus 5 | Arena-style prompts | .0539% → .0041% | miss rate .585% → .195% [S] | Vendor | [Pangram 4 report](https://arxiv.org/abs/2607.27183) |
| Pangram 4.1 | neural | Opus 5; Opus 4.8 | vendor set | .0090% on 781,981 docs | miss rate .145%; .215% [S] | Vendor | [Pangram 4.1 card](https://www.pangram.com/research/model-card/pangram-4-1) |
| GPTZero 5.0b / 4.11b | neural | Opus 5 (n=5,664) | vendor set | vendor default | 99.89 / 99.51% [S] | Vendor | [GPTZero report](https://arxiv.org/abs/2602.13042) |
| Pangram 3.3.2 → 4 | neural | Opus 4.8 | Arena-style prompts | as above | miss rate .885% → .235% [S] | Vendor | [Pangram 4 report](https://arxiv.org/abs/2607.27183) |
| GPTZero 5.0b / 4.11b | neural | Opus 4.6 (n=8,857) | vendor set | vendor default | 99.28 / 98.78% [S] | Vendor | [GPTZero report](https://arxiv.org/abs/2602.13042) |
| GPTZero 5.0b / 4.11b | neural | Opus 4.5 (n=129,751) | vendor set | vendor default | 99.73 / 99.52% [S] | Vendor | [GPTZero report](https://arxiv.org/abs/2602.13042) |
| Linear SVM on LUAR style embeddings | neural features | Opus 4.7, imitating a named writer from one sample (324 drafts, mean 165 words) | everyday writing tasks | AUROC only | AUROC .952 [.944, .960]; length alone .517 [S] | Independent | [AI-text arms race, Table 5](https://arxiv.org/abs/2605.02620) |
| Fast-DetectGPT score | zero-shot | Opus 4.6; Opus 4.5 | Olympic news items | AUROC only | AUROC .89; .87 [S] | Independent | [TriBet, Table 2](https://arxiv.org/abs/2612.09335) |
| Binoculars score | zero-shot | Opus 4.6; Opus 4.5 | Olympic news items | AUROC only | AUROC .83; .80 [S] | Independent | [TriBet, Table 9](https://arxiv.org/abs/2612.09335) |
| Fast-DetectGPT score | zero-shot | Opus 4.6; Opus 4.5 | student essay chunks | AUROC only | AUROC 1.00; 1.00 [S] | Independent | [TriBet, Table 6](https://arxiv.org/abs/2612.09335) |

**Table 1b. Results on other recent models**

| Detector | Type | Model | Genre | FPR | Detected | Run by | Source |
|---|---|---|---|---|---|---|---|
| Pangram 4, own labels / recalibrated | neural | Claude Sonnet 5 | math proofs, text | .1% when recalibrated | 35.1 / 75.7% [S] | Rival | [SnapJudge, Table 11](https://arxiv.org/abs/2610.21062) |
| Binoculars; Fast-DetectGPT | zero-shot | Claude Sonnet 5 | math proofs, text | .1% | 0.0; 0.0% [S] | Rival | [SnapJudge](https://arxiv.org/abs/2610.21062) |
| Binoculars; Fast-DetectGPT; RADAR | zero-shot / trained | GPT-6 Luna | arXiv paragraphs | 5% | 2.4; 2.3; 5.4% [S] | Independent | [SciDet-Bench](https://arxiv.org/abs/2612.35160) |
| LLM-DetectAIve (best open system there) | neural | GPT-6 Luna | arXiv paragraphs | 5% | 58.1% [S] | Independent | [SciDet-Bench](https://arxiv.org/abs/2612.35160) |
| Pangram, version current in March 2026 | neural | GPT-5.4 | arXiv abstracts | vendor labels | 34.0% AI or assisted; near-perfect on older models [S] | Independent (API credits from Pangram) | [Moving Target](https://arxiv.org/abs/2606.25152) |
| Fine-tuned RoBERTa trained on past versions only | neural | GPT-5; Muse-Glimmer | PNAS abstracts, rewritten | 1% | 26.6; 3.8% [S] | Independent | [LLM turnover](https://arxiv.org/abs/2610.11599) |
| Binoculars | zero-shot | mostly GPT-5.4/5.5, obfuscated | essays, news, fiction | 12.5% | 58.6% [S] | Independent | [PAN 2026 overview](https://ceur-ws.org/Vol-4283/paper386.pdf) |
| GPTZero 5.0b; Pangram 4; Binoculars; Fast-DetectGPT | mixed | Opus 4.8, GPT-5.5, Gemini 3.1 Pro pooled (n=594) | science, blogs, fiction; includes 5-shot author imitation | .20; .00; .00; 23.64% | 98.8; 97.1; 10.4; 48.0% [S] | Vendor (GPTZero), third-party data | [GPTZero report, Table 1](https://arxiv.org/abs/2602.13042) |
| Pangram 3.3.2; GPTZero (May 2026) | neural | same benchmark, author-imitation half | same | 0 human texts flagged | miss rate 10.1; 10.8% [X] | Independent | [Epoch AI](https://epoch.ai/data-insights/ai-detectors-false-negatives) |
| Opus 5.5 as zero-shot judge; Pangram 4.1 | LLM; neural | 24 benchmarks pooled | prose | .10; .00% | 93.0; 96.7% [S] | One author is at Pangram Labs | [Frontier models, one text](https://arxiv.org/abs/2611.26216) |

**What degraded, and by how much**
- Fast-DetectGPT fell from AUROC .989 on claude-3-haiku to .908 on claude-sonnet-4-6 in one fixed setup [S] — [SurfacePrint](https://arxiv.org/abs/2611.35225).
- Binoculars recalls 44.6% of Llama-3.1-8B text but 2.4% of GPT-6 Luna text at 5% FPR in one setup [S] — [SciDet-Bench](https://arxiv.org/abs/2612.35160).
- RoBERTa detectors frozen at GPT-4 catch at most .6% of every OpenAI version from GPT-5 on, at 1% FPR [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- Pangram's GPT-5.4 gap closed after version 3.3.2 in May 2026. Pangram had reported 99.5% recall on GPT-5.4 at the time of the 34% result; the authors suggest length and out-of-distribution prompts as reasons [S] — [Moving Target](https://arxiv.org/abs/2606.25152).
- Pangram says users reported false negatives "with Claude Opus 4.6 specifically", fixed by adding Opus 4.6 training data; no figure given [S], vendor — [Pangram 3.2 blog](https://www.pangram.com/blog/introducing-pangram-3-2).

**Genre explains much of the vendor/independent gap**
- Pangram 4's mean AI score on Opus 5 output was 1.000 for creative writing, 1.000 for health answers, .965 for instruction following and **.130 for grounded factual answers** [S] — [HALO](https://arxiv.org/abs/2609.31876).
- Pangram's own card reports a 23% miss rate on held-out AI legal opinions, and says creative-writing misses fell from 48% (4.1) to .3% (4.2) [S], vendor — [Pangram 4.2 card](https://www.pangram.com/research/model-card/pangram-4-2).
- Pangram lists math-dominated text, templated writing, manuals and Markdown as out of scope [S], vendor — [Pangram 4.1 card](https://www.pangram.com/research/model-card/pangram-4-1).
- Private-text benchmark by Vals AI: Opus 5.5 as judge 98.38% balanced accuracy, Pangram 4 93.93%, GPTZero 78.14% (100% of human texts right, 56.3% of AI rewrites caught) [X]; secondary sources disagree on exact scores — [Vals AI](https://www.vals.ai/blogs/ai-detection-benchmark).

### Inferences
- The vendor numbers come mostly from chat prompts with no reference text. The independent failures come from text written to fit a surrounding human document or a factual source. That second condition is closer to "told to sound human".
- Table 16 of SnapJudge has 100 passages per cell, so each Opus 5.5 figure carries a margin of roughly ±6–10 points (my arithmetic). The gap to 99% is far larger than that.
- Zero-shot scores are not usable as a general signal, but the essay result shows that they still separate human student prose from Opus 4.5/4.6. Human baseline and genre matter more than the generator there.

### Gaps
- No independent result for Opus 5.6. No vendor result for Opus 4.7. No independent TPR at a fixed FPR for Opus 4.6 or 4.7, and none for a neural detector on Opus 4.5.
- No Ghostbuster result on 2025–26 models found, and no RADAR result on any Opus version.
- No 2026 update of the University of Chicago audit found. Epoch AI and Vals AI pages were blocked; their figures stay [X].
- GPTZero's paper does not break the Epoch AI rows down by model.

## 2. How well do interpretable-feature classifiers do on 2025–26 models?

### Takeaway
Two independent studies test interpretable features on Opus. Word counts alone recognise 96% of Opus 4.5 product reviews at a 3–5% human error rate, with genre and task matched. A 22-feature model reports 100% on Opus 4.8 at 1% FPR, but its human texts come from other genres; **in the one genre that has both human and machine text, which was unseen in training, it catches 3%.** Nobody has published such a test on Opus 5, 5.5 or 5.6.

### Cited Findings

**The two results on Opus >= 4.5** (both independent preprints)

*Opus 4.5, words only* — [Can LLMs impersonate authors?, Fig. 12](https://arxiv.org/abs/2611.05771) [S; cell values read off the figure]
- Task: write a 600–900-word product review in the style of a named human reviewer, given about 2,100 words of that person's reviews. Six LLMs, 100 authors, folds split by author.
- Random forest on bag-of-words (unigrams and bigrams, punctuation removed except apostrophes), seven classes. Opus 4.5 (`claude-opus-4-5-20251101`) is labelled correctly **96%** of the time and called human 3%. With TF-IDF: 95% and 2%.
- Human reviews are kept as human 97% (words) and 95% (TF-IDF), so the human error rate is about 3–5%. No lower operating point is reported. The 100 human authors were picked for a very consistent personal style, so they are not a random sample.
- Word features match a neural style embedding (overall .867 and .868 against .865). For Opus the words do better (96% against 89%).
- Gemini 3 Pro is much harder: 25–26% pass as human. The paper shows that it copies phrases from the samples.
- The heaviest features are contractions and pronouns: "I've", "it's", "don't", "I'm", "The", "It". Several contractions appear twice in the ranking.

*Opus 4.8, 22 style features* — [Russian production-conditions study, Tables 4 and S5](https://arxiv.org/abs/2611.05385) [S]
- 1,079 machine texts (270 each from Opus 4.8, GPT-5.5 and DeepSeek V4 Pro, 269 from Nemotron 3; 1,200–1,800 words requested) against 803 human texts from before 2022. **Russian only.** Logistic regression.

| Held out from training | AUROC | TPR at 1% FPR |
|---|---|---|
| All Anthropic texts (**Opus 4.8**) | 1.0000 | **100%** |
| OpenAI; DeepSeek; NVIDIA | .997; .996; .990 | 95.2; 92.2; 88.5% |
| Plain brief | .999 | 98.6% |
| Strict editorial brief | 1.000 | 100% |
| **Brief that asks to avoid machine-text features** | .978 | **65.2%** |
| Genre: analytics; commercial | .999; .997 | 98.6; 97.5% |
| **Genre: SEO articles** | .943 | **3.1%** |

- **Genre confound.** Machine texts are analytics, commercial and SEO. Human texts are SEO, prose, science, news and translation. In every row except the last, the human side is the same 392 science, news and translation texts, so the classifier compares different genres (my reading of the counts in Tables 1, 5 and S5). SEO is the only genre with both classes.
- Median FPR at the default threshold is 3.8%, with a maximum of 31.0% on the SEO genre.
- The authors warn against reading this as authorship detection. A classifier that sees only the source identifier reaches a median AUROC of 1.0000, and four formatting features alone reach .978.
- Removing emphasis markup, with the wording unchanged, flipped a confident machine verdict to human.

**Table 2. Other interpretable classifiers**

| Features and model | Test text | Matched to training? | FPR | Result | Source |
|---|---|---|---|---|---|
| 14 stylometric, LR | 8 open-weight LLMs, 5 genres | yes | 1 / 5 / 10% | TPR **80.1** / 91.3 / 94.8 [S] | [Shan et al., EMNLP 2026](https://arxiv.org/abs/2608.27855) |
| same | GPT-5.4-mini; Gemini-3-Flash | per-model test | accuracy only | 78.6; 82.1% accuracy [S] | [Shan et al.](https://arxiv.org/abs/2608.27855) |
| Word log-likelihood ratio (no neural part) | PNAS abstracts, 23 versions | same version | 1% | median TPR **92.9%** [S] | [LLM turnover, S7.1](https://arxiv.org/abs/2610.11599) |
| same | GPT-5; Muse-Glimmer | past versions only | 1% | 4.4; 1.8% [S] | [LLM turnover](https://arxiv.org/abs/2610.11599) |
| Stylometric LR | 5 frontier models incl. Sonnet 5, math prose / proofs | yes | .1% | **.6 / 0.0%** [S] | [SnapJudge, Table 2](https://arxiv.org/abs/2610.21062) |
| Char 3–5-gram TF-IDF, LR | same | yes | .1% | 23.8 / 14.5% [S] | [SnapJudge](https://arxiv.org/abs/2610.21062) |
| Word 1–2-gram TF-IDF, LR | same | yes | .1% | 24.7 / 23.8% [S] | [SnapJudge](https://arxiv.org/abs/2610.21062) |
| Same three, in order | **Claude Sonnet 5** alone, prose / proofs | yes | .1% | .6/0.0; 8.8/18.3; 10.7/25.2% [S] | [SnapJudge, Table 11](https://arxiv.org/abs/2610.21062) |
| 97 formatting and whitespace features, random forest | claude-sonnet-4-6 | yes, trained on all 17 generators | AUROC only | .997; .968 with whitespace removed [S] | [SurfacePrint](https://arxiv.org/abs/2611.35225) |
| 6,413 features (word + char TF-IDF + 20 stylometric), linear SVM | PAN 2026 **validation** | yes | — | AUROC **.998** [S] | [Team xlbn](https://ceur-ws.org/Vol-4283/paper418.pdf) |
| same system | PAN 2026 **test** (mostly GPT-5.4/5.5, obfuscated) | no | 2.8% | AUROC **.792**, TPR **32.9%** [S] | [PAN 2026 overview](https://ceur-ws.org/Vol-4283/paper386.pdf) |
| TF-IDF + hand-made linguistic features, LR | PAN 2026 test | no | **100%** | AUROC .814; flags every human text at its own threshold [S] | [Overview](https://ceur-ws.org/Vol-4283/paper386.pdf); [Team MiPV](https://ceur-ws.org/Vol-4283/paper427.pdf) |
| TF-IDF top-1000, SVM (baseline) | PAN 2026 test | no | 6.9% | AUROC .711, TPR 34.9% [S] | [PAN 2026 overview](https://ceur-ws.org/Vol-4283/paper386.pdf) |
| 24 hand-made features, XGBoost / MLP | 5 open LLMs | yes | — | F1 .931 [S] | [AIDetx2](https://arxiv.org/abs/2612.00404) |
| same system | 10 texts from Grok, Claude (version not given), DeepSeek-V4, Gemini, GPT-5.6 Luna | no | 4 of 72 human blocks | **32 of 88** AI blocks caught [S]; exploratory | [AIDetx2, Table 9](https://arxiv.org/abs/2612.00404) |
| 30 linguistic features, SVC/XGB/RF/LR | PAN'25 | yes | 6.0–11.0% | F1 95.5–97.3 [S] | [XAI study](https://arxiv.org/abs/2603.23146) |
| same, tested on COLING | — | no | — | F1 67.2–76.6 [S] | [XAI study](https://arxiv.org/abs/2603.23146) |
| same, unseen generators | GPT-5.2; Gemini 3 Pro; DeepSeek V3.2 | no | see above | miss rate 23.3; .4; .8% (PAN-trained SVM) and 3.4; 18.4; 3.5% (COLING-trained RF) [S] | [XAI study](https://arxiv.org/abs/2603.23146) |
| Readability + stylometric only, XGBoost | RAID, older models | yes | — | F1 .871, vs .963 with neural and curvature scores added [S] | [NotAI.AI](https://arxiv.org/abs/2603.05617) |
| Stylometric, random forest | 36 ChatGPT-assisted student texts | same task | 22.2% (4 of 18) | AUROC .870; over repeated splits FPR 12.4–15.8%, misses 23.7–24.8% [S] | [GPT-assisted stylometry](https://arxiv.org/abs/2609.26687) |

All rows are independent of detector vendors; the SnapJudge rows are baselines run by authors promoting their own system.

**How many features, and which carry the weight**
- In the 14-feature model, lexical diversity is in the top five in 13 of 14 conditions and word entropy in 12 of 14. Burstiness, lexical density, word count and punctuation share follow [S] — [Shan et al.](https://arxiv.org/abs/2608.27855).
- Lexical diversity (about +2 SD) and entropy (about +1 SD) are **higher** in AI text, and 10 of 14 features keep their sign in every leave-one-out fold [S] — [Shan et al.](https://arxiv.org/abs/2608.27855).
- For GPT-5.4-mini the ranking changes to consonant share, Gunning Fog, vowel share, lexical diversity and burstiness [S] — [Shan et al.](https://arxiv.org/abs/2608.27855).
- Dropping both length features costs under one point of accuracy (91.74 → 90.98%) [S] — [Shan et al.](https://arxiv.org/abs/2608.27855).
- In the 24-feature system, compression distance to human and AI reference corpora matters about three times as much as lexical features; structural and readability features add almost nothing to detection [S] — [AIDetx2](https://arxiv.org/abs/2612.00404).
- 26 added stylometric features gave gains within seed variance once token-predictability scores were present; lexical diversity led [S] — [Replication study](https://arxiv.org/abs/2603.15034).
- Top features depend on the corpus: part-of-speech diversity on PAN, paragraph count and gzip ratio on COLING. The authors call paragraph count a formatting artefact [S] — [XAI study](https://arxiv.org/abs/2603.23146).
- PAN 2026's hand-made features pointing to AI: MTLD (lexical diversity), noun ratio, dependency depth, clausal modifiers, comma rate, nominalisations. Pointing to human: repeated words, sentence-length variability, dialogue, varied sentence openings [S] — [Team MiPV](https://ceur-ws.org/Vol-4283/paper427.pdf).
- Five yes/no formatting tests in a depth-3 tree give AUROC .75; the full 97 features give .98, or .89 with whitespace removed [S] — [SurfacePrint](https://arxiv.org/abs/2611.35225).
- Burrows' Delta on 150 common words plus 16 punctuation and sentence features places each Claude, GPT and Gemini model nearest another model from its own lab. This is attribution between models, not detection [S] — [Frontier models, one text](https://arxiv.org/abs/2611.26216).

### Inferences
- **Combining weak features works, but the ceiling is set by their correlation and by the match to the target text.** Under equal-variance normal scores (my arithmetic), a feature with a mean shift of .5 SD catches 3.4% at 1% FPR. Thirty such independent features catch 66%; at an average correlation of .2 they catch only 10%. This is consistent with single rules rarely firing while means still differ.
- Prefer ten features that measure different things to fifty near-duplicates. Sentence length, sentence-length variance and readability largely repeat each other.
- Lexical features deserve the first slot: word-frequency log-likelihood ratios are transparent, cheap and the strongest interpretable option in both studies that compare them. They also go stale fastest (section 4).
- The Opus 4.5 result is the best evidence that a combined lexical score can separate Opus from humans even when Opus imitates a named person. The Opus 4.8 result is mainly a warning: with genres matched and the genre unseen, AUROC is still .943 but detection at 1% FPR is close to zero.
- Contractions listed twice in the Opus 4.5 study suggest that straight and curly apostrophes were counted as different words. If so, part of the signal is typography. Normalise apostrophes before reusing this idea.
- A rule that treats low lexical diversity as an AI sign points the wrong way for the models in Shan et al. and PAN 2026.
- SurfacePrint's high AUROC probably includes platform formatting, because its human text is Reddit and StackExchange.

### Gaps
- No interpretable-feature classifier result on Opus 4.6, 4.7, 5, 5.5 or 5.6. Nearest newer model: Sonnet 5 (SnapJudge).
- No English result on Opus with a low-FPR operating point. The Opus 4.5 study reports a confusion matrix only; the Opus 4.8 study is in Russian.
- The feature list and weights of the Opus 4.8 classifier were not extracted into these notes.
- No low-FPR result for StyloMetrix, LFTK, Biber features or function words alone on 2025–26 models.
- No published learning curve of feature count against TPR at 1% FPR.
- Shan et al. give accuracy only for the proprietary models.

## 3. What survives "write like a human" prompts, humanizers, paraphrase and light editing?

### Takeaway
Asking a model to avoid AI style barely moves neural detectors, but it cost one 22-feature classifier a third of its detections at 1% FPR (four models pooled, Russian). The lost signal was structure and formatting, not wording. Optimised prompts, base models and dedicated humanizers do far more damage.

### Cited Findings

**Prompts, measured on interpretable features**
- Coordinator check of the 3.1% above (table S5 gives 0.0306, C = 10): the figure is unstable. Section 3.3 says that fixing the nested cross-validation moved TPR at 1% FPR on this genre by -0.869, so the earlier run, on the same corpus with stronger regularisation, had about .90. AUROC moved by -0.050 and FPR at the default threshold is 31.0%. Quote it as instability of the threshold, not as a collapse of the signal [S] — [Russian study, section 3.3](https://arxiv.org/abs/2611.05385).
- With 22 style features, TPR at 1% FPR is 98.6% on a plain brief and **65.2%** on a brief asking to avoid machine-text features (four models pooled, Opus 4.8 included, Russian; each brief unseen in training, same human texts in both tests) [S], independent — [Russian study, Table S5](https://arxiv.org/abs/2611.05385).
- In paired texts (same model and task, SEO genre), the avoidance brief lowered the classifier's score by .094 (p = .003). Without the structural features the drop disappears (+.017, p = .32) [S] — [Russian study, Table 4](https://arxiv.org/abs/2611.05385).
- A fixed-weight index splits the same way: formatting features fell 3.4 points while wording features **rose** 1.7 [S] — [Russian study, section 3.1](https://arxiv.org/abs/2611.05385).
- Word counts still identify 96% of Opus 4.5 reviews written to imitate a named person (section 2) [S] — [Impersonation study](https://arxiv.org/abs/2611.05771).
- 67 Biber features on 11 older models: the key differences hold when prompts nudge the model towards human-like text [S] — [Biber features on RAID](https://arxiv.org/abs/2604.14111).

**Prompts and style guides, measured on neural detectors**
- Telling Opus 5 to avoid "stylistic tells of AI prose" did not lower Pangram 4's mean score (.820 against .774 without the instruction). Letting Opus 5 query Pangram gave .748 [S], independent — [HALO](https://arxiv.org/abs/2609.31876).
- Rewrites with an anti-slop prompt skill: Pangram 4 missed .410% from Opus 4.8 (14 of 3,412), .382% from Sonnet 4.6 and .499% from GPT-5.5 [S], **vendor** — [Pangram 4 report](https://arxiv.org/abs/2607.27183).
- A rewriting prompt found by automated search cut Pangram's recall from 96% to 27% on gpt-oss-120b abstracts. The search used Claude Code with detector feedback [S], independent — [Moving Target](https://arxiv.org/abs/2606.25152).
- Five-shot imitation of a real author raised misses to about 10% for Pangram 3.3.2 and GPTZero, against at most .7% for plain prompts [X] — [Epoch AI](https://epoch.ai/data-insights/ai-detectors-false-negatives).
- Opus 5.5 and GPT-6 Astra could often rewrite over half of a document without Pangram returning Mixed or AI [X] — [Vals AI](https://www.vals.ai/blogs/ai-detection-benchmark).
- A self-published agency test reports that "write like a human" cut detection from 96.6 to 94.6% on 654 documents [X] — [Opace](https://opace.agency).

**Humanizers and base models**
- Letting a base model write 90% of the tokens under Opus 5's direction cut detection from about 77% to 24% [S] — [HALO](https://arxiv.org/abs/2609.31876).
- Pangram flags 98.5% of aligned-model continuations and 9.2% of base-model continuations of the same prefixes; GPTZero 84.5% and 2.9% [S], independent — [AI-like style of post-trained LLMs](https://arxiv.org/abs/2605.30526).
- After Undetectable AI v11, both Pangram and GPTZero missed 96.0–98.5% of abstracts [S], independent, Pangram supplied API access — [Academic Integrity](https://arxiv.org/abs/2608.11256).
- Vendor figures are far higher: Pangram 4 reports 97.69% recall over 13 humanizers [S] — [Pangram 4 report](https://arxiv.org/abs/2607.27183). GPTZero reports 95.99% on humanized Chicago texts and 83.08% under 50 words, at 1% FPR [S] — [GPTZero report](https://arxiv.org/abs/2602.13042).
- Fast-DetectGPT and Binoculars catch .83–10.31% of the same humanized Chicago texts at 1% FPR [S], vendor-run — [GPTZero report, Table 1](https://arxiv.org/abs/2602.13042).

**Which features move**
- Humanizing lowered the share of long tokens (.184 → .138), Academic Word List words (.157 → .121) and type-token ratio (.700 → .605) [S] — [Academic Integrity](https://arxiv.org/abs/2608.11256).
- Four commercial humanizers each leave their own vocabulary, found with the Monroe et al. log-odds ratio with informative Dirichlet prior. GPTHuman overuses "put"; Grammarly adds formal connectives such as "moreover". Repeated paragraph openers appear that were not in the input. They change at least 26% of characters even in human text [S], independent — ["Human" by What Standard](https://arxiv.org/abs/2612.43079).
- Removing whitespace alone cuts a formatting-only detector from .98 to .89 AUROC, and the authors say normalising whitespace, Unicode punctuation and Markdown "can largely defeat" it [S] — [SurfacePrint](https://arxiv.org/abs/2611.35225).
- Whitespace and zero-width edits are fully reversible by cleaning; synonym substitution is not. Detectors calibrated to 1% on clean human text flagged up to 100% of human text carrying the same edits [S] — [Two-sided robustness](https://arxiv.org/abs/2610.18151).

**Human text edited by an LLM**
- The 14-feature LR catches **17.5%** of AI-edited human text at 1% FPR, against 80.1% of fully generated text. The main editing signal is a drop in lexical density (d = −3.10); lexical diversity barely moves (d = +.24) [S] — [Shan et al.](https://arxiv.org/abs/2608.27855).
- A classifier trained on generated text flags 8.5% of lightly edited documents (up to 20% changed) and 32.4% of those 60–80% changed [S] — [Shan et al.](https://arxiv.org/abs/2608.27855).
- At 1% FPR, Fast-DetectGPT and Binoculars fall from 91.2% and 93.5% on generated text to 30.8% and 15.1% on LLM-rewritten human text (four small open models) [S] — [ARB](https://arxiv.org/abs/2607.29539).
- Pangram and GPTZero label 3.1% and 3.4% of LLM-polished human peer reviews as AI [S] — [Peer-review polishing](https://arxiv.org/abs/2603.20450).
- On abstracts refined by Gemini, Pangram flags 64.4–80.1% and GPTZero 37.6–48.5% [S] — [Academic Integrity](https://arxiv.org/abs/2608.11256).

### Inferences
- Style prompts suppress what the model can see and count: headings, bold, lists, named phrases. Expect rules on those to weaken first. Diffuse wording features held in the one study that separated the two.
- Features a writer or prompt does not consciously control are better candidates: lexical density, function-word, pronoun and contraction rates, compression distance, noun and nominalisation rates. The Russian and impersonation studies support this in outline; neither tests these features one by one.
- A single feature direction can flip: AI text has high lexical diversity, humanized text has lower. A combined score needs both raw and humanized examples in training.
- LLM-polished human text should be a separate class or an accepted miss for a simple linter.

### Gaps
- No feature-by-feature comparison of default against "sound human" output for any single Opus version. The Russian study pools four models for this contrast.
- No English replication of the avoidance-brief result.
- No result on light **human** editing of Opus output with simple features.
- Paraphrase results for recent models exist for neural and zero-shot detectors only.

## 4. Does a calibration transfer from one model generation to the next?

### Takeaway
Transfer is good between similar versions and collapses at some generation boundaries, mostly as missed detections. Vocabulary shift predicts the collapse. No temporal study across Claude Opus versions exists.

### Cited Findings
- 23 versions from OpenAI, Meta and Alibaba, June 2023 to August 2026: detectors trained on past versions keep at least 85.5% TPR at 1% FPR for 18 of 20 later versions, then drop to 26.6% on GPT-5 and 3.8% on Muse-Glimmer [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- The word-frequency detector fails at the same two points (4.4% and 1.8%), from a same-version median of 92.9% [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- Jensen–Shannon divergence between version vocabularies tracks transfer: Spearman −.85 for the neural detector, −.83 for the word detector, −.80 after controlling for three other properties [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- Failure runs both ways: a detector trained on GPT-5.6 catches at most .2% of GPT-4 rewrites [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- **Claude was excluded from that study**, "in view of the vendor's requirements" [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- Formatting features transfer better: a forest trained on gpt-4o-mini keeps AUROC .848–.972 on later flagships, and sonnet-4 to sonnet-4-6 gives .969. New-to-old transfer drops sharply [S] — [SurfacePrint](https://arxiv.org/abs/2611.35225).
- 22 style features trained without any Anthropic text still catch every Opus 4.8 article at 1% FPR; the other held-out labs give 88.5–95.2%. All four models are from the same period, and the genre confound in section 2 inflates these figures [S] — [Russian study, Table S5](https://arxiv.org/abs/2611.05385).
- A style-embedding classifier trained on Opus 4.7 scores AUROC .913 on GPT-5.5, and .888 in reverse [S] — [AI-text arms race](https://arxiv.org/abs/2605.02620).
- PAN 2026 organisers: systems generalise across consecutive versions, but "if the gap grows large enough, detectors start to fail", mainly through misses [S] — [PAN 2026 overview](https://ceur-ws.org/Vol-4283/paper386.pdf).
- 1.5% new-model data (269 GPT-6 and 881 Opus 5.5 passages) raised SnapJudge on Opus 5.5 proofs from 42.9 to 68.4%, while prose stayed at 42% [S] — [SnapJudge, Table 16](https://arxiv.org/abs/2610.21062).
- Vendors retrain per release. GPT-6.3 Astra misses fell from 7.1 to 2.2% between Pangram 4.1 and 4.2 [S], vendor — [Pangram 4.2 card](https://www.pangram.com/research/model-card/pangram-4-2).

### Inferences
- A threshold set on human text does not drift when the model changes; only the hit rate does. The false-positive side drifts with human text (section 5).
- Practical routine: at each release, generate a fixed prompt set, compute vocabulary divergence from the last version, and re-estimate weights if it exceeds past version-to-version values.
- The LLM-turnover word detector is the closest published analogue to a linter with lexical rules. Its collapse argues for dated word lists.
- Transfer across labs within one period looks easier than transfer across a generation boundary. In the Russian data the failure comes with a matched, unseen genre, not with an unseen model.
- Same-lab proximity (Burrows' Delta result in section 2) suggests Opus-to-Opus transfer may be better than cross-lab transfer. This is untested.

### Gaps
- No version-to-version evaluation across Opus 4.5 → 5.6 for any detector type.
- Per-version vendor figures cannot serve as drift data, because each release was in, or close to, the training set.

## 5. Where do false positives come from, and what is the minimum length?

### Takeaway
Thresholds do not carry over between corpora, and unfamiliar human genres cause the worst errors. Short text needs its own threshold. Human writing itself drifts, which slowly raises false positives for detectors calibrated on old text.

### Cited Findings

**Genre and corpus**
- Thresholds set to 5% FPR on three standard benchmarks gave 0.0–96.6% FPR on pre-2021 arXiv paragraphs [S] — [SciDet-Bench](https://arxiv.org/abs/2612.35160).
- On three unseen human corpora (stories, school essays, X profiles), stylometric classifiers were right on 26–90% of texts on average and n-gram classifiers on 2–45%, depending on training set. No system passed .8 on both human accuracy and AI recall [S] — [Spotlights and Blindspots](https://arxiv.org/abs/2604.16607).
- In the 22-feature Russian study, FPR is 3.8% at the median and 31.0% when SEO articles are the unseen genre. Formal scientific prose is flagged more often than the rest (median 6.6%) [S] — [Russian study](https://arxiv.org/abs/2611.05385).
- Human news is flagged for regular phrasing, formal organisation, acronyms and quotations [S] — [Team MiPV](https://ceur-ws.org/Vol-4283/paper427.pdf).

**Non-native and edited writing**
- On 104,752 pre-2023 manuscripts by non-native writers at default thresholds: Binoculars 0.0%, MAGE 16.7%, Fast-DetectGPT 25.2%, RADAR 88.3%, RoBERTa 93.1% flagged. Professional human editing moved FPR by −9.1 to +7.4 points [S] — [Style as a Confound](https://arxiv.org/abs/2608.26710).
- Pangram and GPTZero report 0% on learner corpora; GPTZero's uses texts of at least 300 words [S], vendor — [Pangram 4.2 card](https://www.pangram.com/research/model-card/pangram-4-2), [GPTZero report](https://arxiv.org/abs/2602.13042).

**Humans after 2022**
- The 2018–22 to 2023–25 change on original manuscripts raised RoBERTa's flag rate from 92.7 to 96.4%, with a significant rise for DetectLLM-LRR too [S] — [Style as a Confound, Table 14](https://arxiv.org/abs/2608.26710).
- Drift exists without LLMs: a detector trained on 2010 abstracts recognised 85.9% of human sentences from 2010 and 73.4% from 2020 [S] — [Moving Target](https://arxiv.org/abs/2606.25152).
- Abstracts from 2013–15: 0% flagged. From 2023–25: Pangram 14.9%, GPTZero 8.9%; Pangram ranged from 2.1% in chemistry to 26.6% in theology. True authorship of the later set is unknown, so these are not confirmed errors [S] — [Academic Integrity](https://arxiv.org/abs/2608.11256).

**Length**
- A 1% threshold set at length n becomes about 5.0% at n/2 and 12.2% at n/4 when the score mean is stable but its variance grows [S] — [How Short Is Too Short](https://arxiv.org/abs/2611.10901).
- At 5% FPR on two older open models, log-likelihood catches 20.8% at 100 tokens and 36.3% at 200 [S] — [How Short Is Too Short](https://arxiv.org/abs/2611.10901).
- GPTZero's FPR falls from .116% at 50–99 words to under .001% from 500 words [S], vendor — [GPTZero report, Table 4](https://arxiv.org/abs/2602.13042).
- Pangram requires at least 50 words and shows less certainty under 150 [S], vendor — [Pangram 4.1 card](https://www.pangram.com/research/model-card/pangram-4-1).
- Short text is where false accusations concentrate, and length and generator move detectors more than any attack tested [S] — [Two-sided robustness](https://arxiv.org/abs/2610.18151).

### Inferences
- Pre-2022 calibration text is clean but ageing. A small set of verified post-2022 human text would show how far the 99th percentile has moved.
- Rates per 1,000 words have high variance in short documents, so a single 99th-percentile cut mixes short noisy texts with long stable ones. Use length bins.
- For simple features, around 200–300 words is a sensible floor for a document-level verdict. That is judgement from the length curves above, not a published threshold.

### Gaps
- No study found that measures simple stylometric rules on verified human text written after 2022.
- No minimum-length study on frontier models or with stylometric features.

## 6. How should weak signals be combined and thresholds set?

### Takeaway
Fit one pooled score, then set one threshold on held-out human text from the target genre, by length bin. Do not let many separately thresholded rules each trigger a verdict. Formal guarantees exist but cover only human text exchangeable with the calibration set.

### Cited Findings

**One pooled score against many rules**
- The union of 23 detectors, each at 1% FPR, flagged **11.9%** (±1.2) of human abstracts. One detector trained on all versions stayed near 1% and missed a median of 2.8%, though it missed 33.8% of Muse-Glimmer [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- A 5% test applied to 20 spans gives a 64% chance of a false document-level accusation [S] — [TriBet](https://arxiv.org/abs/2612.09335).
- Combining four classifiers over the same 30 features raised average F1 on unseen data from 64.0 to 94.6 (PAN-trained) and 78.6 to 87.1 (COLING-trained) [S] — [XAI study](https://arxiv.org/abs/2603.23146).
- Logistic regression over four subsystems improved validation F1 by .001. On the test set, the pair of interpretable subsystems beat the full stack [S] — [Team MiPV](https://ceur-ws.org/Vol-4283/paper427.pdf).
- NormDetect starts from one trusted score and adds a learned correction, with the weight chosen under a cap on human FPR in every fold. Recall at .1% FPR on RAID: 55.5%, against 50.5% for the anchor alone. With newer Gemma scoring models: 14.3 against 1.3% [S] — [NormDetect](https://arxiv.org/abs/2610.41459).
- One paper reports that adding a stylometric branch cut academic FPR from 8.6 to 5.8% (GPT-4 and Claude 3 Opus era) [S]. **Low confidence:** its stylometric precision and recall (81.2, 65.4) give F1 .724, not the printed .780 — [Simplex ensemble](https://arxiv.org/abs/2511.22153).

**Thresholds and guarantees**
- Ranking can hold while the threshold fails. On PAN 2026, one system had AUROC .931 with 63.2% misses at .2% FPR; another had .814 with 100% FPR [S] — [PAN 2026 overview](https://ceur-ws.org/Vol-4283/paper386.pdf).
- Conformal p-value per length bin: p = (1 + number of calibration human scores at least as high) / (m + 1). Flag when p ≤ α; abstain when the bin has too little power [S] — [How Short Is Too Short](https://arxiv.org/abs/2611.10901).
- Length-binned conformal thresholds raised Binoculars' TPR at .5% FPR from 24.1 to 73.3% on MAGE and 73.6 to 84.3% on RealDet, with FPR within the bound [S] — [Multiscaled conformal, ACL 2025](https://arxiv.org/abs/2505.05084).
- Calibration size: to reject at level α with weight w on a test, m ≥ 1/(αw) − 1. Twelve equally weighted checks need 1,199 human documents at 1% and 11,999 at .1% [S] — [Two conformal constructions](https://arxiv.org/abs/2609.31547).
- The same paper gives two valid designs: split the error budget across a fixed list of checks, or calibrate the **maximum** over the whole inspection path. Conformal ranks must not be multiplied together [S] — [Two conformal constructions](https://arxiv.org/abs/2609.31547).

**Sequential evidence**
- TriBet accumulates evidence over a stream with FPR held under 5%. On news items it reached 100% power after 5 items on average for Opus 4.6 and 6 for Opus 4.5, from single-item AUROC of .89 and .87. Gemini 3.1 Pro, at .63, needed 90 [S], independent — [TriBet, Table 2](https://arxiv.org/abs/2612.09335).
- Earlier betting methods broke their FPR promise on 7 of 9 settings, up to .81 across domains [S] — [TriBet](https://arxiv.org/abs/2612.09335).

**Lexical scoring**
- The word log-likelihood-ratio detector in section 2 is a density-ratio score with a 99th-percentile human threshold, the same convention as the linter's [S] — [LLM turnover](https://arxiv.org/abs/2610.11599).
- Log-odds with an informative Dirichlet prior is used in this literature to **describe** humanizer vocabulary, not to detect [S] — ["Human" by What Standard](https://arxiv.org/abs/2612.43079).

**Paired designs**
- Matched designs exist and expose confounds: 135,389 manuscripts before and after human editing — [Style as a Confound](https://arxiv.org/abs/2608.26710); four matched variants per source text — [ARB](https://arxiv.org/abs/2607.29539) [S].

### Inferences

**Suggested procedure**
1. Keep single rules as advice to the writer. Do not use "any rule fired" as a document verdict: 20 independent rules at 1% flag 18% of human documents, 30 flag 26% (my arithmetic).
2. Convert each feature to a signed, length-adjusted z-score or percentile against the human reference.
3. Combine with L2 logistic regression, or a sum of clipped log-likelihood ratios. Clipping stops one odd feature from deciding the outcome.
4. Train on matched human/AI pairs across prompts, including "sound human" and humanized variants, so that topic does not leak in.
5. Set the threshold on separate human documents, by genre and length bin.
6. Report TPR at 1% FPR with leave-one-model-out and leave-one-genre-out splits. AUROC alone would hide the failures above.

**Why summing beats OR-ing.** With 30 independent features each shifted by .5 SD, and total FPR fixed at 1%, a sum catches 66% and an OR of rules 5% (my arithmetic, normal model). Correlation shrinks the first number, not the ranking.

**Calibration size.** The realised FPR of an empirical 99th percentile has a standard error near .3 points with 1,000 human documents and .14 with 5,000 (my arithmetic). Per-bin thresholds need this many per bin.

**Choice of test.**
- For one document, use the pooled score.
- For a known author or a batch from one source, accumulate evidence across documents; weak per-document signals add up there.
- To compare two models or prompts, use paired within-prompt differences. This answers "did style move?" with far fewer samples than a detector needs.

### Gaps
- No paper found that applies Cauchy, Fisher or similar p-value combination to stylometric AI-text detection with controlled FPR.
- No paper found that uses the Dirichlet-prior log-odds score as an Opus detector.
- No direct comparison of these combination rules on Opus output with simple features; the two Opus studies each fit one standard classifier. This is an open experiment the maintainers could run themselves.
