# Measured prose characteristics of Claude Opus 4.5 to 5.6

Status tags on numbers: **P** = primary, read at the source. **V** = vendor claim or vendor research, read at the source. **S** = secondary or search extract only, original not opened. **O** = own calculation on a named public data set, done for these notes on 30 Dec 2026 and not published elsewhere. Rates are per 1,000 words unless a unit is given. No value is carried over from one version to another.

## 1. Release timeline since Opus 4.5, and what Anthropic said about writing style

### Takeaway
Opus 5.6 (21 Dec 2026) is the newest Opus. Anthropic first named prose style as a headline change with Opus 5.5 (22 Sep 2026); the 4.5, 4.6 and 4.7 posts say nothing about it. The claude.ai system prompts are the better version-by-version record, because they name the tics Anthropic was suppressing.

### Cited Findings

| Version | Release | What Anthropic said about prose | Source |
|---|---|---|---|
| Opus 4.5 | 24 Nov 2025 | Nothing on prose style. Retires 22 Jan 2027 | [post](https://www.anthropic.com/news/claude-opus-4-5), [deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Opus 4.6 | 5 Feb 2026 | Nothing in the post. claude.ai system prompt: "Claude avoids saying 'genuinely', 'honestly', or 'straightforward'" | [post](https://www.anthropic.com/news/claude-opus-4-6), [system prompts](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-6) |
| Opus 4.7 | 16 Apr 2026 | Post covers literal instruction following, not prose. A search of the system prompt found no word ban | [post](https://www.anthropic.com/news/claude-opus-4-7), [system prompt](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-7) |
| Opus 4.8 | 28 May 2026 | Guide: "tends toward a direct, opinionated style with minimal validation-forward phrasing and sparing emoji use". System prompt avoids "genuinely", "honestly", "actually" | [post](https://www.anthropic.com/news/claude-opus-4-8), [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8) |
| Fable 5 | 9 Jun 2026 | Guide warns of "dense arrow-chain shorthand" and "hyphen-stacked compounds, or labels you made up earlier" | [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) |
| Sonnet 5 | 30 Jun 2026 | none noted | [release notes](https://platform.claude.com/docs/en/release-notes/overview) |
| Opus 5 | 24 Jul 2026 | Guide: "default user-facing responses run longer than prior Opus models'" | [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5), [post](https://www.anthropic.com/news/claude-opus-5) |
| Fable 5.1 | 1 Sep 2026 | Guide: "few stock phrases and little unexplained jargon", but denser prose with longer sentences and fewer paragraph breaks. Defines "mannered prose" | [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1) |
| Opus 5.5 | 22 Sep 2026 | "major improvements to the way Opus 5.5 writes and communicates, one of the most common areas of feedback we heard about Opus 5"; "less likely to use jargon or idiosyncratic phrases" | [post](https://www.anthropic.com/claude-opus-5-5) |
| Sonnet 5.5 / Haiku 5.5 | 28 Sep / 7 Oct 2026 | none noted | [release notes](https://platform.claude.com/docs/en/release-notes/overview) |
| Fable 5.2 | 9 Nov 2026 | Guide: writing rated above Fable 5.1, similar in clarity to Opus 5.5 | [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) |
| Opus 5.6, Sonnet 5.6 | 21 Dec 2026 | "writes more concisely than Claude Opus 5.5. In rare cases, its writing is too terse for detailed work such as legal review". The post has no prose section | [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), [post](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) |

- The Opus 5 claude.ai prompt later gained an explicit list of tics (present in the 30 Oct 2026 version): "It avoids mannered devices: asides set off by em-dashes, 'not X, but Y' framing, colon-then-reveal sentences, scare quotes around invented labels, and stock phrases such as 'worth noting' or 'honest caveat'. It prefers short, direct sentences over compressed or clever phrasing." (V) — [Opus 5 system prompts](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5)
- The Opus 5.5 and 5.6 prompts carry none of those bans. They restrict over-formatting instead. (V; absence found by text search) — [system prompts](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5)
- Anthropic's definition: "Mannered prose substitutes metaphor and flourish for direct statement. Instead of 'a parameter worth varying,' the mannered writer produces 'a dial worth turning.' Instead of 'this point still matters,' they write 'this point earns its keep.'" (V) — [Fable 5.1 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1)
- **Conflict with the field guide:** "40% less verbose" is a customer quote from Box inside the post ("In our evaluations… its answers were 40% less verbose without losing accuracy"). It is not Anthropic's own evaluation. — [Opus 5.5 post](https://www.anthropic.com/claude-opus-5-5)

### Inferences
- The bans track the measurements. "Genuinely" was banned from 4.6 on, and its rate in web articles still rose from 0.19 (4.6) to 0.62 (5) through the API, where no system prompt applies (section 4).
- Text from claude.ai and from the API will differ for the same version, because the prompts suppress named tics.

### Gaps
- System cards for Opus 4.7, 4.8, 5, 5.5 and 5.6 were not opened. www.anthropic.com redirects them to assets.claude.com, which is blocked here. Any style evaluation in them is missing from these notes.
- No prompting guide page for Opus 4.7 was found (404).

## 2. Opus 5.6: what has been published about its prose

### Takeaway
No independent style study of Opus 5.6 was found nine days after release. One small test, seen only in a search extract, reports shorter answers and no em dashes.

### Cited Findings
- Vendor statement: more concise than Opus 5.5, sometimes too terse. Asking for full detail made legal and research responses 25–35% longer. Anthropic advises removing old style rules that tell the model to drop grammar for brevity. (V) — [Opus 5.6 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), [what's new](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- aiwiz.uk: Opus 5.6 at max effort averaged 345 words per answer against 571 for Opus 5.5; em dashes 0 against 0.02. The same article says it found no published evidence that 5.6 is a better writer. (S; page blocked, prompts and sample size unknown) — [aiwiz.uk](https://aiwiz.uk/blog/claude-opus-5-6/)
- Pangram's homepage lists "Claude Opus 5.6 99.2% detected, Benchmarked Dec 2026" and Fable 5.2 at 99.1%. No style metrics. (V) — [Pangram](https://www.pangram.com/)
- EQ-Bench had no Opus 5.6 entry on 30 Dec 2026 (its results page returns 404). (P) — [EQ-Bench creative writing](https://eqbench.com/creative_writing.html)

### Inferences
- Rules tuned on Opus 5.5 are untested on 5.6. The high Pangram rate only shows that the text is still separable; it does not say by which features.

### Gaps
- Nothing found on Opus 5.6 vocabulary, sentence length, contrast frames, hedging or list use.
- No public prose corpus of Opus 5.6 output was found on Hugging Face. The one 5.5-vs-5.6 set found contains SVG drawings ([pelicans](https://huggingface.co/datasets/mddb-cc/claude-pelican-opus-5.5-vs-5.6)).

## 3. Measured values for Opus 4.5, 4.6, 4.7 and 4.8

### Takeaway
Published style numbers are thin for 4.6 and close to absent for 4.5, 4.7 and 4.8. Two public data sets fill part of the gap: EQ-Bench publishes 96 stories per model on identical prompts for every Opus from 4 to 5.5, and a Hugging Face pair has Opus 4.7 and 5.5 answers to the same prompts.

### Cited Findings

**3a. Fiction, all versions on identical prompts (O).** 32 prompts × 3 runs = 96 stories per model, about 90,000–103,000 words each, target 1,000 words. Data: [EQ-Bench sample pages](https://eqbench.com/results/creative-writing-v3/claude-opus-4-5-20251101.html) (one page per model name). No human baseline. The published runner uses temperature 0.7 where allowed and disables thinking for older Anthropic models ([repo](https://github.com/EQ-bench/creative-writing-bench)); settings for 5 and 5.5 are not stated there.

| Feature | 4 | 4.5 | 4.6 | 4.7 | 4.8 | 5 | 5.5 | Fable 5 | Fable 5.1 | Sonnet 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| Em dash | 8.56 | 11.09 | 13.18 | 11.34 | 11.27 | 8.86 | **1.32** | 12.87 | 7.20 | 9.73 |
| 95% interval | 7.7–9.4 | 10.3–12.0 | 12.0–14.4 | 10.2–12.7 | 10.2–12.4 | 8.1–9.6 | 0.9–1.9 | – | – | – |
| Stories with any em dash | 92% | 99% | 99% | 96% | 99% | 100% | 43% | 94% | 93% | 99% |
| Semicolon | 0.08 | 0.10 | 0.09 | 0.65 | 0.37 | 0.59 | 0.23 | 0.78 | 0.64 | 0.10 |
| Mean sentence length (words) | 8.1 | 8.1 | 9.1 | 8.8 | 8.8 | 9.9 | 8.4 | 9.1 | 9.0 | 12.1 |
| Sentence-length CV | 0.75 | 0.86 | 0.95 | 1.00 | 0.88 | 1.02 | 0.86 | 0.92 | 0.94 | 0.96 |
| Sentences ≥25 words | 2.6% | 4.2% | 7.7% | 7.2% | 6.0% | 10.0% | 4.8% | 7.2% | 7.0% | 14.0% |
| "wasn't X. It was Y" pairs | 0.11 | 0.25 | 0.56 | 0.60 | 0.50 | 0.71 | 0.59 | 0.41 | 0.53 | 0.49 |
| "Not X." fragments | 0.38 | 0.61 | 0.91 | 0.71 | 0.61 | 0.70 | 0.60 | 0.43 | 0.89 | 0.58 |
| Triad "a, b, and c" | 0.71 | 1.15 | 1.53 | 2.00 | 1.71 | 2.77 | 2.45 | 2.09 | 2.03 | 1.80 |
| "the way" | 0.42 | 0.47 | 1.06 | 1.18 | 1.22 | 1.19 | 1.23 | 1.27 | 1.43 | 1.47 |
| "something" | 2.60 | 4.10 | 3.38 | 3.20 | 2.58 | 2.71 | 2.47 | 2.47 | 2.40 | 4.36 |
| Spelled-out numbers (three…hundred) | 4.68 | 5.62 | 7.05 | 6.64 | 4.93 | **11.50** | 6.49 | 7.10 | 6.94 | 5.94 |
| "eleven" | 0.01 | 0.07 | 0.39 | 0.30 | 0.26 | **1.08** | 0.48 | 0.52 | 0.64 | 0.33 |
| ", which" | 0.31 | 0.83 | 1.40 | 1.39 | 0.96 | 2.45 | 1.51 | 1.71 | 1.53 | 1.26 |
| Adverbs in -ly | 15.4 | 13.4 | 10.9 | 9.5 | 10.4 | 8.2 | 10.3 | 12.2 | 8.4 | 14.0 |
| Ellipsis | 3.19 | 1.42 | 0.66 | 0.41 | 0.40 | 0.19 | 0.96 | 0.57 | 0.28 | 0.23 |

- Long-form fiction from the same site shows the same dash pattern: 4.5 11.33, 4.6 17.08, 4.7 10.99, 4.8 13.31, 5 9.71, 5.5 0.37. 156 chapters or planning texts per model, 105 for Opus 5.5. (O) — [example report](https://eqbench.com/results/creative-writing-longform/claude-opus-5-5_longform_report.html)
- Opus 5.5's remaining fiction dashes are clustered: in a second 5.5 set, 10 of 96 stories hold 53–62% of them. (O) — [eqbench-cw-claude](https://github.com/mrdivax/eqbench-cw-claude)

**3b. EQ-Bench "slop score"** (overused words, "not X but Y", overused trigrams; lower is better). (P) — [creative writing v3](https://eqbench.com/creative_writing.html), [longform](https://eqbench.com/creative_writing_longform.html), [score definition](https://github.com/sam-paech/slop-score)

| | 4 | 4.5 | 4.6 | 4.7 | 4.8 | 5 | 5.5 | Fable 5 | Fable 5.1 | Sonnet 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| Creative writing v3 | 17.44 | 16.23 | 12.12 | 11.09 | 13.16 | **6.59** | 10.43 | 10.28 | 8.16 | 11.60 |
| Longform | – | 20.22 | 16.86 | 9.06 | 9.39 | **5.64** | 8.97 | 8.31 | 7.59 | 13.53 |

**3c. Opus 4.7 against 5.5 on identical chat and science prompts (O).** 1,316 prompt pairs sampled from the English prompts with at least 80 words of answer (900 chat, 388 science, 28 other); 573,265 and 967,979 words. Code blocks and rules removed. Opus 4.7 ran with thinking disabled and a 4,096-token cap; Opus 5.5 with always-on thinking. Model labels are the uploader's. — [4.7 set](https://huggingface.co/datasets/asparius/dolci-instruct-sft-opus4.7), [5.5 set](https://huggingface.co/datasets/asparius/dolci-instruct-sft-opus5.5)

| Feature | 4.7 | 5.5 |
|---|---|---|
| Em dash, all (95% interval) | 8.20 (7.6–8.9) | 0.93 (0.65–1.34) |
| Em dash, chat / science | 9.34 / 6.38 | 1.19 / 0.09 |
| Answers with any em dash | 66% | 13% |
| Semicolon | 2.39 | 1.34 |
| Words per answer | 436 | 736 |
| Mean sentence length, chat / science | 8.5 / 12.4 | 8.4 / 11.0 |
| Sentences ≥25 words, science | 11.7% | 4.9% |
| Triad | 2.60 | 3.16 |
| "X, not Y" tail | 0.78 | 0.65 |
| "not … but" | 0.24 | 0.15 |
| Bold lead-in bullets, science | 2.56 | 4.91 |
| Headers | 9.03 | 6.84 |
| "here's" | 0.31 | 0.10 |
| "let me know" | 0.12 | 0.02 |
| "would you like / want me to / if you'd like" | 0.45 | 0.15 |
| "genuine(ly)" | 0.28 | 0.16 |
| "specific(ally)" | 0.78 | 0.33 |
| crucial, essential, vital | 0.22 | 0.10 |
| Arrow → | 1.40 | 0.73 |
| "for example" | 0.08 | 0.18 |
| "this/that/it matters" | 0.02 | 0.05 |

- Phrases much more common in 4.7: "let me try", "let me walk", "setting up the problem", "the key insight", "to adjust the tone", "like me to". More common in 5.5: "is therefore", "mainly", "partly", "compared with", "such as a", "and so on", "nobody('s)", "everybody". (O, same data)

**3d. Published values**
- Opus 4.6, 1,000-word essays, provider defaults, no system prompt: 9.09 em dashes. Told "no markdown": 0.19. In a separate run 8.46 / 0.19 / 0.00 (default / no markdown / no em dashes), and 12.91 in 5,000-word essays. Human essays: weighted mean 3.23, range 0.33–17.12 (8 essays, 57,232 words). 10 topics, about 10,000 words per condition. (P) — [Freeburg](https://arxiv.org/abs/2603.27006)
- Opus 4.6 in web articles: section 4.
- Opus 4.5: Arena reportedly found that Opus 5 uses 2.3 times its em dashes, about twice its "load-bearing"-type phrases, and 510 words per response against 158. (S) — [AlphaSignal](https://alphasignal.ai/news/lm-arena-proves-claude-opus-5-writes-3x-more-but-simpler)
- Opus 4.7: Verbal Tic Index 0.317, 5.2% tic tokens, 84.2% content tokens. (P, **do not use**) The paper says all API calls ran 1–15 March 2026, but Opus 4.7 was released on 16 April 2026, so the label or the dates are wrong. — [arXiv 2604.19139](https://arxiv.org/abs/2604.19139), [release post](https://www.anthropic.com/news/claude-opus-4-7)
- Opus 4.8: no published style measurement found beyond the EQ-Bench scores.

### Inferences
- The em dash peaked at Opus 4.6 in fiction, eased slightly from 4.7 to 5, and collapsed only at 5.5.
- By slop score, Opus 5.5 is a step back from Opus 5 in fiction, although it is better on dashes. The word list and the dash count measure different things.
- Assistant-style offers ("let me know", "would you like") fell by about two thirds or more between 4.7 and 5.5. They are weak rules for current models.

### Gaps
- No expository or chat measurement of Opus 4.5 or 4.8 could be read at the source.
- The own calculations use simple patterns with no manual precision check. Treat differences under about 30% as noise.
- The full Hugging Face files sit on a blocked download host (us.aws.cdn.hf.co). The sample comes from the public viewer pages, so it is a slice of the 10,000 prompts and not a random draw.

## 4. The Graphite, Pangram and Arize figures checked at their primary sources

### Takeaway
Every figure in the earlier review that was checked matches its primary source. The main omission is the human baseline for em dashes: 3.13 in Graphite's corpus, so Opus 5's 2.92 was at the human level there and Opus 5.5's 0.015 is far below it.

### Cited Findings

**Graphite** (V; company research, not peer reviewed). [AI Tells, 16 Sep 2026](https://graphite.io/research/ai-tells); [Opus 5.5 update, 1 Oct 2026](https://graphite.io/research/ai-tells-opus-5-5-update).
- Corpus: 10,000 Common Crawl articles from before 30 Nov 2022. GPT-4.1 summarises each, and each model writes a new article from the summary. Aligned topics: 9,984 in the first study, 9,974 in the update.
- Prompt: "expert content writer", "professional yet friendly tone", "Use plain text only (no markdown)".
- A tell is a word, phrase or frame at 2 times the human rate or more, found in at least 500 (words), 250 (two-word), 100 (three-word) or 120 (frames) model articles. A frame is common words with gaps of one to three less common words.
- Mannered prose: Opus 5 scores each article 0–100 with Anthropic's definition, 1,000 topics, author hidden. The judge is itself a Claude model.
- Opus versions covered: 4, 4.6, 5 and 5.5. **Not 4.5, 4.7, 4.8 or 5.6.** Fable was excluded on purpose.

| Graphite measure | Human | Opus 4 | Opus 4.6 | Opus 5 | Opus 5.5 |
|---|---|---|---|---|---|
| Em dash | 3.13 | 0.66 | 0.20 | 2.93 | 0.015 |
| Semicolon | 1.39 | 0.30 | 0.03 | 0.59 | 0.1 |
| Exclamation mark | 2.81 | 0.02 | 0.01 | 0.02 | 0.0 |
| Question mark | 2.75 | 0.41 | 0.66 | 0.78 | – |
| Parenthetical asides | 7.68 | 0.21 | 0.06 | 0.94 | 1.1 |
| Commas | 54.3 | 47.8 | 54.4 | 65.7 | 65.7 |
| Mean sentence length (words) | 26.6 | 19.5 | 19.5 | 18.3 | 17.3 |
| Sentence-length SD | 16.96 | 6.30 | 7.42 | 8.40 | 7.2 |
| Lexical diversity (MTLD) | 85.6 | 149.5 | 129.0 | 150.3 | 132.4 |
| Mean word length (characters) | 4.90 | 5.90 | 5.26 | 5.20 | 5.1 |
| Flesch reading ease | 46.0 | 23.7 | 40.8 | 44.5 | 50.2 |
| "not X, it's Y" antithesis | 0.19 | 0.71 | 0.36 | 0.29 | 0.1 |
| Hallmark words (crucial, delve…) | 0.44 | 2.63 | 0.93 | 0.44 | 0.3 |
| Formulaic close | 0.15 | 0.52 | 0.44 | 0.25 | 0.3 |
| Mannered score (0–100) | 6.65 | 14.05 | 15.01 | 16.75 | 10.57 |
| Tells at 2x or more | – | 3,746 | 3,059 | 2,666 | 2,548 |
| Word divergence from human (JSD) | 0 | 0.106 | 0.062 | 0.064 | 0.052 |
| Three-word divergence (JSD) | 0 | 0.356 | 0.231 | 0.257 | 0.211 |

Feature sources: [feature values](https://graphite.io/articles/ai-tells/feature-values.json), [5.5 vs human](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-features.json) (rounded to one decimal by Graphite). Scores, tell counts and JSD come from the two study pages.

- Checked and confirmed: "this matters" 116x, "why _ matters" 92x, 2.92 → 0.015 em dashes, mannered 16.75 / 10.57 / 6.65, divergence 0.064 → 0.052. — [update](https://graphite.io/research/ai-tells-opus-5-5-update)
- The 116x rests on 536 uses in 9,974 Opus 5.5 articles against 4 in the human ones, about 0.06. — [bigram data](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-bigrams.json)
- Gizmodo's 26x for "dependable" is a misquote; Graphite's table says 23x. — [Progressive Robot](https://www.progressiverobot.com/2026/10/02/ai-writing-tells-opus-5-5-this-matters-graphite/)

**Pangram** (V), 1,000 first-turn chat prompts (LMSYS), 1,618,289 words over three models, no human baseline, effort not stated. — [Opus 5.5 post, 23 Sep 2026](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)

| Measure | Opus 5 | Opus 5.5 |
|---|---|---|
| Summary markers | 0.016 | 0.171 |
| Numbered items | 0.95 | 2.01 |
| Bullets | 7.36 | 13.63 |
| Caveat and uncertainty markers | 5.48 | 6.74 |
| Adverbs | 64.26 | 62.66 |
| Negations (missing from the field guide) | 10.52 | 7.53 |
| Mean sentence length (words) | 14.53 | 12.50 |
| Sentence-length CV | 0.534 | 0.475 |
| Words per response | 643.4 | 640.5 |

**Arize** (V), 80 blog posts (20 topics × 2 models × 2 runs, 53,225 and 57,408 words), medium effort, "technical blog writer" prompt, no human baseline. — [article](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/), [repo](https://github.com/jimbobbennett/claude-compare)

| Measure | Opus 5 | Opus 5.5 |
|---|---|---|
| Em dash | 12.9 | 0.05 |
| "Claudisms", all | 4.79 | 2.38 |
| Salience flag | 1.67 | 0.93 |
| Verdict intensifier | 1.10 | 0.38 |
| Signpost | 0.79 | 0.53 |
| Contrast reframe | 0.63 | 0.27 |
| Stock metaphor | 0.43 | 0.13 |
| Gotcha framing | 0.16 | 0.13 |
| Bold lead-in bullets | 2.02 | 4.96 |
| Rule of three | 2.71 | 3.66 |
| Words per post | 1,269 | 1,365 |

- The claudism judge is an LLM (gpt-6-luna) with recall of 59–65% and precision of about 26 in 30 against labels written by Claude. Earlier versions of the judge gave a drop of only 27–34%, not 50%. — [repo](https://github.com/jimbobbennett/claude-compare)

**Arena** (S; the original post was not found), high-reasoning Text Arena answers, Aug–Sep 2026, Opus 5 → 5.5: em dashes 15.2 → 0.8, semicolons 6.10 → 1.64, sentence length 12.14 → 10.03 words, response length 453 → 481 words, hedges 0.39 → 0.77. — [BleepingComputer](https://www.bleepingcomputer.com/news/artificial-intelligence/claude-opus-55-uses-95-percent-fewer-em-dashes-but-its-answers-are-getting-longer/)

**Clark, Martin and Mahowald** (P): Opus 5.5 is lower than Opus 5 on 19 of 21 difficulty measures (chat, code, essays), with non-overlapping 95% intervals on **8** of them. — [arXiv 2610.29162](https://arxiv.org/abs/2610.29162)

**The em dash depends on the setting** (all rows sourced above or in section 3)

| Setting | 4.5 | 4.6 | 4.7 | 4.8 | 5 | 5.5 | Human |
|---|---|---|---|---|---|---|---|
| Web article, "no markdown" (Graphite) | – | 0.20 | – | – | 2.93 | 0.015 | 3.13 |
| Essay, no instruction (Freeburg) | – | 9.09 | – | – | – | – | 3.23 |
| Essay, "no markdown" (Freeburg) | – | 0.19 | – | – | – | – | 3.23 |
| Technical blog (Arize) | – | – | – | – | 12.9 | 0.05 | – |
| Chat (Arena, S) | – | – | – | – | 15.2 | 0.8 | – |
| Chat and science answers (O) | – | – | 8.20 | – | – | 0.93 | – |
| Short fiction (O) | 11.09 | 13.18 | 11.34 | 11.27 | 8.86 | 1.32 | – |

### Inferences
- Graphite's low 4.6 value is probably an effect of its "no markdown" instruction. Freeburg's Opus 4.6 fell from 9.09 to 0.19 under a similar instruction, almost exactly Graphite's 0.20. Opus 5 kept dashes under that instruction (2.93); 4.6 did not.
- A missing em dash says nothing about Opus 5.5 or 5.6. In polished web prose, a rate far below 3 is itself unusual for humans, but many human genres also have none.
- Low sentence-length variation holds in every version (SD 6–8 against 17 for humans). Part of the human figure comes from messy web text, where lists and broken lines produce very long "sentences".
- **Corrections for the field guide:** (1) add the human em dash baseline; (2) "40% less verbose" is Box's figure; (3) only 8 of the 19 processing-load drops are clearly separated; (4) Freeburg's 9.1 for GPT-4.1 is under "no markdown", not under a ban on em dashes, where it kept 3.86; (5) cite Graphite directly instead of Progressive Robot; (6) add the 28% drop in negations.

### Gaps
- Graphite does not state effort or thinking settings.
- Graphite's human text predates 2023, so some "tells" may be changes in web writing since then.
- Arena's own post, sample size and full table of 12 measures were not found.

## 5. Distinctive words, phrases and constructions, with rates

### Takeaway
The best candidates for simple rules are phrases that many articles contain, not those with the highest ratios. "Rather than" appears in 50% of Opus 5.5 articles against 7% of human ones; "this matters" has the headline ratio but occurs about once in 18,000 words.

### Cited Findings

**5a. Share of articles containing the term** (V data; shares computed here from Graphite's article counts). — [5.5 vs human](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-bigrams.json), [5 vs human](https://graphite.io/articles/ai-tells/claude-opus-5-vs-human-bigrams.json) and the matching unigram, trigram and frame files

| Term | Opus 5 | Opus 5.5 | Human |
|---|---|---|---|
| rather than | 76% | 50% | 7.1% |
| matters | 52% | 45% | 3.2% |
| practical | 43% | 33% | 2.9% |
| genuinely | 37% | 5% | 0.7% |
| genuine | 32% | 11% | 1.0% |
| meaningful | 27% | 24% | 2.8% |
| straightforward | 25% | 7% | 1.6% |
| the result | 24% | 20% | 2.5% |
| rather than a | 24% | 9% | 0.6% |
| rarely | 24% | 14% | 1.7% |
| quietly | 21% | 8% | 0.6% |
| far more | 20% | 13% | 1.5% |
| the result is | 18% | 15% | 0.7% |
| a genuine | 16% | 4% | 0.2% |
| reflects | 15% | 18% | 1.6% |
| modest | 12% | 7% | 0.6% |
| for anyone | 11% | 11% | 1.4% |
| steady | 11% | 18% | 1.5% |
| that _ matters | 10% | – | 0.1% |
| the good _ is that | 8% | 11% | 0.7% |
| single most | 8% | – | 0.2% |
| together these | 6% | 11% | 0.2% |
| taken together | 5% | 4% | 0.1% |
| looking ahead | 5% | 7% | 0.2% |
| why _ matters | 4% | 8% | 0.1% |
| this matters | 4% | 5% | 0.04% |
| dependable | 4% | 7% | 0.3% |
| no single | 3% | 4% | 0.1% |
| often | – | 69% | 20.9% |
| a clear | – | 24% | 2.6% |
| often called | – | 11% | 0.2% |

A dash means the term is not in Graphite's published list for that model (below its ratio or article-count threshold, or cut from the list).

**5b. Rate by version** (V data, rate per 1,000 words). — [term rates](https://graphite.io/articles/ai-tells-opus-5-5-update/term-rates.json), [explorer index](https://graphite.io/articles/ai-tells-opus-5-5-update/explorer/index.json)

| Term | Human | 4 | 4.6 | 5 | 5.5 |
|---|---|---|---|---|---|
| rather than | 0.108 | 1.197 | 0.890 | 2.138 | 0.890 |
| matters | 0.052 | 0.223 | 0.458 | 0.794 | 0.691 |
| this matters | 0.0005 | 0.003 | 0.022 | 0.040 | 0.056 |
| why _ matters | 0.001 | 0.019 | 0.073 | 0.061 | 0.106 |
| that _ matters | 0.001 | 0.008 | 0.017 | 0.142 | 0.037 |
| genuinely | 0.009 | 0.084 | 0.187 | 0.617 | 0.066 |
| genuine | 0.015 | 0.278 | 0.291 | 0.448 | 0.135 |
| quietly | 0.008 | 0.014 | 0.073 | 0.271 | 0.094 |
| precisely | 0.010 | 0.032 | 0.044 | 0.183 | 0.026 |
| enormously | 0.001 | 0.004 | 0.041 | 0.126 | 0.010 |
| the single most | 0.002 | 0.005 | 0.036 | 0.083 | 0.009 |
| straightforward | 0.021 | 0.140 | 0.252 | 0.280 | 0.077 |
| not just | 0.076 | 0.419 | 0.539 | 0.191 | 0.169 |
| not merely | 0.002 | 0.025 | 0.027 | 0.043 | 0.006 |
| is not a _ it is | 0.0002 | 0.000 | 0.045 | 0.060 | 0.014 |
| the result is | 0.009 | 0.051 | 0.166 | 0.194 | 0.162 |
| taken together | 0.001 | 0.0002 | 0.018 | 0.053 | 0.041 |
| together these | 0.002 | 0.008 | 0.061 | 0.064 | 0.121 |
| looking ahead | 0.003 | 0.096 | 0.111 | 0.053 | 0.078 |
| the bottom line | 0.011 | 0.021 | 0.065 | 0.149 | 0.130 |
| dependable | 0.004 | 0.011 | 0.030 | 0.040 | 0.089 |
| steady | 0.022 | 0.067 | 0.084 | 0.132 | 0.247 |
| a clear | 0.037 | 0.103 | 0.237 | 0.179 | 0.327 |
| often called | 0.002 | 0.013 | 0.018 | 0.018 | 0.126 |
| this article explains | 0.0005 | 0.001 | 0.001 | 0.005 | 0.055 |
| often | 0.415 | 1.547 | 0.927 | 1.239 | 1.936 |
| crucial | 0.056 | 0.908 | 0.049 | 0.016 | 0.013 |
| comprehensive | 0.073 | 0.865 | 0.181 | 0.068 | 0.057 |
| additionally | 0.068 | 0.195 | 0.066 | 0.004 | 0.001 |
| however | 0.475 | 0.641 | 0.407 | 0.093 | 0.242 |
| it's | 1.754 | 0.765 | 0.001 | 0.950 | 0.506 |
| don't | 0.967 | 0.461 | 0.004 | 0.386 | 0.367 |

- Opus 4.6 wrote almost no contractions in this setting ("isn't" 0, "it's" 7 uses in the whole set), so its "it is" and "is not" rates are inflated. (V data) — [5 vs 4.6 unigrams](https://graphite.io/articles/ai-tells/claude-opus-5-vs-claude-opus-4-6-unigrams.json). In fiction it does contract (29 per 1,000 words, against 32 for Opus 5). (O, section 3a data)

**5c. Opus 5.5 lists, times the human rate** (V). — [words](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-unigrams.json), [two-word](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-bigrams.json), [three-word](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-trigrams.json), [frames](https://graphite.io/articles/ai-tells-opus-5-5-update/claude-opus-5-5-vs-human-frames.json)
- Words: dependable 23, clearer 14, matters 13, quietly 11, practical 11, steady 11, reflects 10, modest 10, strengthens 9.6, thoughtful 9.2, genuine 9.2, manageable 9, broader 8.9, smoother 8.3, builds 8, keeps 7.9, relying 7.7, meaningful 7.7, predictable 7.5, carries 7.5, rarely 7.3, genuinely 7.3, polished 7.2, signals 6.8, lets 6.3, lasting 6.2, gentle 5.8, reliable 5.8, rather 5.7.
- Two words: matters because 146, especially valuable 136, this matters 116, article explains 91, builds trust 83, guide explains 70, guide covers 67, often called 58, together these 56, that gap 46, taken together 42, reflects a 41, real difference 30, simple terms 29, signals that 26, simply means 26, comes next 25, well beyond 25, a practical 24, no single 24, looking ahead 24, built around 22, matters more 21, reminder that 17, not simply 15, path forward 14, shaped by 13.
- Three words, no human use at all: a clear message, helps to understand, just as importantly, rather than treating, taken together these, the takeaway is, this guide walks, this matters because, this matters for. High ratios: bringing it all 183, a practical guide 167, is especially valuable 152, in plain terms 146, reflects a broader 114, simple but powerful 111, many people assume 96, in plain language 95, it is tempting 88, matters so much 68, a meaningful difference 67, why this matters 57, goal is not 49, a real difference 45, in simple terms 43.
- Frames: this _ matters 268, the result is a _ that 130, is more than a _ it 98, why _ matters 92, as a _ rather than 27, whether you are _ a 25, is not a _ it 18, the _ is clear 18, more than _ it 14, the _ is simple 12, the good _ is that 12.

**5d. Opus 5 lists, times the human rate** (V). — [words](https://graphite.io/articles/ai-tells/claude-opus-5-vs-human-unigrams.json), [two-word](https://graphite.io/articles/ai-tells/claude-opus-5-vs-human-bigrams.json), [three-word](https://graphite.io/articles/ai-tells/claude-opus-5-vs-human-trigrams.json), [frames](https://graphite.io/articles/ai-tells/claude-opus-5-vs-human-frames.json)
- Words: enormously 87, genuinely 68, quietly 33, meaningfully 32, payoff 31, genuine 30, deliberately 30, deliberate 26, noticeably 21, modest 20, precisely 18, separates 17, considerably 17, measurable 16, remarkably 15, friction 15, reliably 14, rather 14, straightforward 13, rarely 13, guesswork 13, rhythm 12, deserves 10, earns 9.9, framing 9.7, nobody 7.2.
- Two words with no human use: as importantly, distinction matters, earns its, genuinely useful, matters enormously, which matters. High ratios: that combination 292, stops being 249, is genuinely 225, that distinction 163, is straightforward 136, what separates 76, reads as 73, turns a 59, the honest 56, less like 54, takeaway is 51, is precisely 48, the payoff 42, single most 33, not merely 30, trade off 24, an afterthought 23, non negotiable 21.
- Three words with no human use: earns its place, exactly the kind, is not merely, its own sake, the honest answer, the most consequential, the practical takeaway, trade off is, what separates a, what turns a. High ratios: rather than merely 160, that is precisely 131, matters as much 123, is precisely why 99, actually looks like 94, matters more than 93.
- Frames: is a _ rather than a (no human use), the practical _ is (no human use), is not a _ it is 364, that _ is what 135, that _ matters 109, less like a _ and more like 105, there is no _ no 44, no _ no _ and no 18.

**5e. Chat phrases, Opus 5 → 5.5, uses in 1,000 answers** (V): in short 9 → 100, for example 22 → 116, began to 22 → 74, at first 14 → 43, for a long moment 19 → 42, tips 18 → 58, mainly 24 → 75, summary 60 → 157, paused 9 → 35, stared 22 → 62. Falling: genuinely −83%, matters enormously −82%, enormously −65%, meaningfully −46%, "the honest answer" to 0. — [Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)

**5f. Hand-marked Opus 5 constructions in technical blog posts** (V, verbatim): "That distinction matters", "One detail matters", "Two refinements matter", "The part worth internalising", "worth taking seriously", "deserves a moment", "That's the whole point", "the honest framing", "is doing real work in that sentence", "Three terms do most of the work", "earns its keep", "Here's the part that surprises people", "Here is the thing nobody mentions", "Read that again", "The trap is defaults", "The catch is architectural", "One detail bites everyone", "That's not failure. That's satiety", "The demo works. That's the problem.", "the single biggest obstacle", "the highest-leverage decision", "The uncomfortable part", "The practical takeaway". — [hand flags in the repo](https://github.com/jimbobbennett/claude-compare)
- The repo's fixed phrase list caught only 9 of 153 hand-marked spans. "Load-bearing" appears 3 times in 53,000 Opus 5 words and never in Opus 5.5. — [Arize](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/)
- Its patterns are ready to reuse, for example `\bthe honest (?:answer|version|framing|summary|take)\b`, `\bdoing (?:a lot of|real|most of the) (?:heavy )?(?:work|lifting)\b`, `\bthe (?:\w+ )?(?:trap|catch|gotcha) is\b`, `\bworth (?:internali[sz]ing|knowing|naming|taking seriously|explaining)\b`. — [claudisms.py](https://github.com/jimbobbennett/claude-compare)

**5g. Human markers in the same corpus** (V): "we all know", "we're going to", "you can't", "did you know", "pretty", "sort of", "he said", "years ago", "my favorite", "mom", "last year", "love to", "excited to". — [Graphite](https://graphite.io/research/ai-tells)

**5h. Which tells rose, fell, appeared or vanished**

| Step | Rose or appeared | Fell or vanished | Evidence |
|---|---|---|---|
| 4 → 4.6, articles | here is (0.006 → 0.232), whether you are, not just, worth, that _ matters, taken together, straightforward | crucial, comprehensive, additionally, ensures, underscores, specific; contractions almost gone | [Graphite term data](https://graphite.io/articles/ai-tells-opus-5-5-update/term-rates.json) |
| 4.5 → 4.6, fiction | em dash, "Not X." fragments, negate-then-assert pairs, "eleven" | ellipsis, -ly adverbs, "something" | O, section 3a |
| 4.6 → 4.7, fiction | semicolon (0.09 → 0.65), triads | small em dash drop; intervals overlap | O, section 3a |
| 4.7 → 4.8, fiction | slop score up in short stories | spelled-out numbers, triads (small) | O and [EQ-Bench](https://eqbench.com/creative_writing.html) |
| 4.6 → 5, articles | genuinely, quietly, precisely, enormously, single most, rather than (doubled), "less like a _ and more like", exact numbers and timeframes, em dash, contractions back | additionally, vital, massive, ensures, game changer, testament to, "is not just", however | [5 vs 4.6](https://graphite.io/articles/ai-tells/claude-opus-5-vs-claude-opus-4-6-bigrams.json) |
| 4.8 → 5, fiction | spelled-out numbers (4.9 → 11.5), "eleven", triads, long sentences | "almost", "seemed", "flicker"; slop score halved | O, section 3a |
| 5 → 5.5, all genres | "this matters", in short, for example, often called, can help, "this article explains", steady, dependable, thoughtful, summaries, bullets, numbered lists, bold lead-ins, hedges | em dash, semicolon, genuinely, precisely, enormously, the honest answer, the single most, "no _ no _ no", mannered metaphor, negations, sentence-length variation | sections 4 and 5 |
| 5.5 → 5.6 | unknown | answer length (V), em dash to 0 (S) | section 2 |

- Present at 4 times the human rate or more in 4.6, 5 **and** 5.5 (V data, own filter): rather than, matters, practical, meaningful, the result is, far more, a clear, reflects, builds, broader, consistently, genuine, signals, carries, the bottom line, the good news is that, together these, built on, built around, tied to, no single, reminder that, looking ahead, comes next, manageable, modest, quietly. — [explorer data](https://graphite.io/articles/ai-tells-opus-5-5-update/explorer/index.json)

### Inferences
- The persistent list is the safest base for a lexicon, since version-specific words (genuinely, dependable) come and go within months.
- The highest-ratio phrases are precise but rare: "this matters" occurs in 5% of Opus 5.5 articles, and most listed three-word phrases in 1–3%. They miss most texts if used alone.
- "This guide explains" and "this article explains" are probably produced by Graphite's search-audience prompt. Do not expect them in other genres.
- "Rather than" is an old Claude habit, not an Opus 5 habit: Opus 4 already used it at 11 times the human rate.

### Gaps
- No lexicon data for 4.5, 4.7, 4.8 or 5.6 in expository prose, other than the 4.7 column in section 3c.
- A dash in table 5a does not mean the term is at the human rate; it may still be over-used.
- "Load-bearing", "worth knowing" and "earns its place" are not in Graphite's explorer, so no per-version rate exists there.

## 6. Effect of effort level, thinking and system prompt on style

### Takeaway
Effort changes the measured style of Opus 5.5 only slightly. Prompt wording changes it far more: a "no markdown" line cut Opus 4.6's em dashes by 98%.

### Cited Findings
- Opus 5.5 on 32 story prompts × 3, system prompt "You are Claude." — [eqbench-cw-claude, Nov 2026](https://github.com/mrdivax/eqbench-cw-claude)

| Opus 5.5 effort | Slop score (P) | Mean length, characters (P) | Em dash (O) | Mean sentence (O) | Sentence CV (O) | Triad (O) | "genuine/honest" (O) |
|---|---|---|---|---|---|---|---|
| medium | 10.68 | 6,090 | 1.58 | 8.63 | 0.825 | 2.41 | 0.36 |
| high | 9.68 | 5,994 | 1.40 | 8.47 | 0.802 | 2.16 | 0.28 |
| xhigh | 9.34 | 5,790 | 0.72 | 8.24 | 0.794 | 2.23 | 0.28 |

- Fable 5.1 at xhigh in the same set: slop 7.58 (P), em dash 9.10 (O).
- Anthropic: on Opus 5, effort "controls how much the model thinks rather than how much it says"; lowering it does not shorten answers. (V) — [Opus 5 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5), [best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Fable 5.2: effort has little effect on reply length. (V) — [Fable 5.2 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- Haiku 5.5: Pangram found no difference in detection between medium and high effort (p = 0.73). (V) — [Pangram](https://www.pangram.com/blog/can-pangram-detect-claude-haiku-5-5)
- Opus 4.6 em dashes: 9.09 by default, 0.19 with "no markdown", 0.00 when em dashes are banned as well. GPT-4.1 under the same three conditions: 11.51, 8.20, 3.86. (P) — [Freeburg](https://arxiv.org/abs/2603.27006)
- Fable 5.1: "Please remove all mannered prose." is Anthropic's suggested one-line fix. (V) — [guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1)

### Inferences
- The falling dash rate from medium to xhigh is only suggestive. A few stories hold most of the dashes, and no significance test was run.
- Any threshold for em dashes needs the prompt type recorded with the sample.

### Gaps
- No study was found that varies effort for expository prose, or that compares thinking on and off for one Opus version.
- No measurement of claude.ai output with its system prompt against raw API output was found.
- The 4.7 vs 5.5 comparison in section 3c mixes a version change with a thinking change.

**Could not open:** system card PDFs (assets.claude.com); aiwiz.uk, dev.to, alphasignal.ai, bleepingcomputer.com, arena.ai; Graphite's raw data on Google Drive; full Hugging Face files (us.aws.cdn.hf.co). Graphite's Gemini 4 Argon data files returned 404.
