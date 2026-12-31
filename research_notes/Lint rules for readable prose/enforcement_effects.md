# What happens to text when quality or anti-slop rules are enforced

State: 31 December 2026. English, expository and technical text first; much of the quality evidence is on fiction and essays, and this is marked.

How each source was read:

- [R] full text or the relevant sections and tables read at the source
- [A] abstract only
- [S] search-result snippet only, the host was blocked or not opened
- [local] measurement in this repository

Who judged quality:

- [H] blind human judgement
- [LJ] an LLM judge
- [auto] an automatic check

LLM-judged gains are weak evidence here, because LLM judges have a poor record on this very question (section 4).

## 1. When an LLM revises text from rule or linter feedback, what improves and what gets worse?

### Takeaway
The counted pattern usually falls, and a targeted edit of marked spans is preferred by expert readers over the untouched draft. The costs are drift in meaning and voice and new violations of other rules. Tells can move from format to wording; replacement by a near relative is reported by practitioners but not measured. One study located the bottleneck: finding the bad span is not the hard part, rewriting it is.

### Cited Findings

**What improves**
- Two-step editing (mark the span, rewrite it) was judged by 12 professional writers in 600 rankings. Average rank (1 best, 3 worst): writer-edited 1.5, LLM-edited 1.99, untouched LLM draft 2.51. The untouched draft came last 60% of the time. Fiction and creative non-fiction, 2024 models [R][H] — [Can AI writing be salvaged?](https://arxiv.org/abs/2409.14509)
- In the same study the LLM edits ranked the same (1.99) whether professional writers or the model had marked the spans. The authors conclude that detection "is not the bottleneck" and that the rewriting step sets the result [R][H] — [same](https://arxiv.org/abs/2409.14509)
- Code offers the closest measured linter loop. GPT-4o with Bandit and Pylint findings over up to ten rounds: security issues from over 40% to 13% of snippets, readability violations from over 80% to 11%, reliability warnings from over 50% to 11%. Tests passed rose by about 10 points. A candidate was accepted only if it was no worse than the last one and passed the tests [R][auto] — [Static analysis as a feedback loop](https://arxiv.org/abs/2508.14419)
- Critique loops on multi-constraint instructions help when the critic is good. Mistral gained 4.8% (RealInstruct) and 1.2% (IFEval) with weak feedback, 7.3% and 8.0% when the constraint list was correct, and 22% with stronger feedback on RealInstruct [R][auto] — [DeCRIM](https://arxiv.org/abs/2410.06458)
- Self-revision settles fast. GPT-5.5 revising 50 abstracts over ten rounds made most edits in the first few; at temperature 0 it reached an exact fixed point after 2.6 rounds on average. The authors call this a "model-preferred" region. A Gemini judge preferred round ten on all 10 sampled abstracts, and unnecessary change rose from 1.0 to 1.6 on a 5-point scale. No human judged [R][LJ] — [Recursive self-refinement](https://arxiv.org/abs/2607.22653)

**What gets worse**
- Weak feedback "can cause over-refinement of good responses while failing to fix bad ones" [R] — [DeCRIM, appendix](https://arxiv.org/abs/2410.06458)
- Fixing lint findings creates others. In the GPT-4o loop above, invalid names were introduced 245 times, trailing whitespace 217, lines too long 149 and redefined outer names 140 [R][auto] — [Static analysis as a feedback loop, Table VIII](https://arxiv.org/abs/2508.14419)
- Over 12-turn conversations, vague feedback ("improve it") often plateaus or reverses correctness after the first few turns, while targeted prompts reliably move the quality they name. Ideation, code and maths, not prose [A] — [Another turn, better output?](https://arxiv.org/abs/2509.06770)
- LLMs asked to edit only the grammar of human essays, with expert feedback supplied, still shifted the meaning, often in the conclusion, and in one common direction. Essays written with heavy LLM use were 69% more often neutral on the question, by an LLM classifier, and heavy users more often said that the text was less creative and not in their voice [R] — [How LLMs distort our written language](https://arxiv.org/abs/2603.18161)
- Rewriting 300 personal narratives with GPT-5.4, Sonnet 4.6 and Gemini 3.1 Pro moved all 13 style markers the same way in all three: fewer function words and first-person pronouns, longer words, more punctuation. Mean effect |d| = 1.11. Asking to keep the author's voice cut it to 0.76 (−32%) and kept the direction for 85% of markers. Plain "rewrite" was as strong as "improve" (1.16) [R][auto] — [Voice-preserving prompts study](https://arxiv.org/abs/2604.22142)
- Our own word score sees the same drift. Human texts edited by Opus 5.5 or Sonnet 5.5 score further to the AI side than their originals in 94% of 153 "clearer" edits, 95% of 111 "shorter" edits and 68% of 60 grammar edits. Only 10%, 6% and 0% cross the limit used there [local] — [doc_pairs.md](../Prose%20tells%20of%20recent%20Opus%20models/doc_pairs.md)

**Negative constraints ("do not use X")**
- "Do not use word X" fails in 5% of samples when the word is unlikely and in 44% when it is the natural choice (Qwen2.5-7B, 40,000 samples). In 27% of failures the instruction raised the word's probability, against 13% of successes. Most failures are suppression that never takes hold, not priming. Version 1 of this paper blamed priming for most failures (87.5% in the snippet I saw); version 2 withdraws that reading after measuring the base rate, so do not cite the older number [R][auto] — [Semantic gravity wells, v2](https://arxiv.org/abs/2601.08070)
- Named bans work far better on recent models. With an explicit em-dash ban, em dashes per 1,000 words fell from 11.51 to 3.86 in GPT-4.1, from 8.66 to 1.57 in DeepSeek V3 and from 8.46 to 0 in Claude Opus 4.6. "No markdown" alone took Opus 4.6 to 0.19 [R][auto], single author, not peer reviewed — [The last fingerprint](https://arxiv.org/abs/2603.27006)
- Telling Opus 5 to avoid the stylistic tells of AI prose lowered mean task quality from 0.871 to 0.820 over four benchmarks and did not lower Pangram's score (0.774 to 0.820). The loss sits in factual grounding (0.823 to 0.672) and health answers (0.703 to 0.638); creative writing and instruction following held. n = 100 per benchmark [R][auto, LJ] — [HALO, Table 1](https://arxiv.org/abs/2609.31876)

**Many constraints at once**
- With 500 simple keyword instructions the best of 20 models followed 68%. Three curves of decline: near-perfect up to a knee, steady, and early collapse. Earlier instructions are followed more often, and at high density models drop an instruction outright instead of bending it (up to 35 omissions per variant in Llama 4 Scout) [R][auto] — [How many instructions can LLMs follow at once?](https://arxiv.org/abs/2507.11538)

**Rebound and substitution**
- Direct measurement: in Russian SEO texts, the same model and task with a brief to avoid machine-text features scored 3.44 points lower on formatting features and 1.67 points **higher** on wording features. Without the formatting category the index rises by 2.03 (95% interval 0.90 to 3.14). The brief suppressed what is easy to see, and wording got more machine-like [R][auto] — [Russian study, section 3.1](https://arxiv.org/abs/2611.05385)
- With the exact words and their stems masked, models use synonyms or paraphrase for the forbidden idea; with prompts alone the leftover violations tend to be word forms of the banned word (a 20B reasoning model produced only such violations) [R][auto] — [Taboo study](https://arxiv.org/abs/2607.00601)
- The Antislop pipeline runs at least two rounds because its authors expect new slop: "extra iterations catch slop that emerges after the initial set is banned" (configuration comment) [R] — [Antislop, appendix M](https://arxiv.org/abs/2510.15061)
- A widely used Vale package for agent-written docs has rules for both relatives named in the task. `SemicolonUsage` targets "semicolons used as an em-dash substitute", and `StrawmanContrast` targets the "not X" half "moved to the end of the clause" ("…, rather than walking the whole tree", "…, not the whole store"). This shows that a maintainer met the substitutes in practice; it gives no rate [R] — [vale-ai-tells](https://github.com/tbhb/vale-ai-tells)
- Evidence against a simple swap between model versions: in web articles from Opus 5 to 5.5, em dashes fell from 2.93 to 0.015 per 1,000 words and "rather than" fell as well, from 2.138 to 0.890. The strict "not X, it's Y" went from 0.29 to 0.10, below the human 0.19, while "rather than" stayed at 8 times the human 0.108. The patterns fell unevenly; none rose to replace another [local, from industry counts] — [earlier report](../../reports/Prose%20tells%20of%20recent%20Opus%20models.md)
- A Habr article says that banning "not X, but Y" by prompt made models drop ideas that need a contrast to be stated [S], anecdotal — [Habr](https://habr.com/ru/articles/1032620/)

### Inferences
- A rule that names only a surface form invites the nearest relative. Rules should come in families that share one count: contrast ("not X but Y", "X, not Y", "rather than", "instead of") and clause-joining marks (em dash, semicolon, colon, ", so"). A fix then passes only if the family total falls.
- A revision needs a gate, as in the code loop: accept an edit if no other rule gets worse, meaning is kept and the length does not grow. An unguarded "fix all warnings" loop is the setting in which the losses above were measured.
- Two or three rounds are enough. Later rounds bring small edits and more drift.
- Expect the word score to **rise** when an LLM edits human text for clarity. A finding of the kind "score too high, rewrite" given to an LLM can therefore make the score worse. Deleting and replacing marked spans is safer than rewriting paragraphs.
- Put few rules in the prompt. The rest belong in the linter, which does not forget them.

### Gaps
- No study found measures the em dash to semicolon switch, or "not X but Y" to "rather than", inside one controlled revision.
- No study found runs a prose linter loop on technical documentation with blind human readers.

## 2. What do detector-guided or humanizer rewrites do to quality, meaning and readability?

### Takeaway
Optimising against a detector costs quality in most measurements, and the cost grows with the pressure. Choosing among good candidates with a detector's help cost no judged quality in one study but also evaded much less. Quality rises and the score falls together when the intervention targets writing itself (training on one author's work, expert-style edits).

### Cited Findings

**Quality falls**
- Paraphrase trained by reinforcement learning against detectors (StealthRL): judged quality 2.51 of 5, against 3.78 for plain paraphrase; judged similarity 2.64 against 4.06. Attack success 97.6%. Character swaps (homoglyphs) score 1.97 [R][LJ, gpt-5-nano, 500 texts per method] — [StealthRL, Table 1](https://arxiv.org/abs/2602.08934)
- In the same table, picking the least detectable of several paraphrases kept quality at 3.77 and similarity at 4.02, with weaker evasion (mean attack success 0.78 against 0.98; plain paraphrase 0.72) [R][LJ] — [same](https://arxiv.org/abs/2602.08934)
- GPT-4o preferred the humanized version over the original in 26% of cases for the best commercial humanizers, 15% for the middle tier and 3% for the worst (19 tools, 25 samples each). A humanizer trained against Pangram's own detector won 14% [R][LJ] — [DAMAGE](https://arxiv.org/abs/2501.03437)
- Paraphrase attacks on Opus 5 answers destroyed factual grounding: 0.823 for the original, 0.005 to 0.025 after the attacks. Instruction following fell from 0.960 to 0.18–0.22. On creative writing the loss was small (1.000 to 0.885–0.947) [R][auto, LJ] — [HALO, Table 1](https://arxiv.org/abs/2609.31876)
- Letting Opus 5 query the Pangram score while writing gave quality 0.817 against 0.871 and a detector score of 0.748 against 0.774: a worse text for almost no change. The score run used 30 examples per benchmark and the baseline 100, so the gap is rough [R] — [same](https://arxiv.org/abs/2609.31876)
- Four human raters, Chinese texts, one method at two strengths. From the milder to the stronger setting, fluency fell from 4.02 to 3.81, content preservation from 4.08 to 3.68 and overall quality from 3.89 to 3.72, while "humanness" rose from 3.54 to 3.96. Evasion rose from 80% to 95%. Readers called the text more human and rated it worse [R][H] — [DIAL, Table 2](https://arxiv.org/abs/2605.00924)
- Low detector scores "do not establish output quality", say the authors of a humanizer test on academic abstracts, who did not check meaning [R] — [Academic integrity](https://arxiv.org/abs/2608.11256)

**Quality holds or rises**
- Fine-tuning GPT on one author's complete works turned readers around. MFA-trained readers: quality odds ratio 0.13 against AI with prompting, 1.87 for AI after fine-tuning; fidelity 0.16 to 8.16. General readers: quality 1.82 to 5.42. Pangram flagged 97% of prompted and 3% of fine-tuned excerpts. 28 expert and 516 lay readers, literary excerpts up to 450 words, preregistered [R][H] — [Readers prefer outputs of AI trained on copyrighted books](https://arxiv.org/abs/2510.13939)
- In that study a higher Pangram score predicted lower preference by expert readers under prompting (β = −2.01 for quality, p < 10⁻⁸), and the link was much weaker for lay readers and after fine-tuning. Cliché density explained 16.4% of the detector's effect, three style features together 25.4% [R][H] — [same](https://arxiv.org/abs/2510.13939)
- Removing one "AI style" direction inside the model cut Pangram flags by 73 to 98 points in 8 of 11 models. It cost fluency (−0.76 by an LLM judge, −0.50 by one human rater, who was an author) and, by the human rater, no relevance [R][LJ, weak H] — [AI-like style of post-trained LLMs](https://arxiv.org/abs/2605.30526)
- Detector-guided prompt optimisation in 2023 (SICO) stayed within 0.02 to 0.09 points of human text on readability, against −0.27 for the paraphraser DIPPER. GPT-3.5 era, no unoptimised AI text as a baseline [R][H] — [LLMs can be guided to evade detection](https://arxiv.org/abs/2305.10847)
- Letting a base model supply up to 90% of the words under Opus 5's direction kept average quality at 0.831 against 0.871 with a detector score of 0.245 against 0.774 [R] — [HALO](https://arxiv.org/abs/2609.31876)

**Goodhart before LLMs**
- Rewriting texts to a readability formula: five experiments with 1,169 Navy recruits lowered the grade level by about 6 and gave no practical gain in comprehension, apart from low-ability readers on one learning task with simpler vocabulary. The report concludes that a formula score is neither an effective guideline nor an effective criterion for a writer [S][H] — [Duffy & Kabance 1982, NPRDC report](https://apps.dtic.mil/sti/pdfs/ADA114935.pdf)
- Warning writers that a detector will scan their text changed no measured feature. Judges picked the warned writer as human 54.1% of the time (21 writers, 1,999 comparisons) [A][H] — [Threat of AI detection](https://arxiv.org/abs/2604.23471)
- Press reports describe writers who misspell words, drop commas or avoid ordinary words such as "devoid" to pass detectors [S], anecdotal — [NBC News](https://nbcnews.com/tech/internet/college-students-ai-cheating-detectors-humanizers-rcna253878), [Digital Trends](https://digitaltrends.com/computing/writers-are-now-deliberately-making-mistakes-because-apparently-good-prose-looks-like-ai/)

### Inferences
- The learned word score should not be the target of a revision. It may choose between versions that already passed the quality checks (the StealthRL comparison supports selection over optimisation).
- The score message lists the heavy words. A writer who swaps those words lowers the score and changes nothing for the reader. This is the readability-formula failure again.
- "Score fell" is a side effect to record, never the proof that a revision worked. A useful check is agreement of two signals: the score falls and a blind reader prefers the new version.

### Gaps
- No human study found on technical or expository text that varies detector pressure and measures comprehension.
- The strongest study with both effects (better text, lower score) is on literary fiction with fine-tuning, which a linter cannot do.

## 3. Which interventions reduce slop and keep or raise quality in blind human judgement?

### Takeaway
Editing marked spans, then choosing the best of several edits with a model trained on expert edits, has the best human evidence short of fine-tuning. Author fine-tuning is stronger. Samples in the prompt help style matching a little and do not make experts prefer the text. Antislop's figures come from LLM judges only.

### Cited Findings

| Intervention | Effect | Judge | Text | Source |
|---|---|---|---|---|
| Expert edits by hand | mean rank 1.5 of 3, first in 65% of rankings | 12 writers [H] | fiction, non-fiction | [LAMP](https://arxiv.org/abs/2409.14509) [R] |
| LLM edits of marked spans | mean rank 1.99, draft 2.51 | 12 writers [H] | same | [LAMP](https://arxiv.org/abs/2409.14509) [R] |
| Best of 20 edits, chosen by a reward model trained on expert edits | mean rank 1.58, random edit 2.09, draft 2.26 | 9 writers [H] | fiction, non-fiction, marketing | [AI-Slop to AI-Polish](https://arxiv.org/abs/2504.07532) [R] |
| Prompt with author samples | quality odds ratio 0.13 (experts), 1.82 (lay readers) against human writers | 28 + 516 readers [H] | fiction | [Readers prefer](https://arxiv.org/abs/2510.13939) [R] |
| Fine-tuning on the author | quality odds ratio 1.87 and 5.42 | same [H] | fiction | [Readers prefer](https://arxiv.org/abs/2510.13939) [R] |
| Reinforcement learning on rubrics tuned to rank experts above models | preferred 16 to 2 over the base model | authors of the papers used, small, blind [H] | paper sections | [RL-XAR](https://arxiv.org/abs/2610.38882) [R] |
| "Improve this text" on scientific passages | clearer (d = 0.38), more exciting (0.26), authenticity 0.12, trust 0.10 (n.s.), all in favour of the LLM version | 20 NLP researchers [H] | NLP papers | [Scientific communication](https://arxiv.org/abs/2605.19936) [R] |
| Antislop sampler | 100% of listed patterns removed, judged quality at or above baseline, 69–96% lower throughput | LLM [LJ] | fiction | [Antislop](https://arxiv.org/abs/2510.15061) [R] |
| Antislop fine-tuning (FTPO) | 83–92% suppression, quality within about 1% | LLM [LJ] | fiction | same [R] |
| DPO on the same pairs | 80–82% suppression, quality −5 to −13 points in Table 2 (the text says 6 to 15), lexical diversity down to 74% | LLM [LJ] | fiction | same, Table 2 [R] |
| Banning the tokens outright | quality falls to 28 of 100 at 8,000 patterns | LLM [LJ] | fiction | same [R] |
| Concise web text, half the words | 58% better measured usability; neutral wording 27%, scannable layout 47%, all three 124% | users [H] | web pages, 1997 | [Nielsen](https://www.nngroup.com/articles/how-users-read-on-the-web/) [S] |

- What professionals change in AI text: 74% replacements, 18% deletions, 8% insertions; 70% of the non-deleting edits keep the meaning. From the counts given I compute about 7.5 edits per paragraph (6,468 non-deleting edits over 1,057 paragraphs) [R] — [LAMP](https://arxiv.org/abs/2409.14509)
- The best few-shot examples for finding bad spans: 5 examples beat 2, and 25 brought nothing more [R] — [LAMP, Table 9](https://arxiv.org/abs/2409.14509)
- Five samples of an everyday author beat none on every style-match measure, but adding more samples "affects the four metrics very little", and GPTZero called under 55% of the texts human in every setting, often under 20%. News and email are imitated better than blogs and forums [R][auto] — [Catch me if you can](https://arxiv.org/abs/2509.14543)

**Practitioner tests (self-reported, small, LLM judges)**
- `plainly`, a prose linter with an editing agent: post-editing won 95% against the raw draft, a "write human" system prompt 93%, few-shot human examples 77%, on 10 prompts by 10 models. The question was which text reads more human, not which is better. The editor works by paragraph and reverts any edit that adds a tell, fails to lower the score or flattens rhythm. Only post-editing raised the variation of sentence length. As a detector the tool fell from AUC 0.82 on 2022 models to 0.67 on 2026 models [R][LJ] — [plainly, eval](https://github.com/Mapika/plainly/tree/HEAD/eval)
- An 11-arm test of a slop linter on Sonnet 5.5: 58.67 of 60 against 56.00 for the best rival skill on 12 public tasks (gap 2.67, 95% interval 1.00 to 4.33). On 6 held-out tasks it was 0.33 behind another skill. Cost per run 2.4 times the baseline [S, through a digest], by the tool's author — [HackerNoon](https://hackernoon.com/can-an-ai-writing-linter-outperform-a-good-prompt), [digest](https://github.com/BuhDuy256/agents-radar/blob/HEAD/digests/2026-10-25/ai-community-en.md)

### Inferences
- The order for a tool without training: mark spans, delete or replace them, generate several candidates for hard spans, choose with a judge anchored on expert text, stop.
- Deletion is under-used as a fix message. Professionals delete in 18% of edits, and halving the words was the largest single gain in the one usability study.
- Lay readers and experts disagree on slop. A project should say whose taste its rules follow; for documentation the experts who read it are the reference.
- The scientific-writing result warns against treating every LLM trait as a defect: domain experts found the LLM version clearer more often than not.

### Gaps
- No blind human test found of Antislop, of a deletion-only pass on LLM text, or of voice samples for documentation. The Antislop authors name human replication as future work.

## 4. How reliable are LLM judges on writing quality, and can they replace a rule?

### Takeaway
Off-the-shelf judges agree with expert writing preferences in 41% to 64% of pairs (chance is 50%), miss slop almost entirely, and prefer model prose to expert prose. A judge tuned on expert text can work for a narrow question. It can add candidates for a human or a second pass; it should not block a merge.

### Cited Findings

**Agreement with experts**
- On 4,729 writing-quality judgements, zero-shot LLMs scored between 40.9% (GPT-4o) and 64.3% (o3), with chance at 50%. Five examples lifted GPT-4o to 54.3%. A small model trained on expert edits reached 74.3%. On AI drafts against edited versions of them, the case closest to a linter, the LLMs scored 38–41%, below chance, and the trained model 73% [R] — [AI-Slop to AI-Polish, Table 2](https://arxiv.org/abs/2504.07532)
- That trained model agreed with experts 66% of the time, 72.2% when its two scores differed by more than one point, and 55% (single expert) when they differed by at most half a point [R][H] — [same](https://arxiv.org/abs/2504.07532)
- Slop labels on news and answers: GPT-5, DeepSeek-V3 and o3-mini agreed with human annotators at κ between −0.01 and 0.03. They called 3–8% of texts slop, humans 34%. Precision 0.25–0.42, recall 0.08–0.12 [R] — [Measuring AI "slop" in text, Table 4](https://arxiv.org/abs/2509.19163)
- Finding the slop spans: GPT-5 had precision 0.13–0.16 and recall 0.10–0.13 at any number of examples, and marked 374 spans where humans marked 135 (news) [R] — [same, Tables 4 and 5](https://arxiv.org/abs/2509.19163)
- Humans agree on where the problem is, not on the verdict. Span overlap between annotators 0.64–0.80; agreement on the label "slop" for the whole text AC1 0.07–0.21. By code: factuality 0.75, bias 0.73, density 0.55, coherence 0.51, but structure 0.15, tone and relevance 0.24 [R][H] — [same](https://arxiv.org/abs/2509.19163)
- Professional writers overlapped on spans at 0.57, and at 0.23 when the category had to match. The best LLM reached 0.46 and 0.21 [R] — [LAMP, Table 9](https://arxiv.org/abs/2409.14509)

**Biases**
- Own kind: asked which paper section is better, Opus 4.8 and GPT-5.6 chose the model's text over the published expert text in 63.5% to 84.6% of cases. With generated rubrics the model won 100%. After the rubrics were tuned to rank experts first, the human won 75% in both reported comparisons (small validation set: 5 papers). Weak judge models still failed with the tuned rubrics on two of three domains [R] — [RL-XAR, section 4.2, Figures 15 and 17](https://arxiv.org/abs/2610.38882)
- Labels: in a design without style cues, self-preference disappeared when authorship was hidden and came back with the bare labels "self" and "other" [A] — [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1571/)
- Formatting: the largest bias in a test of five judges, 0.10 to 0.76, mostly in favour of Markdown over plain prose. Position bias at most 0.04 [A] — [Judge debiasing study](https://arxiv.org/abs/2604.23178)
- Length: Llama and Gemini preferred longer answers (+0.24 to +0.44), Sonnet 4 shorter ones (−0.12), GPT-4o was neutral [A] — [same](https://arxiv.org/abs/2604.23178). A study of 21 judges found verbosity bias below 0.011 on MT-Bench [S] — [Reliability without validity](https://arxiv.org/abs/2606.19544). The sources disagree, so length bias has to be tested for the judge in use.
- Creative writing: no LLM reproduced the pattern of human ratings across three comparisons [A] — [AACL 2026](https://aclanthology.org/2026.aacl-long.203/)

### Inferences
- What rules cannot see (relevance, density, wrong claims, a paragraph that says nothing) is where judges were tested and failed on recall. Use one as a question to the writer, with a quote, never as a verdict.
- Ask narrow questions with a checkable answer: "quote the sentence that states the claim of this section", "which sentence can go without loss". Codes with fair human agreement (density, factuality, coherence) are the candidates; tone and structure are not.
- Compare two versions of one text, in both orders, without labels, with formatting stripped. Do not use the model that wrote the text.
- A pass by an uncalibrated judge says little: it under-reports slop by a factor of four to eleven (3–8% against 34%).

### Gaps
- No calibrated judge for technical documentation found. RL-XAR's method (tune the rubric until known good documents beat model drafts) could be copied with pre-2022 documentation; nobody has reported doing so.
- The slop study tested models of 2025. Whether Opus 5 or later detects slop better is unmeasured in what I read.

## 5. How should rule feedback be written, and how many findings and false alarms are tolerated?

### Takeaway
State the place, the problem and a concrete change, at the moment of writing, and keep the share of useless findings under about one in ten. Dropping a few rules nobody can act on raised usefulness more than anything else in Google's review tool. No source gives a tolerated number of findings per page.

### Cited Findings

**False alarms**
- Google counts an "effective false positive" when the developer takes no positive action, even if the warning is right [S] — [Lessons from building static analysis tools at Google](https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/pdf). Reading notes on that paper give the limits: none for checks in the compiler, under 10% for checks in code review, and every check understandable, actionable and easy to fix [S] — [notes by Alastair Reid](https://alastairreid.github.io/RelatedWork/papers/sadowski:cacm:2018)
- A second-hand summary of the Microsoft survey puts the limit at 15–20% [S], not checked against the paper — [ICSE 2020 paper citing Christakis & Bird](https://net.cs.uni-bonn.de/fileadmin/ag/smith/publications/2020_ICSE_Warning.pdf)
- In that survey (375 Microsoft developers) respondents ranked "wrong checks are on by default" as the first obstacle, bad warning messages second and too many false positives third. Missed issues came near the bottom [R, through a review] — [SQAMIA 2025 review](https://ceur-ws.org/Vol-4077/paper17.pdf)
- In interviews, 14 of 20 developers complained about how warnings are presented, and 19 of 20 said that tools do not give enough information to judge the problem and act [R, through a review] — [same](https://ceur-ws.org/Vol-4077/paper17.pdf)
- Google's AutoCommenter, which checks best practices with an LLM, stood at 54% useful comments. Removing 17 rules that could not be acted on raised it to 66% (developers) and from 60% to 74% (raters). Rewritten summaries then brought it to the 80% that Google required for wider release. About 40% of comments were resolved. "Even a few negative user experiences can erode trust" [R] — [AutoCommenter](https://arxiv.org/abs/2405.13565)
- Writing tools: researchers use precision limits of 70%, 80% or 90%. Grammarly reached 92% precision with 51% recall on common learner errors [S] — [Ranalli & Yamashita and related work](https://scholarspace.manoa.hawaii.edu/items/94d8425b-2328-4147-906a-4f95c542abb1)

**Timing and volume**
- The same analyser at Facebook had a 70% fix rate when it commented on the change under review and 0% when its findings came as a list outside the workflow. One case, not a controlled study [S] — [Scaling static analyses at Facebook](https://cacm.acm.org/magazines/2019/8/238344-scaling-static-analyses-at-facebook/pdf)
- More bot comments per pull request go with longer resolution and lower average relevance (7,416 comments, 4,532 PRs). Correlation only [A] — [Reviewer bots on agentic PRs](https://arxiv.org/abs/2604.24450)
- Among 22,000 AI review comments in 178 repositories, those that were short, held a code snippet, concerned one hunk and were asked for by a person led to changes more often [R] — [Does AI code review lead to code changes?](https://arxiv.org/abs/2508.18771)
- For a model, very small batches were worse: after ten rounds 33% of snippets still had convention violations with one issue per round, 18% with two, 14% with three, 11% with five and 12% with all at once [R][auto] — [Static analysis as a feedback loop, Table V](https://arxiv.org/abs/2508.14419)

**Feedback on writing**
- Automated feedback improves student writing with g = 0.55 (20 studies, 84 effects, N = 2,828), with large variation and no significant moderator, so the literature does not say which kind of feedback works [S] — [Fleckenstein et al. 2023](https://www.frontiersin.org/articles/10.3389/frai.2023.1162454)
- LLM feedback against none: revision d = 0.19, N = 459, GPT-3.5 [S] — [Meyer et al. 2024, cited in search results](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsdoj,edsdoj.972426eb29664a6781f5a1977a42f505). LLM suggestions filtered by a teaching assistant against the assistant alone: d = 0.50, N = 354, and more when more suggestions were adopted [R][H] — [FeedbackWriter, CHI 2026](https://arxiv.org/abs/2602.16820)
- Focused or comprehensive correction: the syntheses conflict. One review of ten studies favours focused feedback and warns that comprehensive feedback may harm; another finds unfocused feedback effective, with gains that grow over time. Learners prefer comprehensive feedback [S] — [research synthesis](https://jle.hse.ru/article/view/16516)
- Students reject much automated feedback, and their texts change little [S] — [Edinburgh thesis](https://era.ed.ac.uk/bitstreams/d68c2baa-49c6-482a-bf56-12f767f8c570/download)

**Lint feedback for models**
- ByteDance's lint fixer: a base 32B model fixed 53.8% of findings and made needless changes in 10% of cases; after training with a penalty for redundant patches, 84.7% and 1.7%. DeepSeek-R1 fixed 73.2% with 12.2% needless changes. Each patch is linted again before a person sees it [R][auto] — [BitsAI-Fix, Table I](https://arxiv.org/abs/2508.03487)
- vale-ai-tells writes each message for agents as label, matched text and one action (delete, rewrite, replace, simpler word). No measurement of the effect [R] — [vale-ai-tells](https://github.com/tbhb/vale-ai-tells)

### Inferences
- Message form that the evidence supports: the quoted span, what the reader loses, the change to make (delete, name the actor, give the number, join the sentences), and the near relatives that do not count as a fix. Example: `"not a cache but a log": say what it is. "a log, not a cache" and "a log rather than a cache" count as the same pattern.`
- A rule whose message cannot name a change is not a lint rule. By this test the document score is a report and not a finding to fix.
- Set the bar per rule: at least nine of ten hits on real documents should be ones the author would change. Rules below it go to a report or off. Measure on the project's own documents, since "wrong checks on by default" is the first complaint.
- For people: show the few strongest findings on changed text and group the rest by rule. For models: give all findings of one paragraph at once with the rule that untouched sentences stay as they are.
- Tolerance per page has no source. A rough ceiling from the editing data: professionals changed about 7.5 spans per paragraph of raw AI text, so many findings on such text can be right. The limit is the share of useless ones, not the count.

### Gaps
- No study found of alert fatigue with prose linters, among technical writers or agents.
- The 10% and 15–20% limits come from code and were read second-hand.

## 6. How do combined scores compare with single rules for triage?

### Takeaway
A document score is far better at deciding whether to look; local rules are the only part that says what to change. The two measure different things: a detector's score says nothing about quality among texts of the same origin, and word features alone did not predict the label "slop".

### Cited Findings
- Pangram agreed with quality judgements in 65.0% of pairs, more than any untrained LLM, but only because it separates human from AI text. On pairs of the same origin it was near chance [R] — [AI-Slop to AI-Polish](https://arxiv.org/abs/2504.07532)
- Predicting the human label "slop": word features AUROC 0.50 ± 0.06, syntax features 0.68 ± 0.09, all features 0.57 ± 0.06 (news and answers together, LDA model; small sample, wide intervals). What went with the label differs by genre: facts and structure for answers, style and usefulness for news [R] — [Measuring AI "slop" in text, Figures 3 and 4](https://arxiv.org/abs/2509.19163)
- Three style features carry about a quarter (25.4%) of the detector's effect on expert preference; clichés alone 16.4% [R] — [Readers prefer, Figure 4](https://arxiv.org/abs/2510.13939)
- The local score at its default limit of 40 reports 0.085% of 81,369 human texts, 0.5% of human repository documents and 92% of repository documents credited to Claude; at 65, 0.009%, 0% and 87% [local] — [strict_limit.md](../Prose%20tells%20of%20recent%20Opus%20models/strict_limit.md), [rules.md](../../docs/rules.md)
- The density rules of `std/prose` together flag 1–5% of pre-2022 human documents, and "a single rule seldom flags" AI text that was told to sound human [local] — [rules.md](../../docs/rules.md)
- The score holds without form: 88% of Claude documents and 0.4% of human ones on 250 words of plain sentences [local] — [strict_limit.md](../Prose%20tells%20of%20recent%20Opus%20models/strict_limit.md)
- Clustered tells over single ones is also the design of `plainly`: low weights per tell, findings by density per paragraph [R] — [plainly](https://github.com/Mapika/plainly)

### Inferences
- Computed from the local rates for repository documents at limit 40 (92% caught, 0.5% false): if 5% of the documents are AI-written, 91% of the reported ones are; if half are, over 99%. For long pull requests (97% and 1.7%) the first figure is 75%, and at limit 65 (85% and 0.1%) it is 98%.
- Proposed split of work:
  1. The score decides how strictly to read. Below the limit, only rules with near-zero false alarms report. Above it, the density rules and the judge questions run too, with lower thresholds.
  2. Local rules say what to change, counted by family.
  3. The gate for a revision is: no family count up, no new finding, facts and numbers unchanged, not longer, and a blind comparison of old and new. The score is logged and does not decide.
- The score must not suppress quality rules on human text. Bad human prose scores low, and the slop study shows that the word signal does not track quality.
- Success of the combined tool should be measured as the share of revisions that a blind reader prefers, next to the change in score. If the score falls and preference does not rise, the rules are being gamed.

### Gaps
- No published comparison found of score-then-rules against rules alone for prose, by human preference or time spent.
- Whether running density rules at lower thresholds above the limit raises precision is untested. It can be tested on the sealed files that already exist.

### Failure modes with numbers (all sections)

| Failure | Number | Source |
|---|---|---|
| Ban on tells lowers task quality, detector score unchanged | 0.871 → 0.820 quality, 0.774 → 0.820 score (Opus 5) | [HALO](https://arxiv.org/abs/2609.31876) |
| Avoidance brief moves the tells from format to wording | −3.44 format, +1.67 wording | [Russian study](https://arxiv.org/abs/2611.05385) |
| Banned word appears anyway | 5% to 44% by how natural the word is (7B model) | [Semantic gravity wells](https://arxiv.org/abs/2601.08070) |
| Training against a detector | quality 3.78 → 2.51 of 5 | [StealthRL](https://arxiv.org/abs/2602.08934) |
| Paraphrase to evade, on factual answers | 0.823 → 0.005–0.025 | [HALO](https://arxiv.org/abs/2609.31876) |
| More "human", worse text | humanness +0.42, overall −0.17, content −0.40 | [DIAL](https://arxiv.org/abs/2605.00924) |
| Coarse training on banned patterns | −5 to −13 quality points, diversity down to 74% | [Antislop](https://arxiv.org/abs/2510.15061) |
| LLM polishing makes human text score as more AI-like | 94–95% of "clearer" and "shorter" edits | [local](../Prose%20tells%20of%20recent%20Opus%20models/doc_pairs.md) |
| Voice lost despite the request to keep it | effect −32% only, direction kept for 85% of markers | [Voice study](https://arxiv.org/abs/2604.22142) |
| Fix creates new findings | 245 naming, 217 whitespace, 149 line-length violations | [Static analysis loop](https://arxiv.org/abs/2508.14419) |
| Judge rewards slop | model beats expert in 63.5–84.6% of pairs, 100% with generated rubrics | [RL-XAR](https://arxiv.org/abs/2610.38882) |
| Judge misses slop | 3–8% flagged, humans 34% | [Slop in text](https://arxiv.org/abs/2509.19163) |
| Metric improves, comprehension does not | about 6 grade levels lower, no practical gain | [Duffy & Kabance](https://apps.dtic.mil/sti/pdfs/ADA114935.pdf) [S] |
| Useless rules sink a tool | 54% useful, 66% after 17 rules were removed | [AutoCommenter](https://arxiv.org/abs/2405.13565) |
