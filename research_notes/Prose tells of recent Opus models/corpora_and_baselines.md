# Corpora with Claude Opus 4.5+ text, human baselines, and how to pair them

Checked 2026-12-30. "Card" means the Hugging Face dataset card or repository README was read directly. Parquet and LFS files could not be opened from here, so row-level claims about those datasets rest on their cards. Items marked **own count** were computed for these notes from a public repository.

## 1. Which datasets hold Opus >= 4.5 outputs?

### Takeaway

Several do, but no public set pairs Opus >= 4.5 with human *technical documentation*. The best three are Graphite (10,000 paired web articles; Opus 4.6, 5, 5.5), slop-detect-dataset-v6 (paired by `doc_id`; Opus 5.5; includes arXiv, Stack Overflow, HN, Medium) and the load-bearing corpus (725k GitHub PR descriptions, of which about 1,200 name an Opus 4.5 to 5.6 model as author).

### Cited Findings

**Table A. Corpora with released Opus >= 4.5 text**

| Corpus | Opus versions (as stated) | Genre | Size | Human side | Prompt / system prompt recorded | Licence | Released |
|---|---|---|---|---|---|---|---|
| [Graphite AI Tells](https://graphite.io/research/ai-tells), [5.5 update](https://graphite.io/five-percent/research/ai-tells-opus-5-5-update) | Opus 4, 4.6, 5; update adds 5.5 | Web articles | 10,000 per model; 9,984 topics aligned (9,974 with 5.5) | **Paired**: Common Crawl articles from before 30 Nov 2022 | Both printed on the page | None stated on the page; data on Google Drive, not opened | 16 Sep and 1 Oct 2026 |
| [slop-detect-dataset-v6](https://huggingface.co/datasets/VoightKampffLabs/slop-detect-dataset-v6) | Opus 5.5 | arXiv abstracts, Stack Overflow, HN, Medium, news, reviews, fiction and others | 824,643 texts from 169,016 human docs; Anthropic (3 models) 101,294 rows; "large frontier models wrote a few thousand each"; median about 150 words | **Paired** by `doc_id`; human docs 2017 to 2023 with a `year` column | Method described, no prompt column | CC BY 4.0 for AI text; human text keeps source terms | 17 Nov 2026 |
| [load-bearing](https://github.com/louisabraham/load-bearing) | 4.5, 4.6, 4.7, 4.8, 5, 5.5, 5.6, when the PR body says so | GitHub PR descriptions | 724,846 bodies, 1 Jan 2025 to 29 Dec 2026 (own count) | Same feed, mixed and unlabelled; no pre-2022 data | No | MIT on the repo; PR text belongs to its authors | Updated daily |
| [slop-index](https://github.com/hgaddipati1118/slop-index), [HF mirror](https://huggingface.co/datasets/hgaddipati/slop-index) | Opus 4.8 confirmed in the raw file (`anthropic/claude-opus-4-8`) | Email, Slack, social, short essays | Repo: 19,928 outputs, 18 models, 112 tasks. HF: 64,636 outputs, 58 models | Not paired; derived human statistics only | Both, per row | HF: CC BY 4.0 | Sep 2026; HF updated 3 Dec 2026 |
| [SlopBench (essay revisions)](https://huggingface.co/datasets/sulee1/SlopBench) | Opus 4.8 | **Expository essays for a general audience** | 50 questions, 2 writers; initial drafts plus 16 rewrite rounds | None | Yes | CC BY 4.0 | Dec 2026 ([paper](https://arxiv.org/abs/2612.40127)) |
| [ai-intelligibility sample](https://github.com/thomashikaru/ai-intelligibility) | Opus 5 and 5.5, 30 texts each (own count) | Chat, coding replies, essays | 270 texts from 9 models, bundled in the package | Not paired; reference profiles for StackExchange, OpenSubtitles, Wikipedia | Yes (`prompt` field) | MIT on the repo | Oct 2026 |
| [eqbench-cw-claude](https://github.com/mrdivax/eqbench-cw-claude) | Opus 5.5 at medium, high, xhigh effort | Fiction | 288 Opus stories (96 per effort level) | None | Prompt per row; system prompt `You are Claude.` | Data CC BY 4.0 | Nov 2026 |
| [dolci-instruct-sft-opus4.7](https://huggingface.co/datasets/asparius/dolci-instruct-sft-opus4.7), [-opus5.5](https://huggingface.co/datasets/asparius/dolci-instruct-sft-opus5.5) | `claude-opus-4-7` (thinking off); `claude-opus-5-5` | Chat, science, coding, maths and others | 10,000 and 9,961 answers to the same prompts | None | Prompt per row | ODC-BY (4.7); "other" (5.5) | Nov 2026 (5.5) |
| [ai-detector-benchmark-2026-09](https://huggingface.co/datasets/wasitaigeneratedcom/ai-detector-benchmark-2026-09) | Opus 5.5 | News, docs, essays, reviews | 2,572 texts, 1,595 with text; Opus count not stated | Same genres, not paired; at most 800 words | No prompt column listed | Per row; own AI text CC BY 4.0 | 25 Sep 2026 |
| [TextSight benchmark](https://huggingface.co/datasets/textsightai/ai-text-detection-benchmark-2026) | Opus 5 (12 texts) | Encyclopedic, biomedical | 644 human, 56 AI | Genre-matched | Prompt | CC BY-SA 4.0 | 30 Sep 2026 |
| [slop-bench (websites)](https://huggingface.co/datasets/dailydotdev/slop-bench) | Opus 5.5 and **5.6** | Generated website copy, including a docs home page | 2,600 sites | None | Yes | CC BY 4.0 | Dec 2026 |
| [agent-arena-10k](https://huggingface.co/datasets/lmarena-ai/agent-arena-10k) | Opus 5.5 (High) | Agent sessions; Markdown and Word files written | 10,000 sessions, 32 models, 312 to 313 each | None | User prompt | Prompts CC BY 4.0; "outputs are governed by the terms of use of the respective model providers" | 17 Dec 2026 |
| [dataclaw-peteromallet](https://huggingface.co/datasets/peteromallet/dataclaw-peteromallet) | `claude-opus-4-6` (270 sessions), `claude-opus-4-5-20251101` (256) | Claude Code sessions, one user | 549 sessions | None | User turns | MIT tag | 24 Feb 2026 |

**Table B. Opus >= 4.5 was used, but the text is not released (or no release was found)**

| Study | Opus versions | Design | What is public |
|---|---|---|---|
| [llm-writing-tells](https://github.com/mnemosyne-research-labs/llm-writing-tells) | 5.5 (effort `low`) | 800 human HN replies and Stack Exchange answers (2019 to 29 Nov 2022), same prompt to 7 models | Per-text tell counts, prompts, code (Apache 2.0). OpenAI and Claude reply text withheld, because provider terms bar training on it |
| [claude-compare](https://github.com/jimbobbennett/claude-compare) | 5, 5.5 | 20 topics x 5 blog genres (incl. technical explainer, tutorial intro) x 2 | Briefs, prompts, 153 hand flags, summaries. The 80 posts are not committed. No LICENSE file |
| [Clark et al., 2610.29162](https://arxiv.org/abs/2610.29162) | 5, 5.5 | 10 chat seeds, 5 coding repos, 70 essays per model | Collection harness ([ai-intelligibility-collect](https://github.com/thomashikaru/ai-intelligibility-collect), MIT) and the 270-text sample in Table A |
| [Zamaraeva et al., 2610.10092](https://arxiv.org/abs/2610.10092) | 5.5 | NLP papers generated from title and abstract | Release of generated papers not confirmed |
| [Freeburg, 2603.27006](https://arxiv.org/abs/2603.27006) | 4.6 | 10 everyday-topic essays per condition | Not confirmed |
| [Desai et al., 2611.26216](https://arxiv.org/abs/2611.26216) | 5.5 (71 to 74 texts) | Stories, news, op-eds from 25 briefs each | Not confirmed |
| [Deslopper, 2612.41139](https://arxiv.org/abs/2612.41139) | Nine Claude versions on academic passages | 17,571 LLM texts pooled from 43 datasets | Not confirmed |
| [avoid-ai-writing PR 659](https://github.com/conorbronsdon/avoid-ai-writing/pull/659) | 5.5, 5.6 among eight Claude models | 23,936 responses, six registers, prompts from GitHub, PyPI, npm and others | Draft, on hold; text kept out of the repo |

**Checked and ruled out (no Opus >= 4.5)**

- [HAP-E-2](https://huggingface.co/datasets/browndw/human-ai-parallel-corpus-2) (MIT, Jan 2026) is the direct HAP-E successor: same human chunks and prompt, 8,290 texts per model. Its only recent Claude is `claude-haiku-4-5-20251001`. The card ships human chunk 1 "to facilitate the querying of other/new LLMs", so an Opus arm can be added.
- [SurfacePrint](https://huggingface.co/datasets/yuntian-group/surfaceprint): 334,976 rows, paired by prompt; newest Claude is [`claude-sonnet-4-6`](https://github.com/yuntian-group/surfaceprint/blob/main/docs/data.md).
- [SnapJudge](https://arxiv.org/abs/2610.21062) regenerates missing paragraphs of 2019 to 2021 arXiv papers. Its Claude is Sonnet 5; [CC BY-NC-SA](https://huggingface.co/datasets/Benson555/SnapJudge).
- [PAN 2026](https://ceur-ws.org/Vol-4283/paper386.pdf) names GPT-5.4, GPT-5.5, GPT-4o and Llama 3.3 as generators; no Claude found in that paper.
- [StoryScope](https://huggingface.co/datasets/jjrussell10/storyscope) (Sonnet 4.6), [ai-model-accent-corpus](https://huggingface.co/datasets/firatmihci/ai-model-accent-corpus) (Sonnet 4.5, Haiku 4.5), [slop-score](https://github.com/sam-paech/slop-score) (Sonnet 4 and 4.5).
- [dropslop always-human](https://huggingface.co/datasets/dropslop/ai-tells-always-human) uses [Sonnet 5.5, not Opus](https://huggingface.co/datasets/dropslop/ai-tells-always-human/blob/main/METHODOLOGY.md), and publishes counts only.
- KeremTT/OPUS-5.5-DATABASE on Hugging Face contains no Claude output despite its name.

**Distillation sets.** [Crownelius/Opus-4.5-WritingStyle-1000x](https://huggingface.co/datasets/Crownelius/Opus-4.5-WritingStyle-1000x) (Apache 2.0, no method on the card), [TeichAI/claude-4.5-opus-high-reasoning-250x](https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x) (no licence) and [claude-opus-4.6-4.7-reasoning-8.7k](https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k) (Apache 2.0) exist. They have no human side and mostly hold reasoning traces.

### Inferences

- Tells are a property of the model *version*. Any corpus labelled only "Claude" is unusable for this purpose. slop-index's pilot reached the same view: findings are ["model-VERSION properties, not lab properties"](https://github.com/hgaddipati1118/slop-index).
- The slop-index GitHub release implies about 1,100 Opus 4.8 texts (19,928 / 18), of which about a quarter are essays.
- Opus 5.6 is almost uncovered. The only releases found are generated web pages (slop-bench) and 42 PR descriptions (load-bearing, own count).

### Gaps

- Graphite's Google Drive folders ([first study](https://drive.google.com/drive/folders/1PbJ1gwWenC45soCK5z5Df8v646hxHu1_), [5.5 update](https://drive.google.com/drive/folders/1GBwbAm0T0qM1K9H54mSCCMadfpE87936)) were not opened, so format, columns and any licence file are unknown.
- Exact Opus 5.5 row counts in slop-detect-v6, and whether the 58-model slop-index mirror adds Opus 5 or later, need the parquet files.
- No public arena text dump with Opus >= 4.5 chat replies was found other than agent-arena-10k.
- `ministere-culture/comparia-fr-arena`, `matybohacek/slop` and `geopti/github-repos-8star-readmes` are gated.

## 2. Which contain technical or expository prose? What is known about AI-written READMEs, PRs and commits?

### Takeaway

For linter calibration use Graphite first, then slop-detect-v6 filtered to `arxiv`, `se`, `hn` and `medium`, then attributed PR bodies from load-bearing as a real-world check. No study found measures the prose style of Claude-written READMEs or docs against human ones.

### Cited Findings

**Shortlist for expository and technical prose**

| Rank | Corpus | Use | Main weakness |
|---|---|---|---|
| 1 | [Graphite](https://graphite.io/research/ai-tells) | Paired AUC per rule, Opus 4.6 vs 5 vs 5.5 | Web and SEO articles; plain text forced; licence unknown |
| 2 | [slop-detect-v6](https://huggingface.co/datasets/VoightKampffLabs/slop-detect-dataset-v6), `kind=mirror`, Opus 5.5, `year` <= 2021 | Paired, near our genre | Short (median about 150 words); LinkedIn and Gutenberg rows carry placeholder years |
| 3 | [load-bearing](https://github.com/louisabraham/load-bearing), attributed bodies | Real developer prose, all versions from 4.5 to 5.6 | Unpaired; people may have edited the text |
| 4 | [SlopBench essays](https://huggingface.co/datasets/sulee1/SlopBench), initial drafts only | Clean Opus 4.8 exposition | 50 topics; no human side |
| 5 | [slop-index](https://huggingface.co/datasets/hgaddipati/slop-index), essay tasks | Opus 4.8, several samples per task | 27 essay tasks, only 3 of them how-to posts |
| 6 | [llm-writing-tells counts](https://github.com/mnemosyne-research-labs/llm-writing-tells) | Checking rates for Opus 5.5 | Counts only |

**Attributed PR descriptions (own count, load-bearing at commit 200f2c1).** A body counts as attributed when one Claude version appears in an authorship phrase such as "Co-Authored-By", "Generated with" or "Assisted-by". Code blocks, tables, comments and the attribution line were removed. Rates below use bodies of at least 50 words; intervals are 95% bootstraps over PRs.

| Named author | Attributed bodies | Em dashes per 1,000 words | "rather than" per 1,000 words |
|---|---|---|---|
| Opus 4.5 | 47 | 2.33 (0 to 5.39) | 0.41 (0 to 1.08) |
| Opus 4.6 | 163 | 10.12 (7.55 to 12.53) | 0.08 (0 to 0.20) |
| Opus 4.7 | 131 | 12.50 (10.39 to 14.39) | 0.31 (0.10 to 0.57) |
| Opus 4.8 | 256 | 11.07 (9.51 to 12.65) | 0.45 (0.26 to 0.64) |
| Opus 5 | 226 | 9.13 (7.87 to 10.33) | **2.86** (2.44 to 3.25) |
| Opus 5.5 | 357 | **0.72** (0.35 to 1.25) | 0.25 (0.16 to 0.33) |
| Opus 5.6 | 42 | 0.35 (0 to 0.96) | 0 (0 to 0) |
| No AI mentioned, Jan to Mar 2025 | 36,543 | 0.05 (0.04 to 0.07) | 0.09 (0.08 to 0.09) |

**Check by the coordinator (author-level bootstrap, `scripts/pr_rates_by_author.py`, same commit and cleaning).** The rates reproduce, and resampling authors instead of PRs leaves the intervals nearly unchanged: em dashes 11.07 (9.18 to 13.09) for Opus 4.8, 9.13 (7.61 to 10.40) for Opus 5, 0.72 (0.33 to 1.23) for Opus 5.5; "rather than" 2.86 (2.42 to 3.27) for Opus 5 against 0.45 (0.23 to 0.68) for Opus 4.8 and 0.25 (0.16 to 0.35) for Opus 5.5. No author supplies more than 9% of a version's PRs. "Rather than" appears in PRs of 52% of Opus 5 authors and at most 9% of authors for any other version. Bodies of at least 50 words: 35 (4.5), 127 (4.6), 120 (4.7), 223 (4.8), 220 (5), 335 (5.5), 40 (5.6).

- The repository samples ten five-minute windows a day through GitHub's search API and excludes four bots; its [README](https://github.com/louisabraham/load-bearing) says the median description is 65 words and that one writing cluster grew from 0.7% to 39% of the corpus between early 2025 and mid-2026.
- [AIDev](https://huggingface.co/datasets/hao-li/AIDev) lists 7,685,281 agent PRs, 1,567,100 of them from Claude Code, up to 31 Mar 2026, with titles and bodies. It has **no model-version column**. Card tag is CC BY 4.0, but each source repository keeps its own licence.
- Studies on AIDev look at volume, review and accuracy, not style: [documentation PRs](https://arxiv.org/abs/2601.20171) (1,997 PRs) and [message-code mismatch](https://arxiv.org/abs/2601.04886), where high-mismatch PRs were accepted 28.3% of the time against 80.0%.
- **Setup changes the answer.** For Opus 5, [claude-compare](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/) measured 12.9 em dashes per 1,000 words in blog posts, while [Graphite](https://graphite.io/research/ai-tells) found "about the human rate" in articles where the prompt demanded plain text without Markdown. [Freeburg](https://arxiv.org/abs/2603.27006) saw Opus 4.6 fall from 9.09 to 0.19 when told to avoid Markdown.
- All three sources that compare them agree that Opus 5.5 nearly dropped the em dash: 12.9 to 0.05 in [claude-compare](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/), 99% less in [Graphite](https://graphite.io/five-percent/research/ai-tells-opus-5-5-update), 9.13 to 0.72 in the PR table above.

### Inferences

- A rule set tuned on Opus 5 will be partly wrong for 5.5 and 5.6. Rules need a per-version result, and "Opus >= 4.5" should not be pooled.
- **The dropped `animate-inanimate` rule deserves a second look.** HAP-E gave it AUC 0.50, but [Clark et al.](https://arxiv.org/abs/2610.29162) report that most frontier models overuse inanimate subjects with animate verbs, relative to both paraphrases and human essays. Two cautions apply. Their count depends on a trained classifier to accept each candidate, so a plain word list may not reproduce it. Their human comparison for this feature covers only student essays. They also find little effect in Llama models, which fits a null result on HAP-E.
- PR bodies that name a version are a self-selected group, and the 2025 "no AI mentioned" group is not verified human text.

### Gaps

- No paired set of READMEs, design docs or reference docs with Opus >= 4.5 was found.
- Whether AIDev bodies name model versions often enough to be useful was not tested; the main file is about 6.7 GB.

## 3. Which human corpora are pre-late-2022, openly licensed and near our genre?

### Takeaway

The current sources (PEPs, KEPs, Go proposals, Rust RFCs) are the right core and their licences are clean. Add Swift Evolution, OpenTelemetry OTEPs, EIPs and vendor docs at a pre-2022 commit. No newer technical corpus with verified human authorship was found.

### Cited Findings

| Source | Licence (file checked) | Dating |
|---|---|---|
| Python PEPs | Mostly public domain; [Common Pile](https://huggingface.co/datasets/common-pile/python_enhancement_proposals) ships 656 and omits 5 under the Open Publication License | Git history |
| Kubernetes KEPs | [Apache 2.0](https://github.com/kubernetes/enhancements) | Git history |
| Go proposals | [BSD-style](https://raw.githubusercontent.com/golang/proposal/master/LICENSE) | Git history |
| Rust RFCs | [Apache 2.0 or MIT, "in the process of being licensed"; only some parts so far](https://raw.githubusercontent.com/rust-lang/rfcs/master/README.md) | RFC start date, git |
| Swift Evolution | [Apache 2.0](https://github.com/swiftlang/swift-evolution) | Git history |
| OpenTelemetry OTEPs | [Apache 2.0](https://github.com/open-telemetry/oteps) | Git history |
| Ethereum EIPs | [CC0](https://github.com/ethereum/EIPs) | `created` header, git |
| Kubernetes website | [CC BY 4.0](https://raw.githubusercontent.com/kubernetes/website/main/LICENSE) | Git history |
| Azure docs | [CC BY 4.0](https://raw.githubusercontent.com/MicrosoftDocs/azure-docs/main/LICENSE) | Git history |
| MDN | [CC BY-SA 2.5 for prose](https://raw.githubusercontent.com/mdn/content/main/LICENSE.md) | Git history |
| Stack Exchange | [CC BY-SA](https://huggingface.co/datasets/common-pile/stackexchange) | Post date |
| FineWeb (for blogs) | [ODC-BY, plus Common Crawl terms](https://huggingface.co/datasets/HuggingFaceFW/fineweb) | `date` is the crawl date, so a 2021 crawl proves the text existed then |
| PERSUADE 2.0 essays | Student essays; used by [Clark et al.](https://arxiv.org/abs/2610.29162) | Before 2022 |

- Avoid non-commercial sources for anything shipped: [WildAI-monthly](https://huggingface.co/datasets/pangram/WildAI-monthly) is CC BY-NC-SA 4.0. It is still useful for checking, with 5,000 random English web pages per month from January 2021 and no detector used to select them.
- [dropslop always-human](https://huggingface.co/datasets/dropslop/ai-tells-always-human) gives per-text counts for 87,201 English texts proven to exist before 30 Nov 2022, in 16 genres, including company blogs and Wikipedia. Humans average 0.88 em dashes per 1,000 words with genres weighted equally and 0.61 pooled ([method](https://huggingface.co/datasets/dropslop/ai-tells-always-human/blob/main/METHODOLOGY.md)).
- slop-index forbids [post-2022 frequency tables such as wordfreq](https://github.com/hgaddipati1118/slop-index) as contaminated, and uses only text from before October 2022.
- Dropslop also warns that ["a proven date is not proof of a human author"](https://huggingface.co/datasets/dropslop/ai-tells-always-human/blob/main/METHODOLOGY.md).

### Inferences

- Pin every human document to a commit or crawl before 30 Nov 2022, not to its creation date. RFCs and docs are edited for years.
- Calibrate per source. Genre spread among humans is large: published human essays ran from 0.33 to 17.12 em dashes per 1,000 words in [Freeburg](https://arxiv.org/abs/2603.27006).

### Gaps

- `reactjs/rfcs`, `NixOS/rfcs` and `vuejs/rfcs` had no licence file at the paths tried. Leave them out or read them for statistics only.
- READMEs need a per-repository licence check. No clean pre-2022 README set was confirmed.

## 4. How do careful papers build paired data, and what goes wrong?

### Takeaway

Use fragment briefs drawn from pre-2022 documents, with matched type and length and no human prose in the prompt, which avoids the style priming in HAP-E's continuation prompt. Keep era, topic wording, format and memorisation as separate, named controls.

### Cited Findings

| Design | Example | Confound | Control seen |
|---|---|---|---|
| Continuation | [HAP-E](https://arxiv.org/abs/2410.16107): 500 human words, then "in the same style, tone, and diction" | Primes human style, so tells are understated; verbatim copying | Refusals filtered. [llm-writing-tells](https://github.com/mnemosyne-research-labs/llm-writing-tells) withheld 38 replies repeating 12 or more consecutive human words, mostly from its continuation arm |
| Summary, then regenerate | [Graphite](https://graphite.io/research/ai-tells): GPT-4.1 summary, human word count as target; [slop-detect-v6](https://huggingface.co/datasets/VoightKampffLabs/slop-detect-dataset-v6): two-line summary and keywords | Summary wording leaks another model's style; one fixed prompt | Off-topic rows dropped by embedding |
| Same prompt as the human | [llm-writing-tells](https://github.com/mnemosyne-research-labs/llm-writing-tells): original question plus "about {n_words} words long" | Works only for replies | One-to-one prompt clusters; prompt-level bootstrap |
| Title or title and abstract | [2610.10092](https://arxiv.org/abs/2610.10092) | Content invented, length differs | Rates per 1,000 words; two human eras |
| Assignment only | [Clark et al.](https://arxiv.org/abs/2610.29162), [dropslop essays](https://huggingface.co/datasets/dropslop/ai-tells-student-essays) | Topic words look like tells; student writers are not experts | Bootstrap within prompt |
| Fragment brief | [claude-compare](https://github.com/jimbobbennett/claude-compare): research notes in fragments, hash-locked | Brief written by Claude | Same brief to each model; served model checked |
| Missing paragraph | [SnapJudge](https://arxiv.org/abs/2610.21062): whole paper minus one passage | Strong style priming | Pre-2022 papers never revised later |
| Polish or rewrite | `rewrite` rows in [slop-detect-v6](https://huggingface.co/datasets/VoightKampffLabs/slop-detect-dataset-v6) | Measures editing, not writing | Kept as a separate kind |
| Round-trip translation | [Clark et al.](https://arxiv.org/abs/2610.29162): English to Japanese and back | Translator adds its own style | Second pivot and second translator. Separates wording from content without human text |

- **Genre mismatch inflates results.** [TextSight](https://huggingface.co/datasets/textsightai/ai-text-detection-benchmark-2026) saw AUC drop from 0.9985 to 0.6711 once genres were matched.
- **Era is a confound.** Graphite states that ["changes in writing style since 2022 may be misidentified as AI tells"](https://graphite.io/research/ai-tells). In [2610.10092](https://arxiv.org/abs/2610.10092), Claude used "rather than" more than ACL 2019 papers but not more than arXiv 2026 papers.
- **Length.** [Deslopper](https://arxiv.org/abs/2612.41139) regresses features on log word count before comparing.
- **Effort level matters.** Opus 5.5's slop score fell from 10.68 at medium to 9.34 at xhigh in [eqbench-cw-claude](https://github.com/mrdivax/eqbench-cw-claude).
- **Check the served model.** claude-compare reports that an SDK [served Opus 5 when Opus 5.5 was requested](https://github.com/jimbobbennett/claude-compare).

### Inferences

**Recommended recipe**

1. **Sample humans.** Take 150 or more documents or self-contained sections per register, 600 to 1,500 prose words each. Registers: design proposals, reference or how-to docs, READMEs, technical blogs. Pin to a commit before 30 Nov 2022. Cap at 3 per author and 10 per project.
2. **Write briefs.** Have a non-Claude model extract facts as bullet fragments (claims, constraints, names, numbers, section list). Reject a brief that shares 6 or more consecutive words with the source. Hand-check 30.
3. **Prompt plainly.** State document type, audience, target words and brief. Give no style advice. Leave format free, because a plain-text demand changes the em dash rate.
4. **Generate.** Use `claude-opus-4-8`, `-5`, `-5-5` and `-5-6` through the Messages API, one sample per brief, default effort, no system prompt. Store model requested, model served, effort, date, prompt, stop reason and usage.
5. **Add three side arms on 50 briefs each.** (a) Claude Code as the harness, since that is where linted text comes from. (b) xhigh effort. (c) Topics from after the training cutoff, to test memorisation of famous RFCs and PEPs.
6. **Clean both sides with the same code.** Strip code, tables, headings, links and front matter. Drop outputs that share 12 or more consecutive words with the original, refusals, and lengths outside 0.6 to 1.6 times the human length.
7. **Count per document** with the linter itself, not a separate script.
8. **Split by brief before looking:** 25% exploratory for tuning, 75% held out.
9. **Report per rule, per register and per model:** rate ratio with a bootstrap over briefs, AUC, and share of human documents flagged. Set thresholds from human documents only.
10. **Handle era.** Pre-2022 humans are right for false positives. Label any rule whose rate also rose in 2025 to 2026 writing as "era or AI".

**Cheaper first step.** Run the existing rules on HAP-E-2's human chunks plus a new Opus arm on the same prompt. This gives a direct comparison with the old AUCs. It keeps HAP-E's style priming, so treat a pass as strong evidence and a fail as weak evidence.

### Gaps

- No paper was found that compares these pairing designs head to head on the same model and the same tells.
- The cut-offs in steps 1, 2 and 6 (caps, 6 words, 0.6 to 1.6) are judgement calls, not sourced. The 12-word limit follows llm-writing-tells.

## 5. What sample sizes and lengths give stable rates per 1,000 words?

### Takeaway

Plan for at least 300 pairs of about 1,000 words per model, which is enough for rules firing around 0.3 times per 1,000 words or more. Below 0.1 per 1,000 words, report presence only or pool several rules.

### Cited Findings

- [llm-writing-tells](https://github.com/mnemosyne-research-labs/llm-writing-tells) simulated power for 300 prompts per register, a rate ratio of 2 and alpha 0.005. Power was 0.99 to 1.00 for tells at 0.7 or more per 1,000 human words, but 0.00 to 0.04 for most tells present in only 0.5% to 5% of human texts (texts of 40 to 400 words).
- The same project uses Poisson GEE with a log-words offset clustered by prompt, 2,000 bootstrap resamples of prompts, and a corrected ratio when a tell has fewer than 5 human hits.
- [Clark et al.](https://arxiv.org/abs/2610.29162) resample whole conversations, and essays within prompt. [Dropslop](https://huggingface.co/datasets/dropslop/ai-tells-always-human/blob/main/METHODOLOGY.md) resamples by website or author.
- Graphite requires a phrase to appear in at least [500, 250 or 100 articles](https://graphite.io/research/ai-tells) for one-, two- and three-word phrases before calling it a tell.
- Biber's classic work is cited for ten texts per register, but secondary sources disagree on whether samples should be [1,000](http://www.jbe-platform.com/content/journals/10.1075/ts.00014.pri) or [2,000 words](https://www.lancaster.ac.uk/fass/projects/corpus/ZJU/xCBLS/chapters/A02.pdf). They agree that rare features need more.

### Inferences

**Own calculation**, assuming 1,000-word documents and between-document variation with a squared coefficient of variation of 1 (a simulation matched the formula to within 0.01):

| Human rate per 1,000 words | Documents for a 95% interval of +/-20% | Documents per side to detect a 2x ratio (80% power, alpha 0.05) | Same, alpha 0.005 |
|---|---|---|---|
| 0.1 | 1,057 | 278 (more if documents vary more: 343) | 471 |
| 0.3 | 417 | 115 (180) | 194 |
| 1 | 193 | 58 (123) | 97 |
| 3 | 129 | 41 (107) | 70 |

- Figures in brackets use a squared coefficient of variation of 3. Past about 3 hits per document, longer documents hardly help; more documents do.
- **AUC noise.** With no true effect, the 95% range around 0.50 is +/-0.08 at 100 per side, +/-0.046 at 300 and +/-0.025 at 1,000. Do not drop or keep a rule on an AUC between 0.45 and 0.55 with fewer than 300 pairs.
- **Percentile thresholds.** An estimated 95th percentile really lies between the 91st and 99th with 100 documents, and between the 92.5th and 97.5th with 300. Do not set a 99th percentile threshold from fewer than 1,000 documents.
- One hit in a 500-word document already reads as 2 per 1,000. Keep a minimum hit count beside every rate threshold.

### Gaps

- The variation actually present in the project's own human sources was not measured. It decides which column applies and is quick to compute.
- Biber's 1993 tables were not opened.

## 6. What licence terms matter for shipping derived statistics in an MIT tool?

### Takeaway

Shipping thresholds, rates and a short hand-written word list looks low-risk. Do not ship corpus text, and do not copy frequency tables from share-alike or non-commercial sources (a reading of the terms, not legal advice).

### Cited Findings

- Anthropic's [Commercial Terms](https://www.anthropic.com/legal/commercial-terms) say the customer "owns its Outputs". Section D.4 bars using the service "to build a competing product or service, including to train competing AI models".
- Anthropic's [help article](https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model) (16 Mar 2026) allows training models that do not compete, and names "specialized classifiers" and "content categorization systems".
- Precedents for releasing statistics without text: slop-index ships derived human baselines under [MIT](https://github.com/hgaddipati1118/slop-index) and leaves raw corpora under their own terms; [llm-writing-tells](https://github.com/mnemosyne-research-labs/llm-writing-tells) and [dropslop](https://huggingface.co/datasets/dropslop/ai-tells-always-human) release per-text counts and hashes.
- agent-arena-10k says model outputs are [governed by each provider's terms](https://huggingface.co/datasets/lmarena-ai/agent-arena-10k), whatever the dataset tag says.

### Inferences

- A rule-based linter with thresholds is not a competing model. Generating our own Opus text under our own account is cleaner than reusing distillation sets of unclear origin.
- The project's existing decision to ship `overrep` empty, because wordfreq data is CC BY-SA 4.0, fits this reading. A word list built from our own counts over permissively licensed text avoids the problem.
- Ship a manifest with URL, commit, licence and SHA-256 per human document, so others can rebuild the statistics.
- Numbers from claude-compare may be cited, but its briefs and annotations should not be copied: the repository has no licence.

### Gaps

- Creative Commons' own guidance on data mining could not be opened, so whether share-alike reaches aggregate statistics is not settled here.
- Not opened: creativecommons.org, zenodo.org, downloads.webis.de, deslopper.github.io, mnemosyneresearch.com, www.nature.com, datasets-server.huggingface.co and Hugging Face's LFS host. Google Drive was not tried.
