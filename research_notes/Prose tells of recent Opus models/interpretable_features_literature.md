# Interpretable linguistic features that separate modern LLM prose from human prose

Scope: papers from November 2025 to 30 December 2026, frontier models first. Papers already in `scopes/active/antislop-lint/resources/field-guide.md` appear only where a number is added or corrected. Numbers come from the paper or data file itself unless marked. "(computed)" means I derived the value from published values. "(digitised)" means I read it from the vector coordinates of a figure. "Older models only" means nothing newer than GPT-4o, Claude 3.x or Llama 3.

## Which features have evidence on Claude Opus 4.5 or later, or on comparable frontier models?

### Takeaway

Vocabulary variety within a document is the best-supported feature that needs no neural model. It is higher than human, not lower: MTLD d = +1.4 for Opus 5 and +1.1 for Opus 5.5. Document structure (thesis first, every rhetorical step covered, a proposal at the end) also has direct evidence on Opus 4.7 and 4.8, but LLM annotators measured it, not regexes.

### Cited Findings

**Graphite "AI Tells" and Opus 5.5 update (industry report, Sept/Oct 2026, not peer-reviewed).** About 10,000 pre-ChatGPT Common Crawl articles, each paired with a same-topic article per model. One prompt, plain text only. The field guide cites this study second-hand for single phrases; the per-feature data were not used there.

- Cohen's d against human, Opus 5: MTLD +1.4 (150.3 vs 85.6), word length +0.7 (5.2 vs 4.9), commas +0.2 (65.7 vs 54.3 per 1k words), "not X, it's Y" +0.2, formulaic closes +0.2, em dashes 0.0 (2.9 vs 3.1), semicolons -0.1 (0.6 vs 1.4), mean sentence length -0.2 (18.3 vs 26.6), SD of sentence length -0.3 (8.4 vs 17.0), closing calls to action -0.4 ([Opus 5 feature file](https://graphite.io/articles/ai-tells/claude-opus-5-vs-human-features.json)).
- Opus 5.5: MTLD +1.1 (132.4), word length +0.4 (5.1), commas +0.2 (65.7), formulaic closes +0.2, "not X, it's Y" -0.1 (0.1 vs 0.2), em dashes -0.1 (0.0 vs 3.1), semicolons -0.1 (0.1 vs 1.4), SD of sentence length -0.3 (7.2 vs 16.9) ([Opus 5.5 feature file](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-features.json)).
- GPT-6 Astra: word length +1.6, MTLD +1.4, SD of sentence length -0.4 ([file](https://graphite.io/articles/ai-tells/gpt-6-astra-vs-human-features.json)). Gemini 3.1 Pro: word length +1.1, MTLD +1.0, hallmark words +0.8, formulaic closes +0.7 ([file](https://graphite.io/articles/ai-tells/gemini-3-1-pro-preview-vs-human-features.json)).
- Last paragraph echoes the first: human 0.12, Opus 4 0.51, Opus 4.6 0.29, Opus 5 0.20, GPT-6 Astra 0.31. "In conclusion"-type close present: human 0.04, Opus 4 0.22, Opus 4.6 0.18, Opus 5 0.10 ([all feature values](https://graphite.io/articles/ai-tells/feature-values.json)).
- Relative rate against human for Opus 4 / 4.6 / 5 / 5.5 (computed): *furthermore* 0.83 / 0.17 / 0.01 / 0.00, *moreover* 0.86 / 0.18 / 0.03 / 0.03, *additionally* 2.9 / 0.96 / 0.05 / 0.02, *however* 1.35 / 0.86 / 0.20 / 0.51, *because* 0.26 / 0.84 / 1.66 / 1.31, *instead* 1.5 / 1.8 / 1.9 / 2.5, *rather than* 11 / 8 / 20 / 8, first-person *I* 0.03 / 0.03 / 0.10 / 0.11. Gemini 3.1 Pro still uses *furthermore* at 26x ([term rates](https://graphite.io/articles/ai-tells-opus-5-5-update/term-rates.json)).

**Clark, Martin & Mahowald, arXiv 2610.29162v1 (preprint).** See the next section for per-model numbers.

**CARS moves in introductions (arXiv 2610.01353v2, preprint).** GPT-5.5, claude-opus-4-8, Gemma-4-31B, Qwen3.5-27B; 76 human applied-linguistics introductions against 608 length-matched generated ones.

- Humans use 5.3 of 10 rhetorical steps, and 28% of them omit a whole move. Models use 6.1-7.4 steps and always include all three moves ([paper](https://arxiv.org/html/2610.01353)).
- Distinct move structures: 36 human, 24 Claude (basic prompt), 11 Claude (guided prompt). A blind human judge got 108 of 120 Claude-vs-human calls right and cited structure in 118, style in 15 ([paper](https://arxiv.org/html/2610.01353)).

**Argument Collapse (arXiv 2606.01736v3, preprint).** Claude Opus 4.7, GPT-5.5, Gemini 3.x, DeepSeek V4, MiniMax; 1,487 human op-ed responses against 23,381 essays.

- Paragraph transitions from support to proposal: 29.4% vs 12.3% human (NYT), 17.7% vs 7.2% (Boston Review). Support to support: 36.0% vs 50.5% and 29.7% vs 54.5%. About 90% of LLM paragraphs argue, against 71.5% of human ones. Annotator agreement on roles was only κ = 0.44 ([paper](https://arxiv.org/html/2606.01736)).

**Voice Under Revision (arXiv 2604.22142, preprint).** GPT-5.4, Claude Sonnet 4.6 and Gemini 3.1 Pro rewriting 300 human personal narratives.

- All 13 markers moved in the same direction in all three models. Pooled effects: MTLD d = +1.59 (+53%), word length +1.50, comma rate +1.40 (+67%), dash rate +1.12 (+326%), function-word ratio -1.13 (-8.4%), contractions -0.48 (-31%). Mean |d| for Sonnet 4.6 is 1.29 ([paper](https://arxiv.org/html/2604.22142)).
- Under a "preserve my voice" prompt MTLD still rose 35%, while contractions and sentence length reversed direction ([paper](https://arxiv.org/html/2604.22142)).

**Reading-time comparison (arXiv 2610.23715, preprint).** GPT-5.6 Terra rewriting 496 news articles.

- MTLD +31.8%, word length +6.1% (5.25 vs 4.95), word frequency -7.6%, neural surprisal (OPT-125M) -6.5%. Predicted reading time per word +1.6% (233.4 vs 229.9 ms), predicted total time -1.2%. Reading times are predicted by a model trained on eye-tracking, not measured on these texts ([paper](https://arxiv.org/html/2610.23715)).

**Stylometric footprint (Shan, Lee & Hao, EMNLP 2026, peer-reviewed).** Eight open models plus Gemini-3-Flash and GPT-5.4-mini; five domains; no Claude generation.

- Lexical diversity is about 2 SD and word entropy about 1 SD above human. Diversity ranks in the top five features in 13 of 14 conditions. Fourteen features give 91.7% accuracy overall, 82.1% on Gemini-3-Flash and 78.6% on GPT-5.4-mini ([paper](https://arxiv.org/html/2608.27855)).
- AI *editing* leaves a different trace: lexical density d = -3.10, diversity only +0.24 ([paper](https://arxiv.org/html/2608.27855)).

**One-text attribution (arXiv 2611.26216, preprint).** Opus 5.5, Fable 5.2, GPT-6.1, Gemini 4 and others.

- Burrows' Delta over the 150 most common words plus 16 punctuation and format features puts each model nearest its own lab's models in every domain. Six re-implemented Clark measures explain only 6-8% of the variance of those features ([paper](https://arxiv.org/html/2611.26216)).

**StoryScope (COLM 2026, peer-reviewed; fiction).** Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, Kimi K2.5.

- Narrative-choice features alone reach macro-F1 93.2%, against 96.0% with style added. AI stories state their theme more explicitly (3.94 vs 3.28 on a 1-5 scale) and are less often morally ambivalent (38% vs 59%). Features were extracted by GPT-5.1 ([paper](https://arxiv.org/html/2604.03136)).

**Older or smaller models (kept for features with no frontier test).**

- Biber's 67 features on RAID, 11 models, 8 genres (Findings of EMNLP 2026; older models only): that-clauses as subjects, nominalisations and phrasal coordination are overused by all or most models, downtoners underused by all; AUC 0.98 for the full set ([paper](https://arxiv.org/html/2604.14111v1)).
- DependencyAI, dependency-label n-grams on M4GT-Bench (preprint; older models only): competitive in domain, but over-predicts certain generators on unseen domains ([paper](https://arxiv.org/html/2602.15514)).
- Connectives in 300 ELI5 answers (WNUT 2026; Llama-3.1-8B, Gemma-2-9B, Mistral-7B; older models only): elaborative connectives 18-28 points above human, causal connectives 14-18% against 25% ([paper](https://aclanthology.org/2026.wnut-1.5.pdf)).

### Inferences

- If distributions were normal with equal variance, d = 1.1-1.4 would mean a single-feature AUC of about 0.78-0.84. That is an estimate, not a reported AUC.
- MATTR should behave like MTLD because both control for length. A lint rule that warns on *low* MATTR would point the wrong way on Opus 5.x.
- Connective rules built on *furthermore/moreover/additionally* are dead for Opus 5.x and alive for Gemini 3.1. *Rather than*, *instead* and *this matters* carry the contrast and salience habits in Opus.

### Gaps

- No paper found reports any of these on Opus >= 4.5: present participial clauses, nominalisation rate, POS n-grams, dependency depth, entity grid, distance until a term returns, adjacent-sentence lexical overlap, tricolon rate, rhetorical questions as a device (Graphite counts question marks: 0.8 vs 2.8 per 1k words for Opus 5).
- "Uniform surprisal" was not tested on a Claude model in anything I opened.

## What does Clark, Martin & Mahowald (arXiv 2610.29162) report per model, and does it contradict the dropped "inanimate subject + animate verb" rule?

### Takeaway

Clark et al. find 3.7-4.6x the human rate for current Claude models, but only against school essays and only after an LLM judge discarded about six in seven parser candidates. This does not contradict AUC 0.50 for a lexicon rule on HAP-E. It does justify a retest on Opus 5.x text.

### Cited Findings

- Fourteen models: Claude Sonnet 5, Opus 5, Opus 5.5, Fable 5; GPT-5.6 Luna, Terra, Sol; Kimi K2.5; GLM 5; Llama 3.1 8B base and Instruct; Olmo 3 7B base, Instruct, Think. Settings: 10 chat topics, 5 Python repositories (final replies only), 70 essays per model on PERSUADE prompts. Human essays are 2,934 US school essays, grades 6-12, scored 5-6 ([paper](https://arxiv.org/html/2610.29162)).
- **Definitions** ([paper](https://arxiv.org/html/2610.29162), [toolkit](https://github.com/thomashikaru/ai-intelligibility)). Parser: spaCy `en_core_web_trf`.
  - Inanimate subject: verb that normally takes an animate subject (VerbNet/WordNet) with an inanimate noun, *it*, *this* or a code span as subject, then accepted by an LLM classifier; per 1k sentences.
  - Denominal verb: verb whose lemma is mainly a noun in the human corpus, then judged the same way.
  - Stacked nouns: compound run of three or more common nouns, per 1k words. Object relatives: with and without relativizer, per 1k words.
  - Dependency length: mean arc length, standardised over sentence-length bins; sentences over 30 words are dropped.
  - Rare combinations: bigrams not attested in a reference corpus, per 1k pairs; trigram perplexity.
- The judge accepts about 1 in 7 animate-verb candidates and 1 in 10 denominal candidates on sample essays ([toolkit docs](https://github.com/thomashikaru/ai-intelligibility)).
- The paper prints per-model values only in Figure 5. Values below are digitised; brackets give the ratio to human.

| Measure, setting | Human | Sonnet 5 | Opus 5 | Opus 5.5 | Fable 5 | GPT-5.6 range | Llama 3.1 8B Inst |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Inanimate subject, essays, /1k sent. | 15.2 | 55.9 (3.7x) | 66.9 (4.4x) | 62.1 (4.1x) | 69.8 (4.6x) | 2.8-3.8x | 30.4 (2.0x) |
| Inanimate subject, chat | not scored | 35.1 | 33.0 | 17.9 | 33.1 | 14.6-19.6 | 11.3 |
| Inanimate subject, coding | not scored | 36.0 | 37.5 | 27.4 | 50.5 | 24.0-37.6 | - |
| Denominal verb, essays, /1k sent. | 41.4 | 1.22x | 1.44x | 0.80x | 0.97x | 0.56-0.71x | - |
| Reduced object relative, chat, /1k words | 1.86 | 2.20x | 2.93x | 2.23x | 2.39x | 1.00-1.60x | - |
| Reduced object relative, coding | 1.90 | 0.78x | 2.00x | 1.33x | 1.55x | 0.31-0.72x | - |
| Reduced object relative, essays | 3.45 | 0.78x | 1.34x | 1.10x | 0.96x | 0.29-0.37x | - |
| Stacked nouns, chat, /1k words | 0.40 | 4.09x | 3.77x | 2.78x | 3.37x | up to 6.15x | - |
| Stacked nouns, coding | 2.63 | 1.52x | 1.00x | 0.74x | 0.87x | 1.86-2.72x | - |
| Stacked nouns, essays | 1.05 | 1.86x | 0.98x | 1.03x | 1.20x | 0.52-1.06x | - |
| Dependency length, chat | 2.36 | 1.04x | 1.02x | 1.02x | 1.05x | 1.01-1.04x | 0.96x |
| Dependency length, coding | 2.39 | 1.14x | 1.09x | 1.03x | 1.10x | 1.02-1.06x | - |
| Dependency length, essays | 2.23 | 1.00x | 1.00x | 0.98x | 1.01x | 0.96-0.99x | 0.96x |
| Unattested bigrams, essays, /1k pairs | 15.0 | 2.48x | 2.41x | 1.85x | 2.42x | 1.21-1.54x | 0.89x |
| Trigram perplexity, essays | 249 | 2.27x | 2.34x | 1.84x | 2.32x | 1.44-1.75x | 0.67x |

- Two *base* models disagree on inanimate subjects in essays: Olmo 3 7B base is at 1.9x the student rate, Llama 3.1 8B base at 0.7x with a wide interval (2.7-22.0 per 1k sentences; digitised, [paper](https://arxiv.org/html/2610.29162)).
- In Claude essays the 95% intervals sit far above the human value: Opus 5.5 54.3-69.7, Opus 5 58.5-76.0 per 1k sentences (digitised).
- Human text can also score high. In an independent re-use of the measures, quizbowl questions have 5.8 inanimate subjects per 1k sentences against 2.9 in Wikipedia, and the rate runs from 2.7 (Fine Arts) to 24.0 (Philosophy) by topic ([qb-density repository](https://github.com/D-Joey-G/qb-density), not a paper).
- In LLM-only technical text the measures move by domain: rare combinations 11.4 / 2.1 / 1.1 per 1k words in coding / medicine / telecom ([arXiv 2612.08710](https://arxiv.org/html/2612.08710), preprint, no Claude, no human baseline).
- **Release:** two public toolkits, for [measuring](https://github.com/thomashikaru/ai-intelligibility) (MIT, with 270 sample model texts) and [collecting](https://github.com/thomashikaru/ai-intelligibility-collect). The measuring toolkit has no human texts.

### Inferences

- **Correction for the field guide.** "All nine frontier models use more than humans" holds for inanimate subjects only in the essay setting. Chat and coding had no human score. The human side is school students, who may use fewer such constructions than adult expository writers. The paper does not test that, and the two base models point in different directions.
- Four things separate Clark's result from AUC 0.50: newer models, an LLM filter, a corpus rate rather than a per-document score, and a student baseline. The literature cannot say which one matters most. If a lexicon rule catches the same candidates as the parser, about 85% of its hits would be rejected by the judge.
- Do not restore the rule on this evidence. Retest it with a short curated verb list on Opus 5.x text against adult expository prose.
- Reduced relatives and stacked nouns are chat effects. In Opus 5.x essays they are near 1.0x, and in coding replies stacked nouns are at or below StackExchange.

### Gaps

- The paper reports no AUC, d or other per-document measure for any feature.
- I found no public release of the full corpus. The v1 text I read contains no repository link; I found the toolkits by search.

## Which classic features stopped working or reversed on newer models, and who shows it?

### Takeaway

Low lexical diversity has reversed. Em dashes, "delve"-type words and additive connectives no longer mark Opus 5.x. Low sentence-length variation still holds in direction for every model tested, with a small d against web text.

### Cited Findings

- **Low lexical diversity: reversed.**
  - Higher than human in Graphite (all nine models, MTLD 113-158 vs 86, [data](https://graphite.io/articles/ai-tells/feature-values.json)), [Shan et al.](https://arxiv.org/html/2608.27855), [Voice Under Revision](https://arxiv.org/html/2604.22142) and [the reading-time paper](https://arxiv.org/html/2610.23715).
  - Engineering abstracts rose 4.3% above trend in distinct words per 100-word block ([arXiv 2611.11174](https://arxiv.org/html/2611.11174), preprint, 1.84 million articles, no model identified).
  - **Conflict:** LLM peer reviews have lower raw TTR (0.57-0.70 vs 0.73 human; 12 models including Claude Haiku 4.5 and GPT-5.4), but they average 194-516 words against 155, and raw TTR falls with length ([arXiv 2605.25415](https://arxiv.org/html/2605.25415), preprint).
  - **Conflict:** newer instruction-tuned models (Qwen 2.5, GPT-4o, Llama 3.3) are less diverse than humans and than older base models on NYT leads, measured as diversity of grammar and lexical *types* across a corpus ([ACL 2026](https://aclanthology.org/2026.acl-long.1803.pdf); older models only).
- **Em dash: reversed, then unstable.** Per 1k words, human 3.13: Opus 4 0.66, Opus 4.6 0.20, Opus 5 2.93, Opus 5.5 0.015, GPT-5 6.92, GPT-6 Astra 0.37, Gemini 3.1 Pro 0.01 ([data](https://graphite.io/articles/ai-tells/feature-values.json), [Opus 5.5 update](https://graphite.io/research/ai-tells-opus-5-5-update)). In corpora of human-submitted abstracts the em-dash slope still rises in all four fields ([arXiv 2610.26008](https://arxiv.org/html/2610.26008), EMNLP 2026).
- **"Delve" and hallmark words: gone in Claude and GPT.** Hallmark terms per 1k words, human 0.44: Opus 4 2.63, Opus 4.6 0.93, Opus 5 0.44, GPT-6 Astra 0.31, but Gemini 3.1 Pro 2.05 ([data](https://graphite.io/articles/ai-tells/feature-values.json)). In engineering abstracts the marker rate peaked at 58.4 per 10k words in June 2025 and fell to 51.5 by December ([arXiv 2611.11174](https://arxiv.org/html/2611.11174)).
- **"Not X, it's Y": fading.** Per 1k words, human 0.19: Opus 4 0.71, Opus 4.6 0.36, Opus 5 0.29, Opus 5.5 0.1 ([data](https://graphite.io/articles/ai-tells/feature-values.json), [Opus 5.5](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-features.json)). Other contrast frames persist: "is more than a _ it" is at 98x in Opus 5.5 ([update](https://graphite.io/research/ai-tells-opus-5-5-update)).
- **Low burstiness: still holds.** SD divided by mean of sentence length (computed from corpus averages): human 0.64, Opus 4 0.32, Opus 4.6 0.38, Opus 5 0.46, Opus 5.5 0.42, GPT-6 Astra 0.36, Gemini 3.1 Pro 0.35 ([data](https://graphite.io/articles/ai-tells/feature-values.json)). d is only -0.3 for Opus 5 and 5.5.
- **Low perplexity: depends on the measure.** Trigram perplexity is 1.8-2.3x *above* human for Claude essays (digitised, [Clark](https://arxiv.org/html/2610.29162)). Neural surprisal is 6.5% *below* human for GPT-5.6 Terra rewrites ([arXiv 2610.23715](https://arxiv.org/html/2610.23715)).
- **Complex syntax: mixed.** After 2022, maximum dependency-tree depth and its variation fell in all four preprint corpora, and the rise in readability grade came mostly from longer words ([arXiv 2610.26008](https://arxiv.org/html/2610.26008)).
- A review of verbal tics updated in October 2026 states that comparable measurements for the newest releases "remain sparse" ([arXiv 2604.19139](https://arxiv.org/html/2604.19139), preprint).

### Inferences

- The two diversity conflicts are compatible with the reversal. One compares texts of different length with raw TTR. The other measures variety across a corpus. Models can vary words within a text and still sound alike across texts.
- The two perplexity results are also compatible: Claude picks rare word pairs that a neural model still finds predictable in context.
- Punctuation and word lists need a model version and an expiry date. The em-dash rate rose 14-fold from Opus 4.6 to Opus 5, then fell about 195-fold in Opus 5.5 (computed).

### Gaps

- The human web articles have a mean sentence length of 26.6 words and 376 punctuation marks per 1k words, which suggests extraction noise. That inflates human variance and shrinks d for sentence features.
- "Burstiness" in Shan et al. means dispersion of word frequency, not sentence-length variation, so it cannot be cited for the latter.

## Does the evidence hold for technical and expository prose, or only for essays, fiction and abstracts?

### Takeaway

Mostly not shown. No study found compares Opus >= 4.5 with humans on READMEs, design docs or reports. The nearest evidence is Clark's coding replies, web how-to articles, engineering papers and statistics reports, and it supports longer words, denser nouns and varied vocabulary more than it supports syntax rules.

### Cited Findings

- **Coding replies vs StackExchange** (Clark; digitised): Opus 5.5 is close to human on dependency length (1.03x), reduced relatives (1.33x) and stacked nouns (0.74x) ([paper](https://arxiv.org/html/2610.29162)).
- **Statistics reports** (arXiv 2606.22735, preprint): GPT-4o, GPT-5 Mini, Gemini 2.5 Flash and Claude Haiku 4.5, pooled, against journal articles from 2018-2022 and pre-LLM student reports. Standardised means, LLM / expert / student: word length 0.55 / -1.15 / -1.64, nominalisations 0.47 / -0.92 / -1.39, attributive adjectives 0.48 / -0.95 / -1.43, phrasal coordination 0.37 / -0.94 / -1.03, agentless passives -0.27 / 1.29 / 0.78, *be* as main verb -0.53 / 0.47 / 1.66 ([paper](https://arxiv.org/html/2606.22735)).
- **That paper extends HAP-E.** It adds Claude Haiku 4.5, GPT-5 Mini and Gemini 2.5 Flash for the academic genre (1,227 texts each), and the authors say the full LLM text is on [OSF](https://osf.io/2r8ym/) (not opened). The [Hugging Face copy](https://huggingface.co/datasets/browndw/human-ai-parallel-corpus) still holds only GPT-4o, GPT-4o mini and Llama 3.
- **Engineering papers:** 31 marker words +81.8% over trend in abstracts and +98.6% in article bodies. Long words +10.8%, readability grade +5.9%, emphatics +20.1%. Hedges fell 13.0% in abstracts but did not change in bodies (+2.1%, interval includes zero) ([arXiv 2611.11174](https://arxiv.org/html/2611.11174)).
- **Peer reviews:** Claude Haiku 4.5 is the closest to human on readability (grade 13.7 vs 13.1) and the most verbose (516 vs 155 words) ([arXiv 2605.25415](https://arxiv.org/html/2605.25415)).
- **Pull-request descriptions** (MSR 2026): 33,596 agent PRs, Claude Code included. Only OpenAI Codex uses headers and lists heavily; Claude Code writes long text with emojis and few headers or lists. There is no human comparison and no model version ([arXiv 2602.17084](https://arxiv.org/abs/2602.17084v1)).
- **Scientific paragraphs** (SciDet-Bench, arXiv 2612.35160, preprint; GPT-6 Luna, DeepSeek-V4.1-Flash and others, no Claude): only 3 of 27 detectors exceed 50% recall at 5% false positives. Text drafted from notes or revised from human prose is harder to detect than open-ended generation, and keeps more of its source's sentence structure ([paper](https://arxiv.org/html/2612.35160)).

### Inferences

- Docs written from code, notes or a spec resemble SciDet-Bench's source-grounded tasks, so expect weaker signals than in the essay studies.
- Nominalisation and passive voice separate LLM text from *experts* in opposite directions here (more nominalisations, fewer agentless passives). A linter that penalises passives would push text away from expert practice.
- Structural findings (covering every step, ending on a proposal) come from introductions and op-eds. They plausibly transfer to reports, but no one has tested that.

### Gaps

- The statistics study pools four models and compares different topics (Elsevier articles vs statistics reports), so part of the gap may be topic. It gives no Haiku-only values.
- List and heading density: Graphite forced plain text, and I found no human-vs-Opus comparison for documentation.

## What do studies say about length normalisation, topic confounds, genre dependence and minimum text length?

### Takeaway

Genre and corpus assembly can explain more than authorship. Lexical richness is the feature group that transfers best to unseen domains and models. Under about 500 words, or without a genre-matched baseline, treat any score as weak evidence.

### Cited Findings

- **Transfer:** with unseen domains and unseen models (GPT-4, GPT-5.6-sol), 284 features reach macro-F1 81.1%. Three lexical-richness features alone (TTR, hapax count, lexical density) reach 89.4%, and dropping four feature areas raises the full set to 89.9%. Full-set F1 is lower on GPT-5.6-sol than on GPT-4 (0.78 vs 0.83 over all four domains) and ranges from 0.99 on CNN news to 0.44 on DialogSum. Training data are mostly pre-2024 models, and the authors say the results have limited informativeness for the newest ones ([El Attar et al., Findings of AACL 2026](https://arxiv.org/pdf/2606.04177)).
- **Length:** raw TTR and entropy depend on length. Within word-count quartiles, lexical diversity remained the top feature every time (accuracy 90-95%); entropy mattered mainly in short texts ([Shan et al., App. C.6](https://arxiv.org/html/2608.27855)). The engineering study uses fixed 100-word blocks for this reason ([arXiv 2611.11174](https://arxiv.org/html/2611.11174)).
- **Assembly confound:** in a Russian corpus (claude-opus-4-8 and three other channels), the source identifier alone gives median AUROC 1.0000, above 22 style features (0.9973). Removing emphasis markers without changing any words flipped a confident "machine" verdict to "human". Changing only the brief moved scores while the author stayed the same model ([arXiv 2611.05385](https://arxiv.org/html/2611.05385), preprint).
- **Genre beats model:** clustering Biber features groups texts by genre before source, and human text groups with base models in five of eight genres ([arXiv 2604.14111](https://arxiv.org/html/2604.14111v1); older models only).
- **Domain shift:** cross-domain accuracy of fine-tuned detectors correlates with shifts in tense and pronoun use across 80 features ([arXiv 2601.07974](https://arxiv.org/html/2601.07974); older models only).
- **Shared task:** at PAN 2026 (GPT-5.5, GPT-5.4, GPT-4o, Llama 3.3), about half of the systems did not beat always answering "machine". The TF-IDF baseline has ROC-AUC 0.711 and misses 65% of LLM texts. Continuations of Brown-corpus genres caused the most misses, and human NYT and Brown texts drew false-positive rates up to 40% ([overview](https://ceur-ws.org/Vol-4283/paper386.pdf)).
- **Style mimicry:** with one writing sample, Opus 4.7 drafts of 100-200 words are still detected at AUC 0.952 by a neural style embedding ([arXiv 2605.02620](https://arxiv.org/html/2605.02620), preprint). Neural, so not usable at lint time.
- **Minimum length:** author attribution succeeds on 13.8% of stories under 500 words and 43.3% over 4,000 words ([arXiv 2611.26216](https://arxiv.org/html/2611.26216)). Clark's dependency length is undefined for short documents and must be pooled ([toolkit](https://github.com/thomashikaru/ai-intelligibility)).

### Inferences

- Compute MATTR with a fixed window. Do not use raw TTR.
- Report features as distance from a genre baseline (docs vs docs). Keep markdown features separate from prose features, because stripping markup alone can flip a verdict.
- Rates for rare constructions need long texts. At Opus 5.5's 1.1 stacked-noun runs per 1k words in chat, a 500-word document has about half an expected hit.

### Gaps

- No paper found gives a minimum length for each interpretable feature on frontier models.
- El Attar et al. do not say in which direction GPT-5.6-sol's lexical richness departs from human text.

## Ranked candidate features: evidence on Opus >= 4.5, older models only, or against

### Takeaway

Build and test in this order: windowed lexical diversity (high side), sentence-length variation, word length, contrast and salience frames, then document structure. Do not add em-dash, additive-connective, "delve" or lexicon-only inanimate-subject rules for Opus 5.x.

### Cited Findings

Sources as linked in the sections above; key links repeated. "Lint" says whether the feature can be computed without a neural model.

| Rank | Feature | Status on Opus >= 4.5 | Effect | Across genres / generations | Lint |
| --- | --- | --- | --- | --- | --- |
| 1 | High within-text lexical diversity (MTLD/MATTR) | **Supported** | d +1.4 Opus 5, +1.1 Opus 5.5 ([data](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-features.json)) | Holds in 5 domains and 10 models ([EMNLP](https://arxiv.org/html/2608.27855)), news, narratives, web; conflict only with raw TTR or corpus-level measures | Yes |
| 2 | Contrast and salience frames (*rather than*, "more than a _ it", "this matters", *instead*) | **Supported** | 8x, 98x, 116x, 2.5x human in Opus 5.5 ([rates](https://graphite.io/articles/ai-tells-opus-5-5-update/term-rates.json)) | Web articles only; phrases change with each release | Yes |
| 3 | Low sentence-length variation | **Supported, small** | d -0.3; SD/mean 0.42 vs 0.64 (computed) | Same direction in all ten models; noisy human baseline | Yes |
| 4 | Longer words | **Supported, shrinking** | d +0.7 Opus 5, +0.4 Opus 5.5; +1.6 GPT-6 Astra | Also engineering, statistics, news; confounded by topic | Yes |
| 5 | Structure: all steps covered, thesis first, proposal last | **Supported** (Opus 4.7, 4.8) | 6.1-7.4 vs 5.3 steps ([CARS](https://arxiv.org/html/2610.01353)); 29% vs 12% support-to-proposal ([essays](https://arxiv.org/html/2606.01736)) | Introductions, op-eds; fiction analogue on Sonnet 4.6 | Needs an LLM |
| 6 | Closing paragraph echoes the opening | **Supported, fading** | 0.20 vs 0.12 Opus 5; 0.51 Opus 4 | Web articles only | Yes (overlap) |
| 7 | Rare word pairs | **Supported** | 1.85x Opus 5.5, 2.4x Opus 5, essays (digitised) | Domain-dependent; dense human genres trip it | Needs a reference n-gram table |
| 8 | High comma rate | **Supported for Opus 5.x, small** | d +0.2; 65.7 vs 54.3 per 1k | Absent in Opus 4.6 (54.4) and reversed in Opus 4 (47.8); rises in rewrites by Sonnet 4.6 and others | Yes |
| 9 | Few contractions, *I*, asides | **Supported, register-bound** | *I* at 0.11x, *we* at 0.15x human in Opus 5.5 | Prompt-sensitive; no use in formal docs | Yes |
| 10 | Reduced object relatives | **Mixed** | 2.2x chat, 1.3x coding, 1.1x essays in Opus 5.5 (digitised) | Genre-dependent; GPT-5.6 below human in essays | Parser |
| 11 | Inanimate subject + animate verb | **Mixed** | 4.1x student essays with an LLM judge | No adult or technical baseline; lexicon version AUC 0.50 on HAP-E (own earlier test) | Judge needed |
| 12 | Stacked nouns | **Mixed** | 2.8x chat, 0.74x coding, 1.0x essays in Opus 5.5 (digitised) | Below Wikipedia's rate even in chat | Parser or tagger |
| 13 | Nominalisation, attributive adjectives, phrasal coordination | **Not tested on Opus**; Haiku 4.5 pooled | LLM +0.47 vs expert -0.92 (standardised) | Most consistent Biber result on older models | Suffix lexicon |
| 14 | Subject *that*-clauses, present participial clauses | **Older models only** | See field guide (2-5x) | Stable over RAID genres | Partly |
| 15 | Dependency length and depth | **Against** as a tell | Opus 5.5 1.03x coding, 0.98x essays (digitised) | Depth *falls* in post-2022 abstracts | Parser |
| 16 | "Not X, it's Y" (strict form) | **Against** for Opus 5.5 | d -0.1; was 0.71 per 1k in Opus 4 | Fading in Claude and GPT | Yes |
| 17 | Additive connectives | **Against** for Opus 5.x | 0.00-0.03x human | Strong only for Gemini 3.1 | Yes |
| 18 | "Delve"-type words | **Against** for Opus 5.x | d 0.0 / -0.1 | Alive in Gemini 3.1 and in published abstracts | Yes |
| 19 | Em dash, semicolon | **Against** | d about 0 or slightly negative | Flips with each release | Yes |
| 20 | Low lexical diversity | **Reversed** | see rank 1 | - | - |

### Inferences

- The order weighs evidence on Opus 5.x first, then effect size, then computability. It is my judgement, not a published ranking.
- Rank 1 is a detection signal, not proof of bad prose. As a writing rule it corresponds to "repeat the same term instead of rotating synonyms", which fits the linter's distance-until-a-term-returns feature.
- The fastest check for all lint-computable rows is to run them on Graphite's released articles (human, Opus 4 to 5.5), then on the OSF extension of HAP-E for Haiku 4.5.

### Gaps

- Rows 1-4, 6, 8 and 9 rest heavily on one industry dataset with one prompt and a noisy human side. Independent papers confirm the direction for rows 1, 4 and 8, but not on Opus.
- Graphite's raw articles are linked from its [update page](https://graphite.io/research/ai-tells-opus-5-5-update) as a Google Drive folder; I did not open or check it. I could not open the OSF deposit: osf.io is blocked in this session.
