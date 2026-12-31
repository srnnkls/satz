# Which revision hints lead to better text

Reading depth: no mark = read in the full text (the parts that bear on the claim). [A] = abstract and at most a few passages. [S] = search snippet only; the host was blocked. "Own check" = computed for these notes from the public SlopBench reader data; not published and not reviewed.

## SlopBench: what do rewrites change, and what do readers reject?

### Takeaway
Readers reject whole-document rewrites from the first round, not only after sixteen. Bounded local edits are the only revision they did not reject. The paper varies the scope of the edit, not the type of feedback, so scope is the variable it supports.

### Cited Findings
**Design**
- 50 open-ended essay questions, drafts by Opus 4.8, 1,000 blinded readings by 273 paid readers. A0 = draft, A1 and A16 = after 1 and 16 whole-essay rewrites, I16 = after 16 chances to make one local edit — [SlopBench](https://arxiv.org/abs/2612.40127)
- Rewrite arm: a fresh critic lists the 3–5 most important weaknesses, a fresh writer returns a complete new essay, with no option to leave it alone. Local arm: a fresh editor reads parts through tools, then makes one edit of at most three adjacent paragraphs or records `no_edit` — [SlopBench, app. B.1, C](https://arxiv.org/pdf/2612.40127)

**Overall preference, share choosing the later version** — [SlopBench, table 1](https://arxiv.org/pdf/2612.40127)

| Comparison | Readers | 8 model judges |
|---|---|---|
| A1 over A0 (one rewrite) | 27% | 94–100% |
| A16 over A0 | 8% | 69–100% |
| A16 over A1 | 22% | 58–98% |
| I16 over A0 (local edits) | 46%, with 16% for A0 and 38% ties | 84–100% |
| A1 over I16 | 22% | 92–100% |
| A16 over I16 | 8% | 65–100% |

- The gain from local edits is small. 70% of readers call I16 and A0 equally useful. The comparison has 50 readings on 10 tasks — [SlopBench, app. F.2.2](https://arxiv.org/pdf/2612.40127)

**Which properties get worse** (share of readers assigning the property to the draft / to the rewrite; own tabulation of the [dataset](https://huggingface.co/datasets/sulee1/SlopBench), agrees with the figures the paper prints)

| Property | A0 / A1 | A0 / A16 | A0 / I16 |
|---|---|---|---|
| unpleasant to read | 6 / 60 | 4 / 88 | 10 / 12 |
| sophisticated but empty | 6 / 50 | 2 / 86 | 18 / 8 |
| holds attention | 62 / 18 | 90 / 5 | 8 / 8 |
| natural voice | 56 / 11 | 86 / 4 | 12 / 22 |
| needs more revision | 15 / 53 | 5 / 85 | 10 / 4 |
| stronger reasoning | 42 / 24 | 75 / 14 | 0 / 30 |
| responds to the question | 38 / 23 | 76 / 10 | 8 / 12 |

- Readers' most frequent words for A16: confusing, convoluted, verbose, complicated. Claude judges' word: rigorous (55%). Readers say the added material stops them from recovering the argument — [SlopBench, 4.2 and F.6.2](https://arxiv.org/pdf/2612.40127)
- Length: median 1,236 words in A0, 2,086 in A16, ratio 1.68. Readers call A16 too long in 93% of readings. Adjusting for length leaves most of the effect: −1.54 becomes −1.37 on a scale from −2 to 2. Few pairs have similar length, so this is an extrapolation — [SlopBench, app. G.4](https://arxiv.org/pdf/2612.40127)
- What rewrites add, from a 14-item rubric: objections to oneself that are then repaired, displays of candour, splitting a claim into two readings, one "load-bearing" hinge, verdicts turned into decision procedures, comments on the argument's own structure, technical register, stock sentences. The score goes from 0.157 (A0) to 0.494 (A16) and stays at 0.149 under local editing — [SlopBench, app. J](https://arxiv.org/pdf/2612.40127)
- On a separate set of philosophy essays, the first rewrite accounts for 65.8% of the rubric's rise through round 8. Rewriting also makes essays on different questions more alike; local editing does not — [SlopBench, app. I, J.2](https://arxiv.org/pdf/2612.40127)

**Does the instruction matter?**
- The critic was told not to recommend length for its own sake. The writer was told to add no material merely to fill the limit and to invent no evidence. Essays still grew by 68%, and GPT judges who preferred the draft cited invented details and overstated claims in A16 — [SlopBench, app. C, F.6.2](https://arxiv.org/pdf/2612.40127)
- Showing Claude judges the rubric changed their labels (Fable 5: "more AI-generated" 4.7% → 96.8%) and hardly their choice (99.2% → 90.9% for the deeper rewrite) — [SlopBench, table 23](https://arxiv.org/pdf/2612.40127)
- Asking models to predict a human reader does not recover the readers' choice — [SlopBench, app. H](https://arxiv.org/pdf/2612.40127)

**What the authors recommend**
- Do not abandon revision; calibrate whoever decides that a revision is worth it. As future work they name stopping rules that keep an earlier version, and a comparison of whole rewrites with bounded edits — [SlopBench, sec. 7](https://arxiv.org/pdf/2612.40127)

**Own check: how much text changed** ([dataset](https://huggingface.co/datasets/sulee1/SlopBench), median share of the draft's words kept in runs of three or more)
- I16 keeps 96% (10 pairs, lowest 93%). A1 keeps 28% (25 pairs). A16 keeps 3% (25 pairs).

**Own check: does satz agree with the readers?** (local release build of satz, `std/clarity` and `std/ai-text` at default limits, same dataset)

| Per file, 25 tasks, A0 vs A16 | A0 | A16 | Readers prefer the lower value |
|---|---|---|---|
| words | 1,302 | 2,078 | 25 of 25 pairs |
| `long-paragraph` findings | 3.0 | 6.8 | 22 of 24 |
| `long-sentence` findings | 1.2 | 3.8 | 19 of 22 |
| `ai-wording` score | 235 | 365 | 24 of 25 |
| marks per 1,000 words, as `slop` counts them | 1.48 | 1.17 | 10 of 24 |
| files that `slop` reports | 7 of 25 | 2 of 25 | 1 of 7 |

- **`slop` points the wrong way here.** It reports the draft readers liked more often than the rewrite they rejected. Marks are a density, so padding dilutes them, and the marks leave out `long-paragraph` and `long-sentence`, the two that rose.
- One rewrite against independent drafts (80 pairs, but only 5 different rewrites): readers prefer fewer `long-sentence` findings in 56 of 65 pairs, fewer words in 56 of 70, fewer marks per 1,000 words in 44 of 70.
- All counts rise with length, and pairs share texts. This shows direction, not a calibrated effect.

### Inferences
- `docs/rules.md` says to revise the whole document first and lint afterwards, on a test read by language models. That test has the bias SlopBench measures. Until people have read the same ten documents, the advice has no support, and the best evidence points the other way.
- "Do not add length" as an instruction fails; a word count checked after the edit does not depend on the model's compliance.
- A model must not decide whether to run another round or which version wins.

### Gaps
- Readers judged only rounds 1 and 16, so the turning point in between is unknown. It lies at or before round 1 on average.
- No arm used lint findings, human feedback or a reader's question as input. The local arm's feedback was the editor's own reading.
- Essays by a strong model for a general audience. Whether a repository document with real faults (wrong order, missing step) gains from a full rewrite is untested.

## Iterative refinement by models: when does specific, local feedback help, and how many rounds?

### Takeaway
Specific feedback beats generic feedback, but only if place and proposed fix are right: wrong feedback, not poor execution, explains nearly all failures. One or two rounds take most of the gain. Long insertions lose readers; deletions win them.

### Cited Findings
**Specific against generic**
- Self-Refine, specific / generic / no feedback: sentiment reversal 43.2 / 31.2 / 0, acronyms 56.4 / 54.0 / 48.0, code 27.5 / 26.0 / 24.8 — [Self-Refine](https://arxiv.org/pdf/2303.17651)
- Where Self-Refine failed, 33% of cases had feedback at the wrong place, 61% had an unsuitable fix, and 6% had good feedback carried out badly — [Self-Refine](https://arxiv.org/pdf/2303.17651)
- LLMRefine: feedback that gives an error's place, type and severity corrects more errors than "improve", a score, or "contains errors" (+17% Zh-En, +13% En-De, by the authors' own error model). On sentences without a detected error there is little to gain: 2.7 points on flagged sentences against 0.6 on all — [LLMRefine](https://arxiv.org/pdf/2311.09336)
- Without a check that rejects bad results, quality peaks after 1–2 rounds and then fluctuates. Accepting a change only if it helps gives further gains — [LLMRefine](https://arxiv.org/pdf/2311.09336)
- An edit model without feedback did no better than the unedited answers on hard prompts (84.5 against 85.0), with feedback 86.4 to 87.0; the intervals are about ±1.5, so the differences are weak. Trained 8B feedback and edit models mostly made answers worse. All judged by models — [HelpSteer3](https://arxiv.org/pdf/2503.04378)

**Quality drops**
- Essay editing with GPT-3.5 as author and judge: the judge's scores rise, human scores fall in the last of five rounds. The gap is largest when author and judge see the same history — [Pan et al.](https://arxiv.org/pdf/2407.04549)
- Ten batches of five edits, rated by people: larger insertions go with lower ratings and larger deletions with higher ratings (both p < 0.001), even when each edit was carried out correctly. The model with the lightest edits improved most steadily — [Writing as a testbed](https://arxiv.org/pdf/2503.19711)
- Models are poor at telling which of their proposed edits people find useful. Few-shot examples helped two of three models — [Writing as a testbed](https://arxiv.org/pdf/2503.19711)
- Survey: no solid case of self-correction from a prompted model's own feedback outside tasks that suit it; it works with reliable outside feedback — [Kamoi et al.](https://arxiv.org/abs/2406.01297) [A]
- Revision without new information adds nothing on objective tasks and moves answers away from the target on subjective ones; human revision helps on both — [Reflection or Re-Generation](https://arxiv.org/abs/2607.28908) [A]
- Contrary result: ten rounds on conference abstracts converge after a few rounds and read clearer. Judged by a model, without expert readers — [Recursive self-refinement](https://arxiv.org/abs/2607.22653) [A]

**Local edits to model text that people preferred**
- LAMP: detect a problem span, rewrite only that span, replace it. Twelve professional writers ranked three versions (600 judgments, 1 = best): writer's edit 1.47–1.53, model's local edit 1.99, unedited 2.47–2.55. The gain over unedited text is significant — [LAMP](https://arxiv.org/pdf/2409.14509)
- Spans found by a model did as well as spans marked by a writer (1.99 both) — [LAMP](https://arxiv.org/pdf/2409.14509)
- What the writers changed: awkward wording 28%, sentence structure 20%, redundant exposition 18%, cliché 17%. 74% of edits replace, 18% delete, 8% insert. Text is literary fiction and essays — [LAMP](https://arxiv.org/pdf/2409.14509)

**Linter loops on code, the nearest parallel**
- Pylint and Bandit findings fed back to GPT-4o: readability violations fell from over 80% to 11% in ten rounds. Many snippets stopped improving by round 3–4, new readability issues appeared often, and 5% of rounds added a security issue. A round is kept only if it improves — [Static analysis as a feedback loop](https://arxiv.org/pdf/2508.14419) [A]
- Models over-comply. When an alert contradicted the task, they removed something the specification required in 79 of 83 cases, although told to put the task first. The authors advise guidance only for rules with a local fix, after filtering alerts that conflict with the task — [Static analysis guidance](https://arxiv.org/pdf/2611.26312) [A]

### Inferences
- A lint finding is outside feedback, which is the kind that works. Its value stands or falls with precision: wrong place and wrong fix cause 94% of failures in Self-Refine, and a model will carry out a wrong hint.
- Counting findings only shows that the tool is satisfied. In the Pylint study the count fell while other issues appeared.
- Working limit: one pass, then one check pass. A third pass needs a person's request.

### Gaps
- No study found that gives prose-lint findings to a model and has people judge the result. Our ten-document test should be repeated with human readers.

## Feedback to human writers and automated writing evaluation

### Takeaway
Research supports naming the place, the problem and a solution, and supports giving a reason. It does not settle directive against reader-response comments. Most of this section rests on snippets.

### Cited Findings
- Automated feedback has a medium average effect on writing (20 studies, N = 2,828), with so much variation between tools that they cannot be treated as one thing — [Fleckenstein et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10351274/) [S]
- Peer feedback coded for summary, problem, solution, localization, explanation, praise and hedging (1,073 segments): features act through whether the writer understands the problem — [Nelson & Schunn 2009](https://link.springer.com/article/10.1007/s11251-008-9053-x) [S]
- 185 high-school students: explanations and hedges in a comment predicted whether it was acted on; naming problems and offering solutions go with better revision — [Wu & Schunn](https://www.lrdc.pitt.edu/Schunn/papers/Wu-Schunn-FeedbackFeaturesToRevisionsCEP.pdf) [S]
- False alarms in AI feedback on science essays: students acted on less than a quarter of the false-positive feedback and on nearly all of the false-negative feedback (the snippet does not define the two). The authors tie wrong feedback to distrust and less later use — [Dey et al.](https://par.nsf.gov/servlets/purl/10515210) [S]
- AI feedback is taken up for surface issues (86%) far more than for meaning (32%) — [Yu & Xie as cited in Frontiers in Education 2026](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1737037/full) [S]
- Clarifying against directive teacher comments: no consistent advantage in an experiment with 28 students — [Nebraska thesis](https://d.lib.msu.edu/etd/18469/FULL_TEXT/view) [S]
- More comments can lead to less productive revision; this is teaching advice, not an experiment — [University of Minnesota WAC](https://wac.umn.edu/tww-program/teaching-writing-blog/foiling-feedback-fatigue-efficient-effective-approaches) [S]

### Inferences
- People ignore false alarms and lose trust; models obey them and damage the text. Precision matters for both, for opposite reasons.
- Surface hints get done and meaning hints do not. A report that mixes both buries the ones that matter, so order by importance to the reader and cap the number shown per file.

### Gaps
- No dose-response figure for the number of comments. Any cap is a judgment.
- Full texts of the feedback studies were blocked, so effect sizes for localization and solutions are missing here.

## Linter and compiler messages: problem, reason, fix, example

### Takeaway
A fix that can be applied is worth most; where none exists, the reason carries the message. Direct evidence for before/after examples is thin.

### Cited Findings
- 68 professional developers: without a fix in either message, they prefer the one with a proper argument (claim plus grounds); they accept a weaker argument if it gives a resolution — [Barik et al. 2018](https://www.microsoft.com/en-us/research/publication/how-should-compilers-explain-problems-to-developers/) [S]
- Becker et al.'s survey lists guidelines with the kind of evidence behind each: give context, use a positive tone, show examples, show solutions or hints. Much of it rests on experience rather than experiment — [summary of Becker et al. 2019](https://neverworkintheory.org/2021/09/02/compiler-error-messages-considered-unhelpful.html) [S]
- Length, jargon, sentence structure and vocabulary of a message affect how readable programmers find it (three experiments) — [Denny et al. 2021, via search summary](https://par.nsf.gov//servlets/purl/10446714) [S]
- Results on enhanced messages conflict: no effect in 2014, positive effects with about 200 students in 2016 — [same search summary](https://researchrepository.ucd.ie/rest/bitstreams/22170/retrieve) [S]
- Google counts a finding as an effective false positive if the developer takes no positive action, correct or not. Checks shown in review must be understandable, actionable, easy to fix and below about 10% effective false positives — [Sadowski et al. 2018](https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/pdf), [notes](https://alastairreid.github.io/RelatedWork/papers/sadowski:cacm:2018) [S]
- rustc's rules: plain, short, matter of fact; the smallest span that shows the issue; one message per problem; details behind `--explain`; suggestions are not questions ("did you mean") — [rustc dev guide](https://github.com/rust-lang/rustc-dev-guide/blob/main/src/diagnostics.md)
- rustc labels each suggestion by how safe it is to apply: `MachineApplicable`, `HasPlaceholders` (needs content the tool does not have), `MaybeIncorrect` — [rustc dev guide](https://github.com/rust-lang/rustc-dev-guide/blob/main/src/diagnostics.md)

### Inferences
- Copy rustc's labels. `wordy-phrase` is mechanical. `packed-sentence` and `long-paragraph` need judgment. `bare-comparison`, `unnamed-source` and `praise-word` have a placeholder only a person can fill.
- Put a before/after example in the rule's explanation, not in the message. A model may copy an example's wording, which would create a new tell (assumption, untested).

### Gaps
- No controlled test found of a before/after example against a plain instruction for prose, for people or models.

## Does naming a surface pattern lead to swaps?

### Takeaway
Probably, and the parts of the mechanism are documented, but nobody has measured synonym swaps after a lint finding. Name the reader's problem and the operation, not the forbidden word.

### Cited Findings
- "Do not use word X" fails more often the likelier X is: from 5% to 44% of samples (one 7B model). In failures the instruction raised X's probability in 27% of cases, against 13% in successes. The authors suggest categories or a positive goal instead, untested — [Semantic Gravity Wells](https://arxiv.org/pdf/2601.08070) [A]
- An explicit ban on em dashes fails to remove them in some of twelve models — [The Last Fingerprint](https://arxiv.org/abs/2603.27006) [A]
- A model got a guidebook of known tells and wrote articles meant to avoid them. The majority of five experienced readers still sorted all 60 articles correctly. They name AI vocabulary first, then formulaic sentences and structure — [Russell et al.](https://arxiv.org/pdf/2501.15654) [A]
- The same authors tried revising one element per call, ending with a replacement of typical AI words. They dropped it because the many calls added more signs of AI; this is the first author's observation, not a measurement — [Russell et al., app. B.2](https://arxiv.org/pdf/2501.15654)
- 81 people edited model drafts towards their own style. The result stayed closer to model text than to their own writing, and they often did not notice — [Post-editing for personal style](https://arxiv.org/abs/2604.24444) [A]
- Labels do not change judgment: told which patterns mark over-revision, model judges used the labels and kept their preference, sometimes recasting the pattern as a virtue — [SlopBench, app. J.3](https://arxiv.org/pdf/2612.40127)

### Inferences
- `ai-wording` prints a list of words, which reads as an order to replace them. Print the score as information, without the words or with "do not swap these words".
- Good wording names what the reader cannot do, then an operation on structure or content: split, cut, move, state. "Cut" cannot be answered with a synonym.
- `slop` should point to the passages and never to the score.

### Gaps
- Untested on current models: hint with the matched word against hint without it, counting new findings and reader preference. Cheap to run on our ten documents.

## Which hints fail because the writer lacks the facts?

### Takeaway
Every hint that asks for a figure, source or example invites invention from a model. Such hints need a way out that adds nothing: cut the claim or leave the finding open.

### Cited Findings
- Banning invented evidence in the prompt did not prevent it across sixteen rounds, by the account of GPT judges who read the results — [SlopBench, app. C, F.6.2](https://arxiv.org/pdf/2612.40127)
- "Lack of specificity" is one of seven faults professional writers fix, and those edits usually lengthen the text with details the writer supplies — [LAMP](https://arxiv.org/pdf/2409.14509)
- 25 readers preferred corrections of news summaries that stay close to the source (0.68) to freer rewrites (0.54), 10 examples — [Correcting hallucinations in news summaries](https://arxiv.org/pdf/2506.19607)

### Inferences
Rules at risk and proposed messages (current text from `std/clarity`; proposals are ours and untested):

| Rule | Now | Proposed |
|---|---|---|
| `bare-comparison` | give the measurement, or say what changed | the reader cannot tell how much; give the figure if the source has it, otherwise cut the adverb |
| `unnamed-source` | name the source, or make the claim yourself | the reader cannot check this; link the source if you have it, otherwise cut the claim |
| `praise-word` | "robust" praises; say what the thing does | "robust" tells the reader nothing to check; cut it, or name the behaviour this document already describes |
| `comma-tail` | cut it, or state the fact behind it | the ending comments on the sentence; cut it |
| `packed-sentence` | make it several sentences or a list | the reader has to hold several points at once; split it at the marks and add nothing |
| `long-paragraph` | give each point its own | N words in one block; break it where the point changes and cut what repeats |
| `ai-wording` | reads like AI text: feels, forty, … | wording typical of AI text, for information; do not swap words to lower the score |

**Template:** what the reader cannot do; one operation; the way out if a fact is missing. One line, no question, no list of banned words.

**Workflow that the evidence supports**
1. Keep the original. Every later version is compared with it, not with the previous round.
2. A person or the task names what the document lacks: order, missing step, undefined term. This is outside information, which a rewrite by the model alone does not have.
3. Fix those points, then edit only the reported passages. Leave everything else word for word. Leaving a finding open is a valid result.
4. Check mechanically: every figure, name, link and condition of the original is still there; no new ones; word count not above the original unless step 2 asked for content; no rule reports more than before.
5. Undo any edit that fails step 4. Run satz once more, then stop.
6. A person decides between versions. Model preference does not count as evidence.

### Gaps
- No study measured how often models invent facts when a hint asks for one. Count it in our own test: new figures and names after each hint, with and without the way out.
