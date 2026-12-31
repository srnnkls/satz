# Explainable slop score and hints

How the sources were read: for most papers I searched the full text and read the passages that matter here, not the whole paper. **[S]** marks a source of which I know only the abstract, the introduction or a search snippet. Reading date: 2026-12-31. "Mark" means a place that a `std/clarity` pattern reports.

Two older notes hold the slop taxonomy, the LAMP edits and the detector failures, so they are only cited here: `../Lint rules for readable prose/slop_perception_and_repair.md` and `../Prose tells of recent Opus models/interpretable_features_literature.md`.

## Which model forms explain themselves exactly and lose little accuracy?

### Takeaway
An additive model over meaningful counts is enough: with noisy human labels and small data, black boxes gain little, and a sparse linear model with bounded or stepped inputs explains itself exactly. Plain logistic regression on raw values is the weak member of the family, so the shape of each input (cap, steps) matters more than a larger model class.

### Cited Findings

**No general gap between additive and black-box models**
- 20 tabular datasets, 14 models, 68,500 runs, average rank (1 is best): CatBoost 2.93, **EBM 4.08**, MLP 5.25, random forest 5.45, XGBoost 5.73, TabNet 8.10, **logistic regression 10.60**, decision tree 12.30. On the classification sets EBM ties with CatBoost at 3.55 — [Kruschel et al. 2024](https://arxiv.org/abs/2409.14429)
- AUROC on five datasets. The smaller the data, the better the simple models — [InterpretML](https://arxiv.org/abs/1909.09223)

| Rows, features | EBM | Logistic regression | Random forest | XGBoost |
|---|---|---|---|---|
| 303, 13 | 0.916 | 0.895 | 0.89 | 0.87 |
| 569, 30 | 0.995 | 0.995 | 0.992 | 0.995 |
| 7,043, 19 | 0.851 | 0.804 | 0.824 | 0.85 |
| 32,561, 14 | 0.928 | 0.907 | 0.903 | 0.922 |
| 284,807, 30 | 0.975 | 0.979 | 0.95 | 0.981 |

- Clinical prediction, 71 studies: in 145 comparisons at low risk of bias, the difference in logit(AUC) between machine learning and logistic regression is 0.00 (−0.18 to 0.18). In 137 at high risk of bias it is 0.34 in favour of machine learning **[S]** — [Christodoulou et al. 2019](https://pubmed.ncbi.nlm.nih.gov/30763612)
- Rudin et al.: "there is almost always a tradeoff of accuracy with sparsity (particularly for extremely small models)", but "no evidence of a general tradeoff of accuracy with interpretability" — [Rudin et al. 2021](https://arxiv.org/abs/2103.11251)
- A practical test: if several different methods reach similar accuracy on the data, a simple and accurate model probably exists **[S]** — [Semenova et al.](https://arxiv.org/abs/1908.01755)

**Scorecards with whole-number weights**
- Rounding L1 logistic regression gives poor scorecards: strong L1 shrinks the weights, and rounding adds loss. FasterRisk searches for the subset with L0, keeps a pool of near-equal solutions and rounds along several multipliers. It beats RiskSLIM on six datasets, runs in minutes on a laptop and needs no commercial solver (authors' own tests) — [FasterRisk](https://arxiv.org/abs/2210.05846)
- GroupFasterRisk adds a limit on the number of variables, monotone steps per variable and a choice among equally good models. In-hospital mortality, AUROC: 10 variables 0.813 against 0.775 for OASIS; 15 variables 0.836 against 0.795 for SAPS II; on the external set 40 variables 0.864 against 0.873 for APACHE IVa with 142 — [GroupFasterRisk](https://arxiv.org/abs/2311.13015)
- SLIM minimises the 0–1 loss and suits a fixed yes/no limit. RiskSLIM minimises the logistic loss and suits ranking and calibration — [Ustun & Rudin](https://arxiv.org/abs/1610.00168)
- A continuous input split into "x ≥ threshold" steps turns a linear model into a GAM. The solver copes with thousands of strongly correlated features in minutes — [FastSparse](https://arxiv.org/abs/2202.11389)

**Text and preference data**
- A pairwise model that is linear in feature differences keeps much of the signal. Sparse features reach AUC 0.672, a fine-tuned reward model 0.766. That is 67% of the reward model's gain over chance, with **four active features per input on average**. Length enters as a control variable — [WIMHF, ICLR 2026](https://arxiv.org/abs/2510.26202)
- Compositional preference models score 13 named qualities and combine them with logistic regression on the pair difference. Best-of-16 answers chosen this way win 81.0% (features from GPT-3.5) or 74.2% (features from Flan-T5) against the base model on HH-RLHF; a standard preference model wins 58.8%. On SHP the gap is small (67.2%, 58.0% and 56.4%). An LLM was the judge. They also resist over-optimisation better — [Go et al., ICLR 2024](https://arxiv.org/abs/2310.13011)
- Slop labels from copy-editors: L2 logistic regression reaches AUROC 0.64 ± 0.06, PCA with LDA 0.68 ± 0.09, both on syntax features only. *All* features together do worse (0.59, 0.57) — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- **Ranking passages that ICLR reviewers flagged as AI-like**: a Gaussian model on style features 0.795, Gaussian naive Bayes on style features 0.787, logistic regression on style features 0.765, word naive Bayes 0.724, RoBERTa 0.715, word logistic regression 0.688, DeBERTa 0.660. All were trained to detect AI text, not on the reviewers' labels — [Deslopper](https://arxiv.org/abs/2612.41139), Table 6
- In the same table, word logistic regression loses 0.164 to 0.208 AUROC when one planted cue reverses its meaning, and word naive Bayes at most 0.013. False alarms on human papers: 9.6% against 3.3% — [Deslopper](https://arxiv.org/abs/2612.41139)

**A published score of the kind we want**
- Deslopper's slop index is a plain mean of means. Each feature's deviation from a human reference is adjusted for length, clipped to ±3 and given a fixed sign. Features correlated at |r| ≥ 0.90 form a group. Groups are averaged into six categories, categories into the index. The report is one table with a before and an after column per category (0.486 → 0.118 in the worked example) — [Deslopper](https://arxiv.org/abs/2612.41139)
- It has not been tested on readers. The authors list reader comprehension as future work — [Deslopper](https://arxiv.org/abs/2612.41139)

### Inferences
- **Recommended form.** Fit on pairs: P(A worse than B) = σ(Σ wⱼ (fⱼ(A) − fⱼ(B))) with wⱼ ≥ 0, no intercept, and length difference and genre as controls. The score of one file is Σ wⱼ fⱼ, so each rule's points are exact and need no SHAP.
- Let fⱼ be a capped count, for example min(marks, cap), or two or three steps. This is the cheap version of an EBM and stops one repeated pattern from deciding a file. Whether satz can cap inside a sum has to be checked in the engine.
- Whole numbers from 1 to 5 suffice for display ("3 points"). Get them with FasterRisk or by testing several multipliers, not by rounding once.
- Fit EBM or CatBoost once on the same features as a ceiling. If the gap is within the noise of cross-validation, stop there. If it is large, look at the EBM curves and add the step that explains it.
- Expect a modest ceiling. Published AUROC or accuracy for text quality lies between 0.64 and 0.80, and annotators agree only moderately. A cross-validated value far above that would point to a leak, such as origin or length.
- Rule lists suit yes/no categories. They give one reason per file and no ranking, so they fit the gate ("at least 100 words") better than the score.

### Gaps
- No study compares scorecards, EBMs and linear models on pairwise judgements of expository text. The transfer from medical tables is an assumption.
- The FasterRisk paper shows its AUC values as plots, so no exact differences are quoted.
- Deslopper gives no interval or sample size next to its reviewer AUROCs; treat differences of a few points as noise.

## What to do about correlated features?

### Takeaway
Fix the sign from prior knowledge, group features that measure the same thing, keep only those that survive resampling, and show the group's points. A weight whose sign disagrees with the feature's own association must never become a hint.

### Cited Findings
- **A linear weight can be large for a feature that has no relation to the target** (a suppressor: it only cancels noise in another feature). The authors propose the feature's own association with the target as a necessary condition for calling it important. LIME, SHAP, Anchors and permutation importance mostly fail to separate such features — [Wilming et al. 2023](https://arxiv.org/abs/2111.07473), [Wilming et al. 2023, theory](https://arxiv.org/abs/2306.01464)
- Equally accurate GAMs can tell contradictory stories about the same data, and very sparse ones can miss patterns **[S]** — [Chang et al. 2021](https://arxiv.org/abs/2006.06466)
- Correlated terms can cancel each other out. Penalising the correlation makes importances steadier between runs. The price on California Housing was an RMSE of 0.66 instead of 0.59 for a fourfold lower correlation — [Siems et al. 2023](https://arxiv.org/abs/2305.11475)
- **Sign constraints work as regularisation on their own**, without a tuning parameter, when most variables with the same sign are positively correlated. The sign comes from prior knowledge or a first estimate **[S]** — [Meinshausen 2012](https://arxiv.org/abs/1202.0889)
- Stability selection: refit on random halves and keep features chosen in at least 60 to 90% of the runs. Expected number of false picks ≤ q² / ((2π − 1) p), with q features chosen per run, threshold π and p candidates — [Meinshausen & Bühlmann](https://arxiv.org/abs/0809.2932)
- Grouped importance is defined for permutation, refitting and Shapley methods **[S]** — [Au et al. 2021](https://arxiv.org/abs/2104.11688)
- In an essay-scoring study, features were pre-grouped by theory and by clustering on 1 − |r|, and one of each pair above 0.90 was dropped. The authors still warn that importances of correlated features are "not equivalent to a unique causal decomposition" — [Hemenway & Wolfe 2026](https://arxiv.org/abs/2611.33175)

### Inferences
- **Constraint wⱼ ≥ 0 for every mark** has a second benefit: fixing a mark can never raise the score. Without it, a writer who follows a hint can be punished.
- A mark whose weight the constraint sets to zero stays in std/clarity as its own rule but earns no points. Do not report it as evidence of slop.
- Stability bound for our size: with 30 candidate rules, 4 chosen per half and π = 0.9, at most 0.67 false picks are expected. With 8 chosen and π = 0.8 it is 3.6. So keep the scoring set small, or treat weak rules as one group.
- Group by the repair, not only by correlation: "cut", "split", "say it plainly", "name the fact". A group total stays stable when credit moves between its members, and it matches the edit the writer will make.
- **Rates per 1,000 words are not monotone.** Three marks in 1,000 words give 3.0. Cutting 200 words of unmarked padding gives 3.75, so the better text scores worse. Alternatives: marks per paragraph or per sentence, or a count compared with the count expected for that length. Test this on before/after pairs.

### Gaps
- No source tests sign constraints on writing-quality data. e-rater's use of fixed or expert weights was found only in a search snippet; the ETS documents are blocked here.

## When is a contribution a valid reason to rewrite?

### Takeaway
Only when changing that feature improves the text, which correlation in the fit does not show. Test each rule by editing it alone and asking blind readers; features that fail may stay in the score as context but must not produce a hint.

### Cited Findings

**Acceptance is not improvement**
- Counterfactual explanations and causal recourse find changes that flip the model. Where gaming is possible, their improvement rate is close to zero: applicants are told to add commits to GitHub instead of gaining skill. The remedy is to recommend only changes to *causes* of the real outcome — [König et al. 2022, ICR](https://arxiv.org/abs/2210.15709)
- Counterfactuals tell people where they must get to, not how to get there **[S]** — [Karimi et al. 2020](https://arxiv.org/abs/2002.06278)
- Designing a classifier that rewards improvement means solving a causal inference problem **[S]** — [Miller, Milli & Hardt 2020](https://arxiv.org/abs/1910.10362)
- When any reasonable mechanism can steer effort toward improvement, a linear one can **[S]** — [Kleinberg & Raghavan](https://arxiv.org/abs/1807.05307)
- Even in a linear model, a feature's reason for the prediction and a feasible change are two different things. Ustun et al. sort features into actionable, conditionally changeable and immutable ones, and list "flipsets": small sets of changes that together bring the case below the limit. Some people have no such set — [Ustun et al. 2019](https://arxiv.org/abs/1809.06514)

**Goodhart**
- Optimising against a learned preference model first helps and then hurts true quality **[S]** — [Gao et al. 2022](https://arxiv.org/abs/2210.10760)
- For slop: optimising the score directly led to gaming, and located findings with a check of each change closed 63% of the gap to human papers — [Science or Slop](https://arxiv.org/abs/2610.00531), from the earlier note
- Replacing *use* with *employ* took a detector from 59.9% to below 0.1% AI — [Deslopper](https://arxiv.org/abs/2612.41139)

**How to test a single feature**
- RATE measures the effect of one attribute by rewriting. An LLM's rewrite also changes other things (typos, tone, length), so both sides of the comparison are rewrites: the rewrite and the rewrite of the rewrite. The naive comparison of texts with and without the attribute differs substantially from this, and part of the well-known "length bias" may be an artefact of it — [Reber et al. 2025](https://arxiv.org/abs/2410.11348)
- With content held constant, people mildly dislike length, heavy structure, jargon, flattery and vagueness, while reward models like them — [Bharadwaj et al.](https://arxiv.org/abs/2506.05339), from the earlier note

### Inferences

Sort every input of the score into one of three roles:

| Role | Test | In the score | Shown to the writer |
|---|---|---|---|
| **Hint** | has a place; own association and weight agree in sign; the edited version wins in blind pairs | yes | place and one change |
| **Context** | predicts, but no edit follows (the word score `ai-wording`, genre) | as a gate or a capped term | named once, as "not something to fix" |
| **Control** | explains the label away (length, topic, origin) | in the fit only | no |

- **Reachability rule**, from Ustun's flipsets: report a file only if removing its marks would bring it below the limit. Then every finding can be resolved by its own hints. A score with a large `ai-wording` term breaks this rule, because the writer could follow every hint and still fail, and would then start to swap words.
- So keep `ai-wording` as a gate or a tie-breaker, and fit the points on marks alone. If the wording term adds accuracy on *quality* pairs, check first that it still does so on pairs of the same origin (AI against AI). Otherwise it only recognises the author.
- **Test per rule**, small and affordable: 30 to 50 passages with the mark. Version A: rewrite only the marked place. Version B: rewrite it back into the marked form, so both have gone through the same editor. Blind pairs, count wins. Rules below about 60% wins stay without points. The 60% is a proposal, not a published figure.
- LAMP offers a free first filter: a hint rule should fire less on the expert-edited version than on the draft.
- The gaming risk is lowest where the cheapest way to clear the mark is also the right edit. Prefer patterns over structure ("three clauses after the verb") to patterns over words.

### Gaps
- No published test measures, rule by rule, whether clearing a lint finding improves expository text for blind readers.
- RATE was built for reward models. Its use on human judgements is my transfer.

## What exists for text, and what did user studies find?

### Takeaway
Highlights with a named reason help people decide more than a bare score, but what people *like* and what is *faithful* differ, and located comments are often ignored. No study validates an additive, span-linked slop score on readers.

### Cited Findings

**Explained AI-text detection**
- SHAP, LIME and Anchor on three detectors: SHAP is the most faithful and helps users predict the detector. **Users rated LIME most useful, yet it made them worse at predicting it** — [Schoenegger et al.](https://arxiv.org/abs/2408.14252)
- Score only, score plus explanation, or evidence records with linked spans (90 people, 1,620 decisions): evidence records gave 19.8 points more accuracy than the score and 11.3 more than score plus explanation. When the detector was wrong, blind trust was 17.8 and 18.3 points lower — [AGENT-XTrust, EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1539/)
- Showing similar known spans next to the flagged one helps people judge whether a verdict is right, more than token scores do — [ExaGPT](https://arxiv.org/abs/2502.11336)
- Sentences instead of weights: 69% of 52 responses from 13 people preferred a report in natural language — [EMMM](https://arxiv.org/abs/2508.18715)
- TELL trains a detector to output annotated "tells" and reaches AUROC 0.927; its annotations win 72.3% of comparisons on concreteness, falsifiability, coherence, plausibility and grounding **[S]** — [Creo & Ranganath 2026](https://arxiv.org/abs/2605.27921)
- Colouring words by model probability raised human detection of GPT-2 text from 54% to 72% — [GLTR](https://arxiv.org/abs/1906.04043)
- Deceptive reviews, linear bag-of-words model: control 51.1%, highlights alone slightly better, predicted label 61.9%, label with highlights 72.5%, model alone 87.0% — [Lai & Tan 2019](https://arxiv.org/abs/1811.07901)
- Short guidelines and chosen examples *before* the task help too, and explanations from simple models serve people better than those from deep models **[S]** — [Lai et al. 2020](https://arxiv.org/abs/2001.05871)

**Essay scoring and feedback**
- 400 grading traces by 10 tutors: removing the rubric level changes the reconstructed score a lot, removing the evidence spans hardly at all. The authors conclude that spans can be after-the-fact justification **[S]** — [Talsania et al., ACL SRW 2026](https://aclanthology.org/2026.acl-srw.55/)
- Explaining an essay score had no effect on trust or motivation; the grade itself did **[S]** — [Conijn et al. 2023](https://ersearch2.cvtisr.sk/vufind/SummonRecord/FETCH-LOGICAL-c279t-c68cd03a690d255098173a5d05dd6f713e215998fd7f17ce70781c8d06a6eaa3/Details)
- About 1,900 students and 20,000 drafts: teachers' ratings of the feedback barely agree with the students' — [Coyne et al. 2026](https://arxiv.org/abs/2607.14591)
- 13,037 students: estimated uptake of AI comments is 14.1% when they are just shown, and 26.2% when the student has to choose which to act on **[S]** — [Alsaiari et al. 2026](https://arxiv.org/abs/2608.11625)
- Randomised trial, 354 students: comments drafted by AI and chosen by a teaching assistant led to better revisions, d = 0.50 **[S]** — [FeedbackWriter, CHI 2026](https://arxiv.org/abs/2602.16820)

**Slop with reasons**
- The number of marked spans tracks the slop label at ρ = 0.63 (news 0.70, question answering 0.51), and all seven codes add to it — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- Finding the spans automatically is weak: F1 about 0.3 for the best model there — [Shaib et al.](https://arxiv.org/abs/2509.19163), from the earlier note
- Rewriting with Deslopper lowered its own index for all 11 editor models, on 24 passages. Its limits: a check for changed meaning caught 4,555 of 4,558 alterations made with words on its lists, but only 102 of 628 made with other words — [Deslopper](https://arxiv.org/abs/2612.41139)

### Inferences
- Our setting avoids the faithfulness problem that these studies fight: the points *are* the model. What remains open is whether the marks are good reasons.
- The span count alone is a strong baseline. A fitted model must beat "marks per paragraph, all weights 1" out of sample, or it is not worth its table of weights.
- Each finding should name the quality it hurts and the change, not its weight. Do not rely on writers' approval to choose messages, since liked and useful explanations came apart in the one study that measured both.
- A before/after example in the rule documentation is the linter's version of ExaGPT's evidence and of the tutorials.

### Gaps
- Conijn et al. and other education studies sit behind publisher sites that are blocked here.
- No user study of prose-linter messages with a file score was found.
- The group sizes behind AGENT-XTrust are 30 per condition, and the interface changed as a whole, so the gain cannot be credited to the spans alone.

## How should a file-level score be shown, and how many reasons?

### Takeaway
One line per file: the score against its limit and the two or three groups that carry most points; then the places, worst passage first, each with one change. No study fixes a number, but several point to a handful.

### Cited Findings
- People explain with one or two selected causes, not with the complete list, and they ask "why this rather than that" — [Miller 2017](https://arxiv.org/abs/1706.07269)
- Sparsity helps because people handle about 7 ± 2 items at once — [Rudin et al. 2021](https://arxiv.org/abs/2103.11251)
- **New concepts cost readers more than length or repetition** in an explanation **[S]** — [Lage et al. 2019](https://arxiv.org/abs/1902.00006)
- 3,800 participants: with two visible weights, people predict the model better than with eight. They do not follow it more. In the first two experiments a transparent model made them *worse* at noticing its large errors, probably through information overload; a third, set up differently, did not show this — [Poursabzi-Sangdeh et al. 2021](https://arxiv.org/abs/1802.07810)
- In preference data, four features per text carry two thirds of a reward model's gain — [WIMHF](https://arxiv.org/abs/2510.26202)
- Teaching assistants adopted about 3.4 AI comments per essay **[S]** — [FeedbackWriter](https://arxiv.org/abs/2602.16820). Students who opened a feedback list viewed 6.65 comments per draft — [Coyne et al. 2026](https://arxiv.org/abs/2607.14591)
- For developers, a false alarm is any report they won't act on **[S]** — [Tricorder, quoted in a search result](https://www.cs.umd.edu/class/spring2019/cmsc414/papers/tricorder-building-a-program-analysis-ecosystem.pdf). Analysers above about 10% such reports get ignored or switched off **[S, second-hand]** — [survey 2026](https://arxiv.org/abs/2604.27000)

### Inferences
- Proposed output, with invented numbers. Points add up to the score, and the line says what to do first:

```console
notes.md:1:1: warning [slop] 14 points, limit 8: packed sentences 7, trailing comments 4, stacked hedges 3; start at line 42
notes.md:42:1: warning [packed-sentence] four statements in one sentence: give each its own sentence
```

- Rank passages by the points inside a paragraph, not by the single mark. Two or three marks in one paragraph usually need one rewrite.
- Name at most three groups in the file message and leave the rest to the findings. A tail such as "and 2 more" is enough.
- Reuse the rule names. A new term such as "contribution" or "log-odds" is the kind of concept that Lage et al. found costly.
- Give the points, not a probability. The label is subjective, and "73% slop" invites the misuse that the detector studies describe.
- For an LLM that edits with the linter: show places and changes, hide the target score, and allow "leave as is". The earlier note supports this with Science or Slop.
- Set the limit by the share of clean human documents reported, as `ai-wording` does, and count a finding the writer would not act on as an error.

### Gaps
- No experiment varies the number of findings per document while holding their quality constant.
- The 10% figure could not be checked in the original paper, whose host is blocked.
