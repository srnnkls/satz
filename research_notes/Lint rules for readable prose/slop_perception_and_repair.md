# What readers perceive as AI slop, and what expert editors change when they repair LLM text

State of knowledge: December 2026. Scope: expository, technical and argumentative English first; creative-writing studies only where the finding transfers.

How sources are marked:
- No mark: read in the paper, the policy file or the data.
- **[snippet]**: only an abstract or search result was readable.
- **[own analysis]**: computed for these notes from released data or files, not reported by a paper.

Terms used throughout:
- *Detection feature*: marks a text as AI-written. *Quality feature*: makes a text worse to read. The two overlap only partly, and the table under the first question says which is which.
- κ (Cohen's kappa) and AC1 (Gwet's) are agreement scores from about 0 (chance) to 1. AC1 is less distorted when a label is rare.
- ρ is a rank correlation, OR an odds ratio, AUROC a ranking score where 0.5 is chance.

## Which taxonomies exist, and what are their categories, frequencies, agreement values and correlations with overall judgements?

### Takeaway

Two taxonomies carry human evidence on quality: Shaib et al. (what makes a text slop, news and question answering) and Chakrabarty et al. (what editors fix, mostly literary prose). Both agree on padding, redundancy, cliché and vagueness, and in both the annotators agree much better on *where* the problem is than on *which* problem it is or whether the whole text is slop.

### Cited Findings

**Combined taxonomy.** Shaib = [Shaib et al.](https://arxiv.org/abs/2509.19163), share of documents carrying the label and agreement. LAMP = [Chakrabarty et al.](https://arxiv.org/abs/2409.14509), with shares, word changes and gains from the [released edit data](https://github.com/salesforce/creativity_eval/tree/main/Writing_Alignment) [own analysis]. The last two columns are judgements made for these notes, drawn from the evidence below.

| Quality | How often marked | Agreement | Link to overall judgement | Repair seen in edits | Detection or quality | Countable by a linter? |
|---|---|---|---|---|---|---|
| Unnecessary or redundant exposition | LAMP: 17.9% of edits, 61% of paragraphs. Shaib "Structure" (repetition + templates): 74.5% of documents | Structure AC1 0.15, κ 0.13 | Structure among the strongest codes in question answering | Cut: words in the span −89%, 64% deleted outright | Quality | Partly: verbatim or near repetition, trailing explanatory clause, recap sentence |
| Low information density, padding | Shaib: 49.1% | AC1 0.55, κ 0.17 | One of the three strongest predictors (β 0.05) | Cut or replace with a fact | Quality | Weakly, by proxies |
| Irrelevance | Shaib: 69.1% | AC1 0.24, κ 0.17 | Strongest predictor (β 0.06) | Cut, or answer the actual question | Quality | No, needs the task |
| Lack of specificity | LAMP: 10.5% of edits, 48% of paragraphs | not reported alone | Second-strongest link to quality gain (ρ +0.23) | Add: words in the span +84% | Quality | Can be flagged, not repaired |
| Cliché | LAMP: 19.3% of edits, 61% of paragraphs | not reported alone | Strongest link to quality gain (ρ +0.27) | Replace, shorter: −25% | Both | Yes, by phrase lists |
| Tone (includes verbosity, fluency, word complexity) | Shaib: 70.9% | AC1 0.24, κ 0.01 | β 0.05 | Rewrite in plain words | Both | Partly |
| Awkward wording | LAMP: 26.4% of edits | not reported alone | None or slightly negative (ρ −0.09) | Swap words, −14% | Mostly quality | Partly |
| Poor sentence structure | LAMP: 20.1% of edits | not reported alone | None (ρ +0.04) | Recast, length unchanged | Mostly quality | Partly |
| Purple prose | LAMP: 4.4% of edits | not reported alone | ρ +0.12 | Simplify, −43% | Both | Partly |
| Coherence | Shaib: 50.9% | AC1 0.51, κ 0.11 | Significant in news | Reorder, connect | Quality | Hardly |
| Factuality | Shaib: 30.9% | AC1 0.75, κ 0.18 | Among the strongest in question answering | Check, correct, cut | Quality | No |
| Bias, one-sided claims | Shaib: 32.7% | AC1 0.73, κ 0.15 | Significant in news | Neutral wording | Quality | Weakly |
| Contrast with a straw man ("X rather than Y" where nobody holds Y) | about 1 in 10 uses of *rather than* in 2026 papers | κ 0.18, AC1 0.86 | not tested on whole texts | Drop the rejected half | Both | Yes for form, no for the straw man |
| AI vocabulary, em dash, flawless grammar, stock names | see Russell et al. below | experts jointly near-perfect at detection | No proven link to quality | Editors swap some | Detection | Yes |

**Shaib et al., "Measuring AI 'Slop' in Text"** (v3, October 2026)
- The categories come from a survey of 19 experts in language technology, writing, linguistics, philosophy and engineering. Named most often: relevance (9), factuality (7), repetition (7), coherence (6), density (5), verbosity (5), fluency (4), tone (3). One of them called slop "the brazen publishing … of content that wastes a reader's time" — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- Three copy editors with 15–30 years' experience marked 150 news articles and 100 question-answering passages: 1,712 spans, 6.0 per item, 17 tokens long on average — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- They called 34–36% of the texts slop, but rarely the same ones: pairwise κ −0.12, 0.11 and 0.01 (AC1 0.07 to 0.21). On news alone the best pair reached κ 0.29. Overlap of the marked spans was much higher, 0.64–0.80 — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- The paper treats agreement as usable (AC1 above 0.5) only for density, factuality, bias and coherence — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- Human-written texts also received the slop label, so the paper separates the question "is it slop?" from "is it AI?" — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- The authors map the LAMP categories to theirs: cliché and awkward wording → tone; poor sentence structure → coherence; unnecessary exposition → density/repetition; lack of specificity → relevance — [Shaib et al.](https://arxiv.org/abs/2509.19163)

**Chakrabarty, Laban and Wu, "Can AI writing be salvaged?"** (CHI 2025; the LAMP corpus)
- Seven categories, derived from about 1,600 edits by eight writers: cliché, unnecessary/redundant exposition, purple prose, poor sentence structure, lack of specificity and detail, awkward wording, tense inconsistency. "Other" was needed for only 10 of 8,035 edits — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)
- 18 trained writers edited 1,057 paragraphs of about 200 words from three models. Shares: awkward wording 28%, sentence structure 20%, exposition 18%, cliché 17%. About 80% of the material is literary fiction, the rest travel and food writing, essays and advice — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)
- The three models did not differ significantly in quality and showed the same faults in similar proportions — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)
- Three editors working on the same 50 paragraphs overlapped on 0.57 of the spans, but only 0.23 when the category also had to match — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)

**Russell, Karpinska and Iyyer** (ACL 2025) is a taxonomy of detection clues, not of quality
- Five people who use LLMs heavily for writing judged 300 non-fiction articles; their majority vote was wrong once. Their stated clues: vocabulary 53.1%, sentence structure 35.9%, grammar and punctuation 24.8%, originality 23.7%, quotes 22.3%, clarity 19.5%, formatting 15.0%, conclusions 13.1%, formality 12.3%, names and titles 11.7%, tone 9.3%, introductions 7.3%, factuality 7.2% — [Russell et al.](https://arxiv.org/abs/2501.15654)
- Vocabulary is also the clue behind false alarms: 31% of the explanations for wrongly accused human texts cite it. Non-experts flagged "fancy" words and neutral tone, and did so with high confidence (4.03 of 5) at about chance level — [Russell et al.](https://arxiv.org/abs/2501.15654)

**Antislop** (Paech et al., ICLR 2026) is a frequency list, not a perception study
- It collects words and three-word sequences that models overuse against a human baseline, mainly in creative writing ("It's not X, it's Y" 6.3 times as often) — [Paech et al.](https://arxiv.org/abs/2510.15061)
- Training against the list suppresses 83–92% of the patterns while quality stays within 1% of the baseline. Plain token banning collapses quality to 28 of 100. Quality was scored by LLMs only, and the authors ask for replication with human raters — [Paech et al.](https://arxiv.org/abs/2510.15061)

**Work from 2026**
- **Deslopper** defines slop as divergence from a reference corpus of the same domain and task: "slop is not an intrinsic property of a text". Its index uses 177 features. It rose by 0.160 in arXiv papers from 2022 to 2026, against −0.006 from 2018 to 2022. No reader test — [Deslopper](https://arxiv.org/abs/2612.41139)
- **SlopBench** ranks 18 models on excess length, repeated openers, flat paragraph rhythm and 17 constructions, with weights set by hand. No external check confirmed the ranking. The classic lexical tells were at or below the human rate; only the em dash still separated — [SlopBench](https://arxiv.org/abs/2609.33905)
- **Science or Slop** measures six failures in research papers: objects never referred to from another section, text copied between sections, introduction claims with nothing leading up to them, citations not related to other work, figures showing things not needed for the method, and results without one concrete example — [Science or Slop](https://arxiv.org/abs/2610.00531)
- **"Rather than" in research papers**: two reviewers judged 1,000 uses without knowing the source. Almost no use from 2019 annoyed them (1.6% and 0%), against 11.5% and 8.3% of uses from 2026. An estimated 42–51% of 2026 papers contain at least one use that annoys a given reviewer. The reviewers rarely picked the same uses (κ 0.18; 13 of 116). They are also authors of the paper — [Zamaraeva et al.](https://arxiv.org/abs/2610.10092)
- What sets the annoying uses apart: they run the rejected option down, and people other than the annotator more often call that option a straw man (0.28 against 0.12 of items, p = .007). Uses that decline a claim nobody made ("we treat this as X rather than proof of Y") annoyed one reviewer in 52–69% of cases against 8–26% for other uses. A use that grants the rejected option some value seldom annoyed — [Zamaraeva et al.](https://arxiv.org/abs/2610.10092)

### Inferences
- Report findings at the span. Editors overlap on 0.57–0.80 of spans, while their verdicts on the whole text are near chance. A pass/fail verdict claims an agreement that experts do not have.
- Category names in a linter will feel arbitrary to some users: experts who mark the same words often name a different fault. The message should describe the repair, not the category.
- Only two rows of the table are quality problems that are both common and countable by form: redundant exposition and cliché. Relevance, factuality and specificity matter as much but need the task and the facts.

### Gaps
- Shaib et al. have not released their annotations: the [repository](https://github.com/cshaib/slop) says "Coming soon!".
- Neither human taxonomy covers documentation, READMEs, PR text or argumentative blog posts. The nearest are Shaib's news and question answering, and the quarter of the released LAMP data that is not literary fiction.
- LAMP uses GPT-4o, Claude 3.5 Sonnet and Llama 3.1; Shaib uses GPT-4o, Claude 3.5 Sonnet and o1-pro. No editor-annotated study of late-2026 models was found, apart from the *rather than* study.

## Which qualities drive the slop judgement most?

### Takeaway

Relevance, density and tone predict the slop label best, and annotators converge on verbosity. The number of marked passages predicts it better than any single category. In edited paragraphs, replacing clichés and adding specifics go with the largest quality gains, while cutting alone does not.

### Cited Findings

**Predicting the slop label**
- The number of marked spans correlates with the slop label at ρ 0.70 for news, 0.51 for question answering and 0.63 overall — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- All seven codes predict the label significantly. Largest coefficients: relevance 0.06, density 0.05, tone 0.05 — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- The drivers depend on the genre. In news they are coherence, tone, density, relevance and bias; in question answering, factuality and structure — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- They also depend on the person. One annotator's label followed density, relevance, factuality and bias, another's only density, and for the third no single code was significant. The authors say that annotators "converge on verbosity as a core indicator of slop" and diverge on factuality, bias and coherence — [Shaib et al.](https://arxiv.org/abs/2509.19163)

**Which repairs go with quality gains** (1,282 paragraphs, 9,593 edits) [own analysis] of the [LAMP data](https://github.com/salesforce/creativity_eval/tree/main/Writing_Alignment)
- Correlation, within each editor, between the number of edits of a kind and the gain in the editor's own quality score: cliché +0.27, lack of specificity +0.23, unnecessary exposition +0.12, purple prose +0.12, sentence structure +0.04, awkward wording −0.09. The 95% intervals are about ±0.06.
- Correlation between net shortening and gain: about 0.08. Cutting as such explains almost nothing.
- Caveat: the editors scored their own work, so this is an association and not a causal effect.

**What does not drive accusations**
- A study of 25 million Hacker News and Reddit comments compared 421 human comments accused of being AI with 2,048 controls. AI text differs from human text in contractions, formal adverbs, prepositions and sentence-length variance, but none of these predicted an accusation. Longer comments (OR 1.21) and shorter words (OR 0.78 for word length) did — [Miklian and Katsos](https://arxiv.org/abs/2606.12073)
- In the same corpus "slop" makes up 94% of pejorative mentions of AI text, and the share of pejorative labels rose more than tenfold from 2023 to 2026 — [Miklian and Katsos](https://arxiv.org/abs/2606.12073)

**Human preference on single features**
- With content held constant, people slightly dislike each of five features: length, heavy structure, jargon, flattery and vagueness (mean correlation with preference −0.12). Reward models like them (+0.36) — [Bharadwaj et al.](https://arxiv.org/abs/2506.05339)

**Whole papers**
- The six-measure slop score rises as ICLR review ratings fall, on soundness and contribution as well as presentation. It separated rejected from accepted papers above chance in all nine years tested, while AI detectors were below chance in most comparisons — [Science or Slop](https://arxiv.org/abs/2610.00531)

### Inferences
- Rank rules in this order for a quality profile: redundancy and padding; empty or generic statements; cliché and inflated tone; contrasts against positions nobody holds; then rhythm and formatting.
- The number of findings per length is a better summary than any single rule, since the span count predicts the label at ρ 0.51–0.70. It should be shown as a density and not as a verdict.
- False importance and uniform structure, both named in the research question, have no separate measurement. False importance is spread across Shaib's tone and density and LAMP's cliché and exposition. Uniform structure sits in "Structure", where annotators barely agree (AC1 0.15).
- Genre profiles are justified by data: the drivers change between news and question answering.

### Gaps
- No study was found that varies one quality at a time in expository text and measures the slop judgement. All rankings are correlations.
- No study was found that isolates significance claims ("this is crucial") and measures reader reaction.

## How do expert edits change text, how many words are removed, and which edits raise preference in blind reading?

### Takeaway

Editors mostly replace, sometimes cut and seldom add. Net shortening is about 6–8% in literary paragraphs and 15–30% in question answering and summaries. Blind readers clearly prefer the human-edited version to an LLM-edited one, and both to the raw draft. Finding the fault is not the bottleneck; rewriting it well is.

### Cited Findings

**Operations**
- In LAMP, 74% of edits replace, 18% delete and 8% insert. 70% of the edits other than deletions keep the meaning — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)
- Better drafts get fewer edits: 10.2 for paragraphs scored 2, against 2.4 for those scored 10. Wording and cliché edits fall as quality rises, while edits for exposition and missing specifics stay constant — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)

**Length, LAMP** [own analysis] of the [released data](https://github.com/salesforce/creativity_eval/tree/main/Writing_Alignment)
- Net change −8.3% of all words; median paragraph −5.8%, middle half between −15.9% and +2.1%. 68% of paragraphs got shorter. 39% of the words lie inside an edited span.
- Everything not labelled literary fiction (317 paragraphs, 1,955 edits; mostly travel and food writing and advice columns): −6.5% of all words, median −3.0%, 60% of paragraphs shorter. Called "non-fiction" in the table; six of the 317 are fantasy.

| Category | Share of edits, all / non-fiction | Words inside the span, all / non-fiction | Net effect on the draft, all / non-fiction |
|---|---|---|---|
| Awkward wording | 26.4% / 29.6% | −14% / −1% | −0.4% / 0.0% |
| Poor sentence structure | 20.1% / 22.4% | +1% / +3% | +0.1% / +0.2% |
| Cliché | 19.3% / 18.4% | −25% / −28% | −2.6% / −2.4% |
| Unnecessary exposition | 17.9% / 15.0% | −89% / −91% | −7.5% / −6.0% |
| Lack of specificity | 10.5% / 10.1% | +84% / +93% | +3.4% / +2.5% |
| Purple prose | 4.4% / 3.3% | −43% / −48% | −1.3% / −0.9% |

- Editors differ widely in how much they cut: the median change per editor runs from +3% to −39%.

**Length, expository tasks (Beemo, NAACL 2025)**
- Expert editors revised 2,187 LLM answers. Mean length in tokens, computed here from the paper's Table 3: overall 216.3 → 184.2 (−15%); open questions 186.3 → 128.4 (−31%); closed questions 83.3 → 60.9 (−27%); summaries 143.4 → 98.2 (−32%); free generation 305.6 → 278.1 (−9%); rewriting 250.3 → 242.7 (−3%). Human-written answers averaged 153.3 — [Beemo](https://arxiv.org/abs/2411.04032)
- LLM editors cut far more, to 101.8 and 93.6 tokens overall — [Beemo](https://arxiv.org/abs/2411.04032)
- The experts were asked to change 20–40% of each answer but changed 70% on average, and said that rewriting whole sections can work better than editing parts. The faults they named: over-explained answers, complicated and repetitive vocabulary, repetitive structure, format inconsistencies and factual errors. They look first at passive constructions, repeated elements and odd openings — [Beemo](https://arxiv.org/abs/2411.04032)

**Blind preference**
- 12 writers ranked three versions of the same text, 600 rankings in all. Mean rank: edited by a writer about 1.5 (first in 65% of cases), edited by an LLM 1.99, unedited about 2.5 (last in 60%) — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)
- LLM editors given spans marked by experts did no better than with spans they found themselves. They handle purple prose and trailing explanations well. They fail at specificity, because they add ornament where a fact is missing — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)
- In a follow-up, the best of 20 machine-edited versions, chosen by a quality model trained on expert edits, ranked 1.58, a random edit 2.09 and the first draft 2.26. Applying one expert edit at a time raised the median quality score by 0.2 each — [Chakrabarty et al. 2025](https://arxiv.org/abs/2504.07532)

**Repair by linter-style feedback**
- For research papers, general polishing left the measured slop in place and optimising the score directly led to gaming. Revision that received located findings, and where every change was checked against the evidence, closed 63% of the gap to human papers — [Science or Slop](https://arxiv.org/abs/2610.00531)
- That study tells the reviser to leave a finding alone when the suggested change is not needed, gives it no target score, and reverts any change the records do not support — [Science or Slop](https://arxiv.org/abs/2610.00531)
- Unguided model revision can make things worse. In papers revised by GPT-5.6, 33.3% of the *rather than* uses annoyed one reviewer, against none in the first drafts. Claude models rose from 10.2% to 22.7%, by adding contrasts that decline a claim. GPT-6 did not get worse — [Zamaraeva et al.](https://arxiv.org/abs/2610.10092)

**Other post-editing evidence**
- 81 people edited LLM drafts to match their own style. The result stayed closer to LLM text than to their own writing and was less varied than unassisted writing, yet they judged it as representative of their style as their own text — [Baumler et al.](https://arxiv.org/abs/2604.24444)
- In audio descriptions, 82–83% of deleted clips repeated what a neighbouring description already said, and 88% of the insertions in the weaker draft condition added information the draft lacked. The reasons were classified by a model — [Do et al.](https://arxiv.org/abs/2605.05348)
- A shorter text is not automatically an easier one. Training a model with a length penalty alone pushes it toward compressed syntax with stacked nouns and long dependencies — [Clark et al.](https://arxiv.org/abs/2610.29162)

### Inferences
- Three repairs cover most edits, and a rule message should name one of them: **cut** (redundant exposition, recap, trailing explanation), **replace with plain words** (cliché, inflated tone, purple prose), **add the missing fact** (vague or generic claims).
- The "add" repair must never be automated. An LLM asked to be specific invents or decorates. The message should ask for the fact, or offer deletion.
- A linter that only rewards shortening will miss the second-best repair and can push writers toward compressed syntax. Pair every length or density rule with a check for stacked nouns and dropped connectives.
- For an LLM that uses the linter as feedback: give located findings, allow "leave as is", set no target score and check facts after revision.
- Expect roughly 15–30% shorter text from good editing of question-like expository output, and well under 10% for prose that was already on topic.

### Gaps
- Beemo's models are open-weight systems from 2023–2024, so its length figures may not hold for late-2026 models.
- No study was found that has readers rate edited expository text blind, edit type by edit type.
- No study was found that measures merging and reordering separately. LAMP counts both as replacements.

## When do readers prefer AI text over human text, and does that survive disclosure, expertise or longer reading?

### Takeaway

Lay readers often like AI text as much as human text, or better, in short blind readings. Trained readers prefer human text unless the model was fine-tuned on a good author. Disclosure lowers ratings. Liking is not understanding: in the one study that tested both, readers rated the texts alike and understood the human ones better.

### Cited Findings

**Expertise**
- Blind comparison of literary excerpts up to 450 words, by 28 trained writers and 516 college-educated lay readers. Against prompted models, the trained readers clearly preferred human text (OR for AI 0.13 on quality). Lay readers preferred AI on quality (OR 1.82) and had no preference on style (1.06). Agreement among trained readers was κ 0.41–0.58, among lay readers 0.08–0.10 — [Chakrabarty, Ginsburg and Dhillon](https://arxiv.org/abs/2510.13939)
- After fine-tuning on one author's works both groups preferred AI (OR 1.87 and 5.42), and the share recognised by a detector fell from 97% to 3% — [Chakrabarty, Ginsburg and Dhillon](https://arxiv.org/abs/2510.13939)
- Texts that a detector scored as AI-like were less preferred by trained readers only. Cliché density explained 16.4% of that effect, and about 1% after fine-tuning — [Chakrabarty, Ginsburg and Dhillon](https://arxiv.org/abs/2510.13939)
- The two groups give different reasons. Lay judges reward text that "flows well", is organised and "easier to follow". Experts quote lines, reward concrete and discriminating observation, and criticise repetition and overwriting — [Chakrabarty and Dhillon](https://arxiv.org/abs/2601.18353)
- 20 readers compared three Italian short stories blind, two by ChatGPT-4o and one by Alberto Moravia. The AI stories were rated slightly higher; the differences were modest and the sample is tiny — [Farrell](https://arxiv.org/abs/2601.17363)

**Rating against understanding (expository text)**
- 150 readers judged plain-language medical summaries. No LLM version was rated higher than the human one on any dimension, and there was no significant difference on simplicity, informativeness, coherence or faithfulness. Readers of the human version answered significantly more comprehension questions correctly; free recall did not differ significantly — [Guo et al.](https://arxiv.org/abs/2505.10409)
- Every subjective rating still correlated with comprehension, faithfulness and necessary background most of all. Of the ten automated metrics only a question-answering metric did — [Guo et al.](https://arxiv.org/abs/2505.10409)

**Disclosure**
- 261 participants gave 990 evaluations. Learning that AI was involved lowered perceived trustworthiness, caring, competence and likability, more so with a larger AI share, and most in social and interpersonal writing. 38.6% of the open responses were neutral or positive, mostly for shares under 50% and for descriptive or argumentative writing — [Nakano et al.](https://arxiv.org/abs/2510.24011)
- Disclosure lowers quality ratings most when AI generated new content, and more among people confident in their own writing **[snippet]** — [Li et al.](https://arxiv.org/abs/2410.04545)
- 1,970 people rated the same human-written news article. Stating AI involvement lowered the rating modestly **[snippet]** — [disclosure study](https://arxiv.org/abs/2507.01418)
- 1,682 participants gave stories *claimed* to be human higher marks whoever wrote them, and guessed the true author at 40% and 52% in two follow-ups **[snippet]** — [Cambridge University Press release](https://www.eurekalert.org/news-releases/1138206)

**Format preference**
- In existing preference data, people picked the more structured answer 65.5% of the time and the one with more jargon 54.4%. In controlled pairs with equal content the preference turns slightly negative — [Bharadwaj et al.](https://arxiv.org/abs/2506.05339)

### Inferences
- "Readers like it" is weak evidence for a rule or against one. Lay raters barely agree, and equal ratings can hide lower comprehension.
- The linter's target should be the trained reader's judgement and measured comprehension. Lay approval is mostly about flow and organisation, which current models already deliver.
- Disclosure effects concern the author's reputation and not the text, so a linter cannot repair them.

### Gaps
- No study was found on longer reading or repeated exposure. Every preference study here is a single exposure to a short text. Whether AI text wears readers out over many pages is a common claim without a test.
- No blind preference study of human against AI documentation or READMEs was found for 2025–2026.
- Guo et al. show the comprehension gap in a figure, and the effect size could not be extracted.

## What do practitioner accounts of slop in documentation, PRs, READMEs and technical blogs complain about, and which complaints recur?

### Takeaway

Maintainers complain about cost to the reader: too long, unverified, beside the point, not understood by the submitter. Verbosity is the only complaint about prose that recurs across independent projects, and none of the 52 policies read for these notes names a style marker such as the em dash, emoji or bullets.

### Cited Findings

**Why maintainers reject PRs as slop**
- 1,786 PRs that maintainers of 76 major repositories called AI slop, July 2024 to July 2026: 97.9% were closed unmerged, at a median of 6 hours — [Raskin et al.](https://arxiv.org/abs/2611.15159)
- Reasons by number of PRs, all repositories (without two outlier repositories): none given 439 (100); breach of AI policy 141 (90); absurd changes 122 (99); "looks AI to me" 117 (79); pointless change 92 (73); breach of contribution rules 88 (87); insufficient verification 67 (64); incorrect fix 64 (56); description or changes inconsistent 49 (42); speculative change 46 (35); wrong size 37 (33); AI fingerprint 7 — [Raskin et al.](https://arxiv.org/abs/2611.15159)

**What developers say in discussions**
- 1,154 Reddit and Hacker News posts, 15 codes. Main themes are the burden on reviewers, the loss of trust and the incentives behind the volume. For documentation and tutorials the complaint is missing key information and code samples. Markers named are emoji, comments narrating each step and verbose style; suggested remedies include limits on PR size. Coding was done by an LLM with human checks — [Baltes et al.](https://arxiv.org/abs/2603.27249)

**What policies regulate**
- 281 policies from the top 2,000 repositories plus 36 other projects: 83.3% permit AI code and 14.9% forbid it; 67.3% demand substantial human involvement; 48.8% require disclosure; 42.3% regulate communication such as issues, PR texts and comments — [Hora et al.](https://arxiv.org/abs/2609.07542)

**What the policies say about prose** [own analysis: 52 policy files pinned by that paper, searched by pattern and checked by eye; not a random sample]
- *Verbosity as the defect*, about six independent origins:
  - "AI is very good at being overly verbose and including noise that distracts from the main point" — [Ghostty](https://github.com/ghostty-org/ghostty/blob/09ff85b2ac7b4204bbc48b5c7010adf0bdfb36d8/AI_POLICY.md); [RustPython](https://github.com/RustPython/.github/blob/207549dc7db5d46a81ee09224a50d99a7e462f50/AI_POLICY.md) uses the same text, so the two count once
  - "overly verbose, contain unsupported or hallucinated claims" — [Starship](https://github.com/starship/starship/blob/8eb25b8130d1b7bf0c98c71d6f978224814b5208/AI_POLICY.md)
  - "walls of unreviewed prose, scaffolding without behaviour, tests that do not exercise the change, padded commit messages" — [Apache Flink](https://github.com/apache/flink/blob/5004b5bee5e7ee4e6ce931ea61b98006addbf6ea/AGENTS.md)
  - "AI-generated descriptions are often long, repetitive, or inaccurate. Trim them and make sure they match what the code actually does." — [Actual Budget](https://github.com/actualbudget/actual/blob/566ee382906af9b20b66c3fbcb063bb2348f4aa1/packages/docs/docs/contributing/ai-usage-policy.md)
  - "Keep PR descriptions short and specific. If you can't describe your change in a few sentences, you probably don't understand it well enough to submit it." — [DSPy](https://github.com/stanfordnlp/dspy/blob/027d9f45f4d60aedadee3fd587d1f4f3584567df/CONTRIBUTING.md)
  - A concise evidence section is required — [OpenClaw](https://github.com/openclaw/openclaw/blob/94b27740985a4b6a270c95207501afe13ba20cf0/CONTRIBUTING.md)
- *Own words in communication*, about 14 projects, for example [Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/70d9ec7f3d452789d04dce81dc02db0b3b778bb5/doc/AI_POLICY.md), [DuckDB](https://github.com/duckdb/duckdb/blob/7c0fa265df67f4d8ed5cc4f94910c5677d127afd/AI_POLICY.md), [Nextcloud](https://github.com/nextcloud/server/blob/795b12252df8c7f863544716f2c80292bde5ed52/.github/CONTRIBUTING.md), [OBS Studio](https://github.com/obsproject/obs-studio/blob/9d38a938318aa32906e3727be30a972a3ecd0d94/CONTRIBUTING.md) and [PostHog](https://github.com/posthog/posthog/blob/e8858fdabe15cce244324d360f067c814bfebc56/AI_POLICY.md).
- *Cost shifted to the reader*: "Unreviewed AI output shifts the burden of verification onto the other party" — [PyTorch](https://github.com/pytorch/pytorch/blob/17c69925f67b564d6d50c32a2cf4036f483e0e1a/AI_POLICY.md). Requests asks for "a reasonable signal-to-noise ratio" — [Requests](https://github.com/psf/requests/blob/f361ead047be5cb873174218582f7d8b9fcd9f49/.github/AI_POLICY.md)
- *Comments that repeat the code* are "the fastest tell of an unreviewed PR" — [Kornia](https://github.com/kornia/kornia/blob/b4f5a78a13891c7ac4c1cd9695941380273e981d/AI_POLICY.md)
- *Style markers* (em dash, emoji, bullets, tone): named by none of the 52.

**A prose linter for PR descriptions, tried and rejected** (read through a summarising fetch tool, so the wording is not verified)
- An OpenTelemetry project proposed a check in September 2026 with a limit of 2,000 characters, at most five headings, an average sentence of at most 30 words, a list of filler words and a test for empty templates. It would have rejected 59 of 341 recent PRs (17.3%). Of 1,687 PRs by humans it would have rejected 142 (8.4%): 70 for length, 63 for an empty template, 21 for headings, 4 for long sentences. It was closed after six days, with the objection that a rigid pass/fail script is not the right baseline — [PR 3307](https://github.com/open-telemetry/opentelemetry-ebpf-instrumentation/pull/3307)

**Wikipedia**
- The page "Signs of AI writing" states that its list is descriptive and that the signs are not the problem: "Please do not merely treat these signs as the problems to be fixed; that could just make detection harder." — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Its most common signs as of December 2026 include Markdown, disclaimers about source availability, vague statements of connection, and undue emphasis on identification in sources — [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

**Further accounts, search results only**
- DebOps bans openings such as "Here is a summary of the changes" and bullet lists of changes **[snippet]** — [DebOps](https://docs.debops.org/en/stable-3.3/meta/policy/ai-contributions.html)
- A Linux Foundation survey with 234 respondents puts low-quality AI submissions at about 25% of new PRs **[snippet]** — [Phoronix](https://www.phoronix.com/news/Linux-Foundation-25p-AI-Slop)
- A LessWrong post describes LLM text as "very thin" and "style over substance" **[snippet]** — [LessWrong](https://www.lesswrong.com/posts/yBM2rQ6AJY6MoRGFQ/llm-style-slop-is-absolutely-everywhere)

### Inferences

Complaints ranked by how many independent sources carry them:
1. *Too long for what it says*: six policy origins, the developer discussions, the annotators in Shaib et al. and the editors in Beemo.
2. *Unverified or unsupported claims*: several policies, the PR study, Shaib's factuality code.
3. *Beside the point or generic, key information missing*: the PR study, the developer discussions, Shaib's relevance code, LAMP's specificity category.
4. *Restates what is already visible* (diff, code, previous sentence): Kornia, DebOps, LAMP's exposition category, the audio-description study.
5. *Looks like AI*: frequent as a gut reaction (117 PRs), almost never explained by a named marker.

For the linter:
- A technical-documentation profile should lead with repetition of adjacent content, recap and announcement sentences, missing concrete detail, and length for the document type.
- Hard limits on length hit human authors too, and maintainers rejected the pass/fail gate. Advisory findings fit the evidence better.

### Gaps
- No systematic study of complaints about READMEs or technical blogs was found. Several blogs and forums were unreachable from this machine, so that part rests on snippets.
- The count of policies rests on pattern search in a non-random set and may miss complaints in other words.

## Which qualities have been measured automatically, with what features and what accuracy against human labels?

### Takeaway

Nothing measured so far reproduces human slop judgements well. The best feature model reaches AUROC 0.68, LLM judges are at chance on the label, and AI detectors are near chance on quality once both texts have the same origin. A model trained on expert edits does best, at 74% on pairwise quality.

### Cited Findings

**The slop label**
- Feature models: syntax features alone do best, with AUROC 0.64 ± 0.06 or 0.68 ± 0.09 depending on the classifier; word-level and standard text metrics do worse — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- LLM judges against the human label: GPT-5 κ 0.01, DeepSeek-V3 −0.01, o3-mini 0.03. They call only 3–8% of texts slop, where humans say about 35% — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- Marking the passages: GPT-5 reaches precision and recall of about 0.14 and 0.11. A fine-tuned 7B model reaches 0.32 and 0.30 — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- Asked about one code at a time, LLMs detect that a problem is present somewhere (mean F1 0.84) but not where (precision 0.16, recall 0.03). GPT-5 flagged every article for low density, humans about a third — [Shaib et al.](https://arxiv.org/abs/2509.19163)
- Features tried per code: density by token entropy and idea density, repetition by compression ratio, templates by repeated part-of-speech sequences, verbosity by length, bias by a subjectivity lexicon, complexity by readability formulas — [Shaib et al.](https://arxiv.org/abs/2509.19163)

**Editable spans in LAMP**
- LLMs with examples overlap with expert spans at 0.46, or about 0.21 with the right category. Experts among themselves reach 0.57 and 0.23 — [Chakrabarty et al.](https://arxiv.org/abs/2409.14509)

**Pairwise writing quality** (4,729 judgements)
- A small model trained on expert edits 74.3%, zero-shot LLM judges 40.9% (GPT-4o) to 64.3% (o3), a general reward model 60.5% — [Chakrabarty et al. 2025](https://arxiv.org/abs/2504.07532)
- **A detector is not a quality measure.** Pangram scores 100% where AI competes with human text, but 56.5% on raw against edited AI text, 47.3% on human against human and 48.4% on the LM Arena pairs — [Chakrabarty et al. 2025](https://arxiv.org/abs/2504.07532)
- Experts agreed with the trained model on 66% of pairs, 72.2% when the scores differed by more than one point and 80% when by more than three — [Chakrabarty et al. 2025](https://arxiv.org/abs/2504.07532)

**Judge bias**
- Reward models and human majorities conflict on 39.4% of pairs that differ in one feature. Reward models prefer the more structured version in 89.5% of cases and the longer one in 60.1%, and are wrong on more than half of the pairs for vagueness and jargon — [Bharadwaj et al.](https://arxiv.org/abs/2506.05339)

**Detectors as editing guides**
- Changing one word (*use* to *employ*) moved Pangram's AI share for a text from 59.9% to below 0.1%, and scores of untouched sentences shifted too. At the other end the detector stayed at 100% while the slop index fell from 0.486 to 0.118 — [Deslopper](https://arxiv.org/abs/2612.41139)

**Paper-level measures** (picking the AI paper of a pair)
- Combined score 85.9%, against 68.7% for the best detector. Single measures: missing cross-references 90.5%, overloaded method figures 80.9%, isolated citations 79.3%, no concrete example 76.4%, text copied between sections 72.3%, unprepared claims 58.6% — [Science or Slop](https://arxiv.org/abs/2610.00531)

**Lexical and rhythm measures**
- Lexical diversity points the wrong way: models were *more* diverse than humans in 72 of 72 comparisons. Rhythm was informative for email only, because pre-ChatGPT corpora differ so much by genre — [SlopBench](https://arxiv.org/abs/2609.33905)

**Commercial web content**
- An LLM-applied checklist reports human–human agreement of κ 0.93 in its second version **[snippet]** — [SlopShape](https://arxiv.org/abs/2609.15369)

### Inferences

What this means per quality:

| Quality | Best available signal | Use in a linter |
|---|---|---|
| Verbatim or near repetition across sections | 8-word overlap | Deterministic rule, solid |
| Recap, announcement, trailing explanation | Sentence patterns | Rule, high value: editors cut about 90% of such words |
| Cliché, inflated tone | Phrase lists by genre | Rule; keep it separate from the AI-vocabulary list used for detection |
| No concrete example, unreferenced figure or table | Structure of the document | Rule for technical documents |
| Low density | Entropy, idea density | Informational at most |
| Vagueness | Unquantified subjects and claims | Flag and ask for the fact |
| Relevance, factuality | None reliable | Leave to a human checklist |
| Lexical diversity, readability formulas | Point the wrong way or carry little | Do not use for quality |

- Keep two scores apart: "reads as AI" (detection) and "wastes the reader's time" (quality). The same rule can feed both, but the evidence for one does not carry over to the other.
- An LLM judge should not calibrate the quality rules. It rewards vagueness, jargon and length, and disagrees with experts on what slop is. The [LAMP edits](https://github.com/salesforce/creativity_eval/tree/main/Writing_Alignment) are the best public calibration set: a quality rule should fire more often on the original than on the edited version.
- That test also catches rules that only detect. A rule that fires equally on drafts and on their expert-edited versions tells nothing about quality.

### Gaps
- No public set of expository or technical text with slop spans marked by several experts was found. LAMP is mostly literary, and Shaib's data is unreleased.
- No linter-style rule set was found that has been validated against human quality judgements. Antislop, SlopBench and Deslopper all lack such a test.
- The correlations between single paper-level measures and review scores were not extracted.
