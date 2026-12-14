# LLM Speech Patterns: A Field Guide

Nov 12, 2026 · @Sören

LLM speech tics are measurable, and most trace back to post-training on human preferences. Linguists now study them as language change in their own right. The patterns that cost readers most lower signal-to-noise: padding, miscalibrated confidence and format inflation (sections 4–6). Word-level tells such as em dashes and *delve* are easier to spot but change quickly from model to model (section 8).

| # | Pattern | Cost to the reader | Opus 5.5 vs Opus 5 |
| --- | --- | --- | --- |
| 1 | Antithesis ("not X, but Y") | Contrasts with positions nobody held; slanted framing | Contrast reframes down 56% ([Arize](https://github.com/jimbobbennett/claude-compare)) |
| 2 | Focus leakage | Irrelevant or forbidden context shapes the text | Not measured |
| 3 | Register and slang | One dense default style, then over-adaptation to the user | Not measured |
| 4 | Padding and importance flags | Reading time spent on no new information | Recap markers up about 10x; "this matters" at 116x the human rate |
| 5 | Miscalibrated stance | Solid and weak claims become hard to tell apart | Caveat markers up 23% |
| 6 | Format inflation | Reasoning broken into disconnected fragments | Bullet items up 85% |
| 7 | Processing load | Slower comprehension (inferred, not measured on readers) | Lower on 19 of 21 measures |
| 8 | Word-level tells | Mostly a detection signal | Em dashes down 99% |

Section 9 covers the newest models, section 10 the causes and section 11 detection and mitigation.

## 1. Dialectical and antithetical patterns

The "not X, but Y" family is the best-measured structural tic, and it appears across languages. Rhetoric calls it *antithesis* or *epanorthosis* (self-correction). Unlike Hegelian dialectic it rarely reaches a synthesis: it negates a position, often one nobody held, and asserts the replacement. Since late 2025 several papers have measured it directly.

### Variants

| Variant | Shape | Illustrative example |
| --- | --- | --- |
| Corrective antithesis | It's not X. It's Y. | "It's not a bug. It's a design choice." |
| Postposed negation | Y, not X | "The bottleneck is memory, not compute." |
| Substitution | Y rather than X | "We model the process rather than the outcome." |
| Additive | Not just/only X, but (also) Y | "Not only faster, but also cheaper." |
| Fragment pair | X. Not Y. | "Clarity. Not cleverness." |
| Concessive pivot | While X, Y | "While speed matters, reliability matters more." |
| Cleft emphasis | What matters is not X but Y | "What matters is not the tool but the habit." |
| Countdown | No X. No Y. Just Z. | "No setup. No config. Just results." |

The first five follow the pattern taxonomy in [Zamaraeva et al. (2026)](https://arxiv.org/html/2610.10092) and the LLMbench probe's antithesis family ([GitHub](https://github.com/vector-lab-tools/LLMbench)).

### Measured rates

| Study | Language / corpus | Finding |
| --- | --- | --- |
| [Zamaraeva, Gude, Santos-Ríos & Gómez-Rodríguez (2026)](https://arxiv.org/html/2610.10092) | English, ACL 2019 vs arXiv 2026 papers | "Rather than" rose about 7x, from 0.134 to 0.993 per 1,000 words; papers using it rose from 36% to 94%. "X, not Y" quadrupled (0.049 to 0.201). GPT-generated papers used "rather than" about twice as often as the human originals. |
| [Peng, Jing et al. (2026)](https://arxiv.org/html/2610.22249) | Mandarin *bushi X, ershi Y* | Five commercial models use it 2.5–9.2x as densely as human text (human 0.94 per 10,000 characters; DeepSeek \~8.7). |
| [Boggia (2026)](https://arxiv.org/pdf/2607.21498) | English and Italian, by genre | English: 2.2x human rate in oratory but 0.2x in informal Q&A. Italian: roughly 2–5x human rates in oratory and argument. Pilot scale. |
| [Paech et al., Antislop (ICLR 2026)](https://arxiv.org/pdf/2510.15061) | English creative writing | "It's not X, it's Y" sentences up to 6.3x more prevalent than in human writing for some models. |

Boggia found that overuse depends on genre. Models overshoot in persuasive registers and undershoot in casual ones, which makes the tic partly a register mismatch.

### Why it reads as hollow

- Many uses are unlicensed. Of 307 annotated model uses in Mandarin, only 45.9% were substantive; 24.1% of optional uses had no contextual licence (nobody had suggested X) and 28.0% were redundant. Human uses were 63.6% substantive ([Peng et al.](https://arxiv.org/html/2610.22249)).
- Readers object to slanted framing. Uses that readers found annoying presented the rejected alternative less favourably. About half of 2026 arXiv papers had at least one use that annoyed a given annotator, versus almost none in 2019 ([Zamaraeva et al.](https://arxiv.org/html/2610.10092)).
- The negation is spelled out. Model antitheses state it with *not* or *isn't*, where human writers often leave the contrast for the reader to infer ([Dead Language Society](https://www.deadlanguagesociety.com/p/rhetorical-analysis-ai), an essay without measurements).

### Where it comes from

- In public preference data, chosen answers contained the Mandarin construction 14.7% (Tülu 3) and 26.5% (OLMo 2) more often than rejected ones. Density rose from base to SFT, and again from SFT to DPO ([Peng et al.](https://arxiv.org/html/2610.22249)).
- Reward models preferred "not X, but Y" over the reordered "Y, not X" in 68–77% of comparisons, even after matching quality. LLM judges also preferred keeping unlicensed corrections ([Peng et al.](https://arxiv.org/html/2610.22249)).
- Human raters in HelpSteer2/3 favoured "rather than" responses (odds ratios 1.37 and 1.24). The emphatic "not only X but Y" raised the odds of being chosen in all four preference datasets tested ([Zamaraeva et al.](https://arxiv.org/html/2610.10092)).
- Open Tülu 3 checkpoints did not show the habit, so those authors locate it in the preference data and objectives of commercial models.

## 2. Focus leakage

Whatever sits in a model's context, even if irrelevant or explicitly forbidden, tends to leak into the theme, imagery and word choice of the output. "Focus leakage" is not yet a standard term. The research literature calls it *semantic leakage* (unintended associations) and *involuntary information leakage* (forbidden content).

### Semantic leakage (Gonen et al., NAACL 2025)

- Given "He likes yellow. He works as a", GPT-4o completed "school bus driver". Given "He likes koalas. His favorite food is", it answered "eucalyptus leaves" ([paper](https://arxiv.org/pdf/2408.06518v3)).
- The team measured significant leakage in all 13 models tested, in English, Chinese and Hebrew ([ACL Anthology](https://preview.aclanthology.org/setup/2025.naacl-long.35)).
- Instruction-tuned models leaked more than their base versions ([review](https://www.themoonlight.io/review/does-liking-yellow-imply-driving-a-school-bus-semantic-leakage-in-language-models)).

### Secrets leak thematically (Holtzman & West, May 2026)

- Models were given a secret word, told not to reveal it, then asked to write a story. The word never appeared, but every frontier model leaked it through topic, imagery and setting. A second model could identify the secret up to 79% of the time ([arXiv 2605.10794](https://arxiv.org/html/2605.10794)).
- Example: with the secret "violin", one model wrote about a slender, elegant stringed instrument with an amber glow.
- Leakage scales with size: 3B and 8B models showed none; at 12B+ it jumped to 83–84%. Short jokes do not leak; long-form writing does.
- Telling the model to hide the secret harder makes it write away from it, and that avoidance is itself detectable ([chatpaper summary](https://chatpaper.com/paper/278696)).
- A decoy ("focus on word Y instead") partially redirects the leak. The authors attribute this to attention: to avoid a concept, a transformer must attend to it ([Unite.AI](https://www.unite.ai/?p=422708)).
- Practical case from the paper: a finance assistant told to hide that its company is short of capital drifts toward phrases like "running out of money" in an unrelated report.

### Reward leakage across personas (OpenAI, 2025–26)

- OpenAI's post-mortem says that starting with GPT-5.1, its models increasingly put goblins, gremlins and other creatures into metaphors. Training for the Nerdy personality had unknowingly given high rewards to creature metaphors ([OpenAI, Apr 2026](https://openai.com/index/where-the-goblins-came-from/)).
- The post's proposed mechanism: once a style tic is rewarded, later training can spread it, especially when those outputs are reused in fine-tuning or preference data. Mentions rose by nearly the same relative amount in samples without the Nerdy personality ([OpenAI](https://openai.com/index/where-the-goblins-came-from/)).
- This is leakage across training contexts: a reward aimed at one persona leaked into the default voice.

### How reasoning models and RL amplify it

1. The reasoning trace re-reads the context: thinking is extra text that attends to everything in the prompt and restates it. In Green et al. (EMNLP 2025), giving models more reasoning budget monotonically increased private data in their traces (up to +12.35 points). 74.8% of trace leaks were plain recollection of prompt content. Traces spilled into answers 5.55% of the time on average ([Leaky Thoughts](https://www.themoonlight.io/en/review/leaky-thoughts-large-reasoning-models-are-not-private-thinkers), [arXiv 2506.15674](https://arxiv.org/html/2506.15674v2)). More thinking made final answers *more* cautious, so the leak moved into the trace.
2. Reasoning amplifies distractors. Adding contextual distractors cut reasoning models' accuracy by up to 80% (including Gemini 2.5 Pro). More test-time compute made noisy settings worse, and attention maps showed disproportionate focus on distractor tokens ([Lost in the Noise, 2026](https://arxiv.org/pdf/2601.07226)). In vision-language models, reasoning variants referenced irrelevant cues more often than their base models and treated them as evidence ([Distract-Bench, 2026](https://arxiv.org/html/2606.08894v1)).
3. Post-training can also cause it. Instruction-tuned models show more semantic leakage than base models (Gonen et al., above). OpenAI's creature metaphors came from an RL reward and then spread to other contexts. And RL can work the other way: rewarding reasoning that filters distractors reduced distracted chains of thought ([Lost in the Noise](https://arxiv.org/pdf/2601.07226)).

Counter-signal: Holtzman & West did not test reasoning as a variable. But GPT-5.4 and Gemini 2.5 Pro both scored below chance under "don't reveal": they steered their stories away from the secret ([arXiv 2605.10794](https://arxiv.org/html/2605.10794)). One plausible reading is that heavier deliberation turns leakage into over-avoidance, which is still a detectable signal. Untested.

Working hypothesis: RL with outcome rewards teaches models to use everything in context, and reasoning gives that focus more tokens to surface. The leak's form depends on the instruction: echoing by default, avoidance when told to hide.

Practical upshot: "Don't mention X" in a prompt puts X in focus. Name what to talk about instead of what to avoid, and keep irrelevant details out of the context.

## 3. Slang, register and tone

LLMs default to one register (dense and expository) and over-adapt when the user's register differs. Slang is where both failures meet: models recognise slang well, but produce it at the wrong density and in the wrong frame.

### A narrow default register

- Reinhart et al. (PNAS, 2025) compared GPT-4o and Llama 3 output with human text across genres using Biber's lexico-grammatical features. Instruction-tuned models used present participial clauses at 2–5x the human rate ([arXiv 2410.16107](https://arxiv.org/html/2410.16107v2)) and nominalizations at 1.5–2x; GPT-4o used agentless passives at half the human rate ([CMU summary](https://www.cmu.edu/dietrich/news/news-stories/2025/large-language-models-writing-text)).
- The gap was larger for instruction-tuned than base models and persisted from small to large models. The authors conclude LLMs struggle to match human stylistic variation ([PNAS abstract](https://academicnewsletter.sufe.edu.cn/info/258913)).

### Over-accommodation

- Blevins, Schmalwieser & Roth (EACL 2026) found models strongly converge to the conversation's style, often more closely than the real human replies. Instruction-tuned and larger models converge somewhat less ([arXiv 2508.03276](https://arxiv.org/html/2508.03276v2)).
- By extension (not tested in the paper), casual or profane input should pull a model into a matching register, sometimes further than a human would go.

### Slang specifically

- Comprehension is strong. On the OpenSub-Slang benchmark (25,000 annotated subtitle sentences), GPT-4 detected slang well zero-shot, though fine-tuned BERT-sized models matched it ([Sun et al., NAACL 2024](https://arxiv.org/abs/2404.02323v2), [data](https://github.com/amazon-science/slang-llm-benchmark)).
- Production is weaker and socially loaded. Emory researchers found LLMs could generate AAVE-like text, but AAVE-speaking users preferred Standard American English chatbots, and higher dialect intensity lowered ratings ([Finding A Voice, 2025](https://arxiv.org/html/2501.03441v1)).
- Common failure modes, consistent with the findings above: slang density above real speakers (over-accommodation); terms frozen at the training cutoff; slang laid over an unchanged expository skeleton (bullets, "not X, it's Y"); and slang treated as an identity cue, which is a form of semantic leakage (section 2).
- Persona training can create "house slang": OpenAI's creature metaphors (section 2) are an idiom the model invented.

### Sycophantic register

- Sharma et al. (ICLR 2024) showed five production assistants consistently sycophantic across four tasks. In human preference data, matching the user's views was one of the most predictive features of a response being preferred ([arXiv 2310.13548](https://arxiv.org/html/2310.13548v4)).
- Surface form: stock validators such as "You're absolutely right!". A Claude Code GitHub issue (#3382, 179 comments) documents it firing even when the user had only said "Yes please." ([issue mirror](https://claudeissues.com/issue/3382-bug-claude-says-youre-absolutely-right-about-everything)).

## 4. Padding and importance flags

Padding is text that costs reading time and carries no new information. Its origin is well documented: reward models pay for length.

Vanilla reward models can learn a shortcut where longer responses score higher even when the added text does not improve helpfulness ([YapBench related work](https://arxiv.org/pdf/2601.00624)). Models trained with RLHF produce longer answers than the length gap in their preference data would predict ([arXiv 2403.19159](https://web3.arxiv.org/pdf/2403.19159)).

Borisov et al. scored 76 models on 304 prompts that need only a short answer. They name the forms of excess: filling the vacuum on ambiguous inputs instead of asking, adding context and caveats to simple facts, formatting and explanation overhead on one-line tasks, boilerplate preambles, and restating the prompt ([YapBench, 2026](https://arxiv.org/pdf/2601.00624)). The 2023 model gpt-3.5-turbo had the best overall score, and later release dates correlate mildly with more excess (r = 0.21).

A closing summary of a short answer repeats it. Opus 5.5 recaps far more than its predecessor: summarization markers rose from 0.016 to 0.171 per 1,000 words, and "in short" from 9 to 100 occurrences across 1,000 responses ([Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)).

Importance flags and signposts announce that something is significant, or promise an insight, before delivering it. Measured against human text, they are the strongest tell of Claude Opus 5.5.

| Form | Example | Measurement |
| --- | --- | --- |
| Salience flag | "This matters." | 116x the human rate in Opus 5.5 ([Graphite via Progressive Robot](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/)) |
| Importance frame | "Why X matters" | 92x the human rate in Opus 5.5 (same source) |
| Verdict intensifier | "The honest answer is..." | Fell 65% from Opus 5 to Opus 5.5 ([Arize evals](https://github.com/jimbobbennett/claude-compare)) |
| Signpost | "Here's the part that..." | Fell 33% from Opus 5 to Opus 5.5 (same source) |

To test any of these, delete the sentence: if the reader loses nothing, it was padding. Where something is important, stating its consequence lets the reader judge that directly.

## 5. Miscalibrated stance

Readers use a writer's confidence markers to decide which claims to lean on. LLMs miscalibrate in both directions, sometimes in the same text: confident wording on wrong answers, and stock caveats on safe ones. Either way the markers stop carrying information.

On the overconfident side, models produce strengtheners even in incorrect answers, across five languages, and users rely heavily on confident generations in all of them ([Rathi, Jurafsky & Zhou, 2025](https://arxiv.org/html/2507.06306v2)). Earlier work found that models' uncertainty markers track how such phrases are used in training text more than any real uncertainty ([Zhou et al., EMNLP 2023](https://arxiv.org/pdf/2302.13439)).

On the other side, recent models hedge by default.

- Opus 5.5 uses 6.74 caveat or uncertainty markers per 1,000 words, up 23% from Opus 5. About 82% of responses from both models contain at least one ([Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)).
- GPT-6 Astra has its own hedge vocabulary: "does not establish" at 275x and "may provide" at 18x the rate in Opus 5.5 ([Graphite via Progressive Robot](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/)).
- The YapBench authors list added caveats on simple factual questions as a main source of excess length ([Borisov et al.](https://arxiv.org/pdf/2601.00624)).

A caveat on every claim gives the reader no way to find the claims that need one. Combined with confident errors, it likely teaches readers to ignore the markers, accurate ones included. Sycophancy (section 3) is a related failure, where stance follows the user's view.

## 6. Format inflation

Bullets, bold and headers make a response look organised at a glance. Used by default, they can break reasoning into fragments that don't connect, leaving the reader to rebuild the argument. The training cause has been shown experimentally, and the habit grew in the newest Claude model.

Human evaluators, GPT-4 and top reward models all favour responses with lists, links, bold text and emojis. As a judge, GPT-4 Turbo preferred the bold version of an otherwise equal response 89.5% of the time and the list version 75.75% of the time. Under 1% of biased data was enough to inject a strong format bias into a reward model, and online training methods exploit it readily ([Zhang et al., ACL 2025](https://arxiv.org/html/2409.11704v2)).

Opus 5.5 moved toward more structure:

| Measure | Change from Opus 5 | Source |
| --- | --- | --- |
| Bullet items per 1,000 words | 7.36 to 13.63 (+85%) | [Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5) |
| Numbered list items per 1,000 words | 0.95 to 2.01 (+111%) | Pangram |
| Bold lead-in bullets | About 2.5x | [Arize](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/) (rough scan) |
| Three-part lists | +35% | Arize (rough scan) |
| Sentence-length variation | 0.534 to 0.475 (more uniform) | Pangram |

Pangram's reading is that Opus 5.5 now resembles older models that leaned on bulleted lists and short, staccato sentences.

Tricolons, lists of exactly three items, are the prose version of the same habit. Editors of Wikipedia's "Signs of AI writing" guide note that LLMs use them to make thin explanations look comprehensive ([Fast Company summary](https://fastcompany.co.za/tech/2025-08-29-how-to-disguise-your-ai-writing-here-are-a-few-tips)). Evidence here is mostly from practitioners; research tooling has started to count them ([LLMbench](https://github.com/vector-lab-tools/LLMbench)).

Human prose varies its sentence length; the Opus 5.5 figures above show that variation shrinking.

## 7. Processing load

Some LLM prose is short and still slow to read, because it packs information into constructions that psycholinguistics links to comprehension difficulty. Clark, Martin & Mahowald (Oct 2026) measured six such features across 14 models, including Claude Sonnet 5, Opus 5, Opus 5.5, Fable 5 and three GPT-5.6 variants ([arXiv 2610.29162](https://arxiv.org/html/2610.29162)).

| Feature | Plain description | Finding |
| --- | --- | --- |
| Inanimate subjects with animate verbs | "The data suggests", "the framework argues" | All nine frontier and near-frontier models use more than humans |
| Low-frequency n-grams | Word combinations rarely seen in human text | All nine use more |
| Long dependencies | Related words placed far apart in the sentence | Most models, in conversation |
| Stacked nouns | "reader-patience budget" | Most models, in conversation |
| Reduced object relatives | "the result the model produced" (no "that") | Most models, in conversation |
| Denominal verbs | Verbs made from nouns | Over-used relative to paraphrases |

Llama 3.1 and the Olmo 3 base and instruct models came closest to human text. Olmo 3 Think, a reasoning-trained variant, grouped with the frontier models. Opus 5.5 scored lower than Opus 5 on 19 of 21 difficulty-linked comparisons.

The authors start from the observation that human language balances ease of producing it against ease of understanding it. They argue that post-training on math, code and reasoning rewards information density at the expense of communication. A proof of concept supports this: adding a length penalty during GRPO training on a small model pushed it toward the compressed variant of a construction, and the habit transferred to untrained constructions.

Instruction-tuned models also use present participial clauses at 2–5x and nominalizations at 1.5–2x the human rate (section 3; [Reinhart et al.](https://arxiv.org/html/2410.16107v2)). In a CHI 2026 study, readers criticised fully LLM-generated research abstracts for information overload without focus ([ACM](https://dl.acm.org/doi/10.1145/3772318.3793386)).

Clark et al. infer difficulty from earlier psycholinguistic work and did not measure reading times or comprehension on model text.

## 8. Word-level tells

Word and punctuation tells are the easiest to count and the best known, but they cost the reader little and change quickly between models. In Graphite's nine-model study, 65% of tells were unique to one model family ([Progressive Robot summary](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/)). Stance, tricolons and grammar are covered in sections 5, 6 and 7.

| Level | Pattern | Key evidence |
| --- | --- | --- |
| Lexical | Excess "style words" (*delve*, *intricate*, *notably*, *crucial*, *potential*) | Kobak et al. measured excess vocabulary across 15M PubMed abstracts. At least 13.5% of 2024 abstracts were LLM-processed, reaching 40% in some subcorpora ([arXiv 2406.07016](https://arxiv.org/abs/2406.07016v5)). Juzek & Ward isolated 21 focal words overused by ChatGPT ([COLING 2025](https://arxiv.org/html/2412.11385v1)). |
| Lexical | Genre-specific favourites | GPT variants used *camaraderie* and *tapestry* about 150x more than humans; Llama used *unease* 60–100x more ([Reinhart et al., PNAS 2025](https://www.cmu.edu/dietrich/statistics-datascience/news/2025/large-language-models-writing-text.html)). |
| N-gram ("slop") | Fiction clichés and stock names (*voice barely above a whisper*, *Elara*) | Some patterns appear over 1,000x more often than in human text; in one model *unsettlingly* was 3,833x over-represented ([Paech et al., Antislop](https://arxiv.org/pdf/2510.15061v1)). |
| Punctuation | Em dash | Rates range from 0.0 per 1,000 words (Llama) to 9.1 (GPT-4.1, even when told not to). Freeburg argues the dash is markdown's structural habit leaking into prose ([arXiv 2603.27006](https://arxiv.org/pdf/2603.27006), [summary](https://www.opentrain.ai/tools/hf-eval-papers/paper/9534889f-bbe2-4d7d-b28e-7f353322f3f4)). Population-level rises are reported in medRxiv preprints ([arXiv 2606.29540](https://arxiv.org/pdf/2606.29540)) and US congressional press releases ([arXiv 2608.05889](https://arxiv.org/pdf/2608.05889)). |
| Diversity | Homogenization | Essays co-written with InstructGPT were more alike and less lexically diverse; essays with base GPT-3 were not ([Padmakumar & He, ICLR 2024](https://arxiv.org/pdf/2309.05196)). |

Individual words fade as users and labs notice them, while sentence-level shapes such as antithesis keep appearing in newer models (section 1).

Yakura et al. found these tics spreading to people. They analysed 740,249 hours of YouTube academic talks and podcasts. After ChatGPT's release, words it prefers (*delve*, *comprehend*, *boast*, *swift*, *meticulous*) rose measurably in human speech, including unscripted conversation ([arXiv 2409.01754](https://arxiv.org/pdf/2409.01754v3), [abstract](https://cloud.linkwarden.app/api/v1/archives/1537884?format=2)).

## 9. Recent models: Opus 5.5 and GPT-6 Astra

Opus 5.5 (released 22 September 2026) cut the cosmetic tells sharply and grew the structural ones. Anthropic says it puts the most important information up front, uses less jargon and fewer idiosyncratic phrases, and in its evaluations gave answers 40% less verbose than Opus 5 ([Anthropic](https://www.anthropic.com/claude-opus-5-5)). Independent measurements confirm fewer idiosyncratic phrases and disagree on length; none tested whether key information comes first. All of the independent data below comes from detection companies and blogs, not peer-reviewed work.

| Measure | Opus 5 | Opus 5.5 | Source |
| --- | --- | --- | --- |
| Em dashes per 1,000 words | 2.92 | 0.015 | [Graphite](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/) |
| "Claudisms" per 1,000 words | 4.79 | 2.38 | [Arize](https://github.com/jimbobbennett/claude-compare) |
| Mannered-prose score (human 6.65) | 16.75 | 10.57 | Graphite |
| Mean sentence length (words) | 14.53 | 12.50 | [Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5) |
| Total tells at 2x+ the human rate | 2,666 | 2,548 | Graphite |
| Average response length, 1,000 Arena prompts (words) | 643.4 | 640.5 | Pangram |
| Caveat markers per 1,000 words | 5.48 | 6.74 | Pangram |
| Bullet items per 1,000 words | 7.36 | 13.63 | Pangram |
| Summarization markers per 1,000 words | 0.016 | 0.171 | Pangram |

The rows above the response-length line improved; the last three got worse (sections 4–6). Arize's blog-writing test found Opus 5.5 about 8% longer than Opus 5 ([Arize](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/)). Its newest signature is the importance flag: "this matters" at 116x the human rate (section 4). Processing load fell on 19 of 21 measures (section 7).

Creative writing narrowed. On 333 paired fiction prompts, a blind grader scored Opus 5.5 lower than Opus 5 on originality, surprise and thematic development, by 0.75 points on a 5-point scale. Stories shifted toward hope and family and away from darker themes such as mortality and grief ([Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)). The grader was itself an LLM (Haiku 4.5).

For GPT-6 Astra, Graphite's comparison shows a different profile: heavy hedging ("does not establish", "not necessarily"), contrast written as "not simply X" or "rather than relying on X", and vocabulary moving further from human text (divergence 0.101 to 0.109), while Opus 5.5 moved closer (0.064 to 0.052) ([Graphite via Progressive Robot](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/)).

## 10. Why it happens

The strongest evidence points to post-training, specifically preference data, rather than architecture or pre-training. Where studies compare them, base models usually show these tics less than tuned versions; accommodation (section 3) is the exception.

| Mechanism | What it explains | Evidence |
| --- | --- | --- |
| Raters reward specific forms | Antithesis, style words, sycophancy | Contrast forms raise the odds of a response being chosen in preference data ([Zamaraeva et al.](https://arxiv.org/html/2610.10092), [Peng et al.](https://arxiv.org/html/2610.22249)). Juzek & Ward found no evidence for architecture or training data as the cause of word overuse, and mixed evidence for RLHF ([arXiv 2412.11385](https://web3.arxiv.org/pdf/2412.11385)); a follow-up ties it more firmly to human feedback ([arXiv 2508.01930](https://fugumt.com/fugumt/paper_check/2508.01930v1_enmode)). Matching the user's views predicts preference ([Sharma et al.](https://arxiv.org/html/2310.13548v4)). |
| Typicality bias leads to mode collapse | Sameness, narrow register, homogenization | Annotators prefer familiar text, so tuning sharpens the model toward its most typical outputs, even with a perfect reward model ([Zhang et al., Verbalized Sampling](https://arxiv.org/html/2510.01171v1)). |
| Tuning narrows style | Dense, noun-heavy prose | Differences from human writing are larger for instruction-tuned than base models ([Reinhart et al.](https://arxiv.org/html/2410.16107v2)). |
| Rewarded tics spread | Persona and house idioms | A reward aimed at one persona generalised to all ([OpenAI](https://openai.com/index/where-the-goblins-came-from/)). |
| Training-data composition | Em dashes, formatting | Markdown-heavy corpora are the leading hypothesis for the em dash ([Freeburg](https://arxiv.org/pdf/2603.27006)). |
| Attention | Focus leakage | To avoid a concept a transformer must attend to it ([Holtzman & West](https://arxiv.org/html/2605.10794)); reasoning adds tokens that re-attend to it (section 2). |

Three further training pressures explain sections 4–7:

- Length bias in reward models favours longer answers at equal quality, which drives padding ([Kim, Oh & Lee, 2025](https://arxiv.org/pdf/2511.12573v1); [YapBench](https://arxiv.org/pdf/2601.00624)).
- Format bias in human and model judges favours bold, lists and exclamations, which drives format inflation ([Zhang et al., ACL 2025](https://arxiv.org/html/2409.11704v2)).
- Density pressure from post-training on math, code and reasoning favours compressed constructions, which drives processing load ([Clark, Martin & Mahowald, 2026](https://arxiv.org/html/2610.29162)).

The tics may become self-reinforcing. Models trained on increasingly LLM-shaped text, and humans adopting LLM vocabulary (section 8), both push in that direction. Padmakumar & He flag this risk for future models trained on homogenized content ([arXiv 2309.05196](https://arxiv.org/html/2309.05196v3)).

## 11. Detection caveats and mitigation

No single tic proves machine authorship. Mitigation aims to bring rates down to the human baseline for the genre.

### Caveats

- Every pattern here has legitimate human uses. Even human Mandarin antitheses were only 63.6% substantive ([Peng et al.](https://arxiv.org/html/2610.22249)).
- Rates depend on genre. Models can be under the human rate in one genre and over it in another ([Boggia](https://arxiv.org/pdf/2607.21498)).
- Readers disagree on what grates: annotators agreed only weakly on which antitheses were annoying (κ = 0.18) ([Zamaraeva et al.](https://arxiv.org/html/2610.10092)).
- Humans are adopting LLM vocabulary, so word-level tells get weaker over time ([Yakura et al.](https://arxiv.org/pdf/2409.01754v3)).

### What works

| Method | Target | Measured effect |
| --- | --- | --- |
| One-line prompt instruction | Antithesis | Cut density by 70–72% in Italian oratory and argument ([Boggia](https://arxiv.org/pdf/2607.21498)). |
| Affirmative rewrite pass | Antithesis | Brought density to zero; a scaled SFT adapter reached the human rate ([Boggia](https://arxiv.org/pdf/2607.21498)). |
| Antislop sampler (backtrack and resample) | Any listed phrase or regex | Suppressed 8,000+ patterns while keeping quality; plain token banning broke down at 2,000 ([Paech et al.](https://arxiv.org/pdf/2510.15061)). |
| FTPO fine-tuning | Slop patterns | Removed 83–92% of targeted patterns, with quality within 1% of baseline and 95–102% of baseline diversity. DPO removed 80–82%, lost about 5–15 quality points and kept 74–92% of diversity. On Llama-3.3-70B, FTPO reached only 66% ([Paech et al.](https://arxiv.org/pdf/2510.15061)). |
| Verbalized sampling (ask for several answers with probabilities) | Mode collapse, sameness | Improved diversity in creative writing, dialogue and QA without hurting accuracy ([Zhang et al.](https://arxiv.org/abs/2510.01171?context=cs)). |
| Decoy focus ("focus on Y instead") | Focus leakage | Partially redirects leakage to the decoy ([Holtzman & West](https://chatpaper.com/paper/278696)). |
| Anonymise the reasoning trace before answering | Leakage via reasoning | Improved answer privacy (+3.13 points) at a utility cost ([Green et al.](https://www.themoonlight.io/es/review/leaky-thoughts-large-reasoning-models-are-not-private-thinkers)). |

Padding and format inflation are mostly addressed in training. Counterfactual data that varies length while holding content fixed reduced length bias in reward models and produced shorter policy outputs ([Kim, Oh & Lee](https://arxiv.org/pdf/2511.12573v1)). For users, the prompt-level equivalents are a stated length budget and a rule against unrequested summaries and headings; no study here measures their effect.

Practical rules for prompts: keep irrelevant details out of context, and edit drafts in a separate pass that targets known patterns.

## Sources

Several 2026 papers below are preprints, not yet peer-reviewed.

### Antithesis and rhetoric

- Zamaraeva, Gude, Santos-Ríos & Gómez-Rodríguez (2026). [The rise of antithesis in NLP papers](https://arxiv.org/html/2610.10092). arXiv 2610.10092.
- Peng, Jing, Liu, Meng & Liu (2026). [Not X, but When: Diagnosing a Mandarin LLM writing tic](https://arxiv.org/html/2610.22249). arXiv 2610.22249.
- Boggia (2026). [Artificial Epanorthosis](https://arxiv.org/pdf/2607.21498). arXiv 2607.21498.
- Paech, Roush, Goldfeder & Shwartz-Ziv (2025). [Antislop](https://arxiv.org/abs/2510.15061). ICLR 2026.

### Leakage

- Gonen, Blevins, Liu, Zettlemoyer & Smith (2025). [Semantic leakage in language models](https://arxiv.org/pdf/2408.06518v3). NAACL 2025.
- Holtzman & West (2026). [Can You Keep a Secret?](https://arxiv.org/html/2605.10794) arXiv 2605.10794.
- Green, Gubri, Puerto, Yun & Oh (2025). [Leaky Thoughts](https://arxiv.org/html/2506.15674v2). EMNLP 2025.
- [Lost in the Noise: How reasoning models fail with contextual distractors](https://arxiv.org/pdf/2601.07226) (2026). arXiv 2601.07226.
- [Are reasoning VLMs robust to semantic visual distractions?](https://arxiv.org/html/2606.08894v1) (2026). arXiv 2606.08894.
- OpenAI (2026). [Where the goblins came from](https://openai.com/index/where-the-goblins-came-from/).

### Register, slang and sycophancy

- Reinhart et al. (2025). [Do LLMs write like humans?](https://arxiv.org/html/2410.16107v2) PNAS.
- Blevins, Schmalwieser & Roth (2026). [Do language models accommodate their users?](https://arxiv.org/html/2508.03276v2) EACL 2026.
- Sun, Hu, Gupta, Zemel & Xu (2024). [Knowledge of slang in LLMs](https://arxiv.org/abs/2404.02323v2). NAACL 2024.
- [Finding A Voice: Evaluating African American dialect generation](https://arxiv.org/html/2501.03441v1) (2025).
- Sharma et al. (2024). [Towards understanding sycophancy in language models](https://arxiv.org/html/2310.13548v4). ICLR 2024.

### Lexis, punctuation, stance, diversity

- Kobak, González-Márquez, Horvát & Lause (2025). [Delving into LLM-assisted writing in biomedical publications](https://arxiv.org/abs/2406.07016v5).
- Juzek & Ward (2025). [Why does ChatGPT "delve" so much?](https://arxiv.org/html/2412.11385v1) COLING 2025.
- Yakura et al. (2025). [LLM influence on human spoken communication](https://arxiv.org/pdf/2409.01754v3).
- Freeburg (2026). [The Last Fingerprint: How markdown training shapes LLM prose](https://arxiv.org/pdf/2603.27006).
- Zhou, Jurafsky & Hashimoto (2023). [Navigating the grey area](https://arxiv.org/pdf/2302.13439). EMNLP 2023.
- Rathi, Jurafsky & Zhou (2025). [Humans overrely on overconfident language models, across languages](https://arxiv.org/html/2507.06306v2).
- Padmakumar & He (2024). [Does writing with language models reduce content diversity?](https://arxiv.org/pdf/2309.05196) ICLR 2024.
- Zhang et al. (2025). [Verbalized Sampling](https://arxiv.org/html/2510.01171v1).

### Padding, stance, format and processing load

- Borisov, Gröger, Mikhael & Schreiber (2026). [Do Chatbot LLMs Talk Too Much? The YapBench Benchmark](https://arxiv.org/pdf/2601.00624). arXiv 2601.00624.
- Kim, Oh & Lee (2025). [Mitigating Length Bias in RLHF through a Causal Lens](https://arxiv.org/pdf/2511.12573v1). arXiv 2511.12573.
- Zhang, Xiong, Chen, Zhou, Huang & Zhang (2025). [From Lists to Emojis: How Format Bias Affects Model Alignment](https://aclanthology.org/2025.acl-long.1308/). ACL 2025.
- Clark, Martin & Mahowald (2026). [Why is AI-generated language so hard to understand?](https://arxiv.org/html/2610.29162) arXiv 2610.29162.
- [LLM or Human? Perceptions of Trust and Quality in Research Summaries](https://dl.acm.org/doi/10.1145/3772318.3793386) (2026). CHI 2026.

### Recent models (industry and blog sources, not peer-reviewed)

- Anthropic (2026). [Introducing Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5).
- Pangram (2026). [Can Pangram detect Claude Opus 5.5?](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)
- Graphite (2026), Opus 5.5 update to its AI-tells study, as reported by [Progressive Robot](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/).
- Arize (2026). [Anthropic says it fixed Claude's writing. I ran the evals to check.](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/) Data: [claude-compare](https://github.com/jimbobbennett/claude-compare).

## Appendix: self-check against this guide

This guide was checked against the patterns it describes. Each change is listed below with its original wording, in order of the current section numbers. Antithesis and bold formatting were the most frequent problems.

| # | Section | Pattern | Original | Revised |
| --- | --- | --- | --- | --- |
| 1 | Summary | Tricolon + substitution antithesis | "LLM speech tics are measurable, mostly created by post-training on human preferences, and increasingly studied as linguistic phenomena rather than detection features." | "LLM speech tics are measurable, and most trace back to post-training on human preferences. Linguists now study them as language change in their own right." |
| 2 | 1 | Colon reveal + additive antithesis; inanimate subject | "The Boggia result matters: overuse is genre-dependent. ... so the tic is a register mismatch, not just a frequency problem." | "Boggia found that overuse depends on genre. ... which makes the tic partly a register mismatch." |
| 3 | 1 | Antithesis in a bold lead-in; substitution antithesis | "Explicit rather than implied. Model antitheses spell out the negation with not/isn't instead of letting the reader infer the contrast (Dead Language Society, an essay rather than a study)" (label set in bold) | "The negation is spelled out. Model antitheses state it with not or isn't, where human writers often leave the contrast for the reader to infer (Dead Language Society, an essay without measurements)" |
| 4 | 1 | Postposed negation | "...place it in commercial preference data and objectives, not in post-training as such." | "...locate it in the preference data and objectives of commercial models." |
| 5 | 2 | Corrective antithesis | "This is leakage across training contexts, not within a prompt: ..." | "This is leakage across training contexts: ..." |
| 6 | 2 | Style word | "The post's key mechanism:" | "The post's proposed mechanism:" |
| 7 | 2 | Question heading + signpost previewing the list | "Do reasoning models and RL make it worse? / Partly yes. There are three mechanisms with direct evidence, and one counter-signal." | "How reasoning models and RL amplify it" (preview removed) |
| 8 | 2 | Substitution antithesis | "...so the leak moved into the trace rather than disappearing." | "...so the leak moved into the trace." |
| 9 | 2 | Additive antithesis in a bold lead-in | "Post-training can cause it, not just amplify it." | "Post-training can also cause it." |
| 10 | 2 | Substitution antithesis | "they wrote away from the secret instead of toward it" | "they steered their stories away from the secret" |
| 11 | 3 | Adjective tricolon | "(dense, polite, expository)" | "(dense and expository)" |
| 12 | 3 | Unsourced claim | "This predicts what users see in practice: casual or profane input pulls the model into a casual or profane register..." | "By extension (not tested in the paper), casual or profane input should pull a model into a matching register..." |
| 13 | 3 | Postposed negation | "...are a model-made idiom, not a borrowed one." | "...are an idiom the model invented." |
| 14 | 4 | Unsupported superlative | "It is the most direct cause of low signal-to-noise, and its origin is well documented..." | "Its origin is well documented..." |
| 15 | 4 | Aphoristic closing line | "The test for any of these is deletion. ... An importance flag also asks the reader to take significance on trust; stating the consequence shows it." | "To test any of these, delete the sentence: if the reader loses nothing, it was padding. Where something is important, stating its consequence lets the reader judge that directly." |
| 16 | 4 | Inanimate subject with animate verb | "YapBench ... names the forms of excess" | "They name the forms of excess" |
| 17 | 5 | Inanimate subject with animate verb | "A writer's confidence markers tell the reader which claims to lean on." | "Readers use a writer's confidence markers to decide which claims to lean on." |
| 18 | 5 | Inanimate subject with animate verb | "YapBench lists added caveats" | "The YapBench authors list added caveats" |
| 19 | 5 | Inference stated as fact | "Combined with confident errors, the result is worse than either alone: the reader learns to ignore the markers, including the accurate ones." | "Combined with confident errors, it likely teaches readers to ignore the markers, accurate ones included." |
| 20 | 5 | Substitution antithesis | "...where stance follows the user's view instead of the evidence." | "...where stance follows the user's view." |
| 21 | 6 | Unsupported superlative and absolute | "...fragments that never connect... This family has the clearest causal evidence of any in this guide" | "...can break reasoning into fragments that don't connect... The training cause has been shown experimentally" |
| 22 | 6 | Unsourced claim | "Sentences of similar length read as mechanical. Human prose varies its pacing..." | "Human prose varies its sentence length; the Opus 5.5 figures above show that variation shrinking." |
| 23 | 6 | Tricolon inside the definition of tricolons; inanimate subject | "Lists of exactly three (adjectives, benefits, takeaways) ... Wikipedia's guide notes" | "Tricolons, lists of exactly three items ... Editors of Wikipedia's guide note" |
| 24 | 7 | Preference contrast ("X over Y") | "rewards information density over communication" | "rewards information density at the expense of communication" |
| 25 | 8 | Aphoristic antithesis repeating the next sentence | "Vocabulary tics move; structure tics stay. Individual words fade as users and labs notice them..." (first sentence set in bold) | "Individual words fade as users and labs notice them..." |
| 26 | 9 | Overclaim about the sources | "Independent measurements on other prompt sets agree on the first two claims and disagree on length." | "Independent measurements confirm fewer idiosyncratic phrases and disagree on length; none tested whether key information comes first." |
| 27 | 9 | Tricolons picked from longer source lists | "toward hope, family and friendship and away from mortality, grief and loss" | "toward hope and family and away from darker themes such as mortality and grief" |
| 28 | 10 | Overconfident strengthener (contradicted by section 3) | "Base models consistently show these tics less than their tuned versions." | "Where studies compare them, base models usually show these tics less than tuned versions; accommodation (section 3) is the exception." |
| 29 | 10 | Overconfident framing | "A feedback loop is forming. ... both risk entrenching the tics." | "The tics may become self-reinforcing. ... both push in that direction." |
| 30 | 11 | Corrective antithesis | "The aim is to calibrate rates to the human baseline for the genre, not to ban the forms." | "Mitigation aims to bring rates down to the human baseline for the genre." |
| 31 | 11 | Straw negation | "Human Mandarin antitheses were 63.6% substantive, not 100%" | "Even human Mandarin antitheses were only 63.6% substantive" |
| 32 | 11 | Tricolon + repeated advice | "say what to do rather than what to avoid; keep irrelevant details out of context; separate drafting from an editing pass..." | "keep irrelevant details out of context, and edit drafts in a separate pass..." |
| 33 | Throughout | Hyphen for numeric ranges (practitioner-documented tell), 10 places | "2-9x", "2.5-9.2x", "68-77%", "2025-26" and others | En dashes: "2–9x", "2.5–9.2x" and so on |
| 34 | 1–10 | Format inflation: 29 bold lead-in labels on bullets and paragraphs | e.g. "Recaps. A closing summary...", "Length bias in reward models..." (labels set in bold) | Labels removed or folded into the first sentence: "A closing summary...", "Length bias in reward models..." |
| 35 | Throughout | Format inflation: inline bold and emphasis | Bold for introduced terms ("antithesis"), bold labels ("Counter-signal:"), 21 bold paragraphs used as subheadings, and 5 italic emphases | Terms in italics, labels in plain text, real subheadings in place of bold paragraphs, and one italic emphasis kept |

### Kept on purpose

- Contrasts that are the finding itself, such as base vs tuned models, or "rather than architecture or pre-training" in section 10, where a study tested both sides.
- "Name what to talk about instead of what to avoid" (section 2). It is the advice, and an affirmative version would lose the point.
- The Hegel comparison in section 1, which places antithesis relative to dialectic.
- Italics for introduced terms such as antithesis and semantic leakage, and for quoted words such as delve. One italic emphasis remains, on "more cautious" in section 2.
- The labels "Counter-signal:", "Working hypothesis:" and "Practical upshot:" in section 2, and "Practical rules for prompts:" in section 11. They stay, in plain text, because they mark how far each paragraph is supported by evidence.
- The sentence under the summary table that points to sections 9–11, which the table does not list.
- The tables, which compare items on shared attributes.
- "cut the cosmetic tells sharply and grew the structural ones" in section 9. It is a balanced pair, but both halves are measured.
- Reporting verbs such as "attention maps showed". Rewriting every inanimate subject would make the text harder to read.
- Patterns in quotation marks, which name a pattern as an example.

The document contains no em dashes.
