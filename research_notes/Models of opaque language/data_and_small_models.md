# Training data for "what does this phrase mean?" and small models for a Rust linter

How to read the evidence labels:

- **[read]**: read at the source (model card, API answer, repository file, paper text).
- **[measured]**: measured for these notes on 2027-01-02 by reading part of the named dataset or timing a model on this machine. Scripts were throwaway; the patterns used are given in the text.
- **[summariser]**: read through a page-summarising tool, not word for word.
- **[estimate]**: calculated from the above, with the calculation shown.

Nothing was trained. No single file above 20 MB was downloaded; large parquet files were sampled with HTTP range requests (about 0.8 GB read in total).

## Stack Exchange comments: which datasets hold comments with post ids and post text?

### Takeaway
`HuggingFaceTB/stackexchange_2025_md` is the one to use. It holds 31.0M question threads from 179 sites, with 125.7M comments nested under the exact question or answer they belong to, in parquet that can be read column by column over HTTP. About 20 to 25 of every 10,000 comments quote a phrase that is literally present in the post and ask what it means, so the whole network should yield roughly 240,000 to 290,000 (post, phrase) pairs, of which about three quarters are usable.

### Cited Findings

**The main dataset**
- Layout: one folder per site, each with `train-*.parquet`. Row fields include `Id`, `Title`, `Body`, `Tags`, `ContentLicense`, `Comments` (list of `Id`, `PostId`, `Score`, `Text`, `ContentLicense`, `CreationDate`) and `Answers` (list with `Body`, `ParentId` and its own `Comments` list). Also a `ThreadText` column with the whole thread rendered as text. [read] — [dataset card](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md/raw/main/README.md)
- Size: 391 files, 126.55 GB, 179 sites, 31,001,481 questions. [read] — [file list](https://huggingface.co/api/datasets/HuggingFaceTB/stackexchange_2025_md/tree/main?recursive=true)
- Comments, counted exactly from the parquet footers: 66,610,403 on questions and 59,053,403 on answers, 125.66M in total. The comment text columns are only 13.65 GB compressed; question and answer bodies are 43.9 GB; the rest is mostly the duplicate `ThreadText`. Row groups are about 1,000 threads. [measured] — [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md)
- Comments per site [measured] — [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md):

| Site | Threads | Comments | Comment text, MB | Bodies, MB |
|---|---|---|---|---|
| stackoverflow.com | 22,734,909 | 87,973,608 | 9,094 | 31,859 |
| math | 1,495,326 | 6,621,061 | 679 | 1,645 |
| superuser | 462,298 | 1,786,354 | 206 | 536 |
| askubuntu | 376,078 | 1,485,625 | 158 | 436 |
| electronics | 199,575 | 1,284,228 | 167 | 312 |
| tex | 248,677 | 1,228,026 | 132 | 407 |
| serverfault | 300,800 | 1,018,675 | 117 | 403 |
| unix | 221,718 | 963,491 | 109 | 314 |
| english | 124,819 | 884,329 | 113 | 176 |
| stats | 186,771 | 806,829 | 116 | 283 |
| softwareengineering | 61,241 | 504,868 | 73 | 161 |
| academia | 42,110 | 341,887 | 51 | 91 |
| dba | 96,907 | 328,398 | 40 | 159 |
| codereview | 71,761 | 328,134 | 42 | 285 |
| cs | 44,874 | 187,106 | 24 | 61 |
| ux | 32,330 | 162,148 | 22 | 61 |

- Missing: `security.stackexchange.com` and `meta.stackexchange.com` are not among the 179 folders. [measured] — [file list](https://huggingface.co/api/datasets/HuggingFaceTB/stackexchange_2025_md/tree/main?recursive=true)
- Licence: the card has no licence field. Each post and comment carries its own `ContentLicense`. In the devops site, the comments split into 2,937 CC BY-SA 4.0 and 2,141 CC BY-SA 3.0 among question comments. [measured] — [devops file](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md/tree/main/devops.stackexchange.com)

**Yield of "what do you mean by X?"** [measured] on random row groups of the [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md). Pattern: `what (exactly) do/did you mean by|with|when`, `what does … mean`, `what is meant by`, `what … mean by`. "Located" means the quoted (or bare) phrase after the pattern occurs in the post the comment hangs on.

| Site | Comments read | Pattern, per 10,000 | Located in post, per 10,000 |
|---|---|---|---|
| stackoverflow | 47,079 | 48.9 | 21.5 |
| softwareengineering | 100,829 | 50.1 | 22.2 |
| unix | 33,889 | 45.1 | 18.9 |
| serverfault | 26,684 | 36.7 | 18.0 |
| dba | 26,139 | 51.3 | 21.4 |
| ux | 37,730 | 51.9 | 24.9 |
| academia | 47,891 | 45.7 | 21.1 |
| codereview | 26,215 | 48.1 | 19.1 |
| english | 42,355 | 37.1 | 14.2 |
| stats | 35,944 | 145.5 | 61.2 |
| cs | 29,977 | 178.5 | 91.4 |

- A second, stricter Stack Overflow run (quoted phrases only, pronouns such as "this" dropped, question comments only) gave 24.8 per 10,000 with a standard error of 1.8 over 30 shards (63,913 comments, 157 hits). A repeat with other shards gave 28.9 (standard error 3.3). [measured] — [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md)
- Length of the quoted phrase in that run: 27% one word, 18% two, 16% three, 12% four, 6% five, 20% six or more. [measured] — [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md)
- Precision by hand: of 45 random located hits from Stack Overflow, about 35 really ask what the quoted phrase means. The misses are mostly statements ("I don't know what you mean by…" followed by another code identifier) and linked question titles. About 7 of the 35 good ones quote a bug-report phrase ("did not work", "page just hangs", "not working"), a kind of vagueness that is rarer in documentation. One reader judged this, once. [measured] — [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md)
- Examples of good hits: "What do you mean by 'dictionary item'?", "what do you mean by 'more complex model layer'", "What does 'editable format' mean?", "Could you clarify … what you mean by 'half of your production applications use right now'?" [measured] — [same dataset](https://huggingface.co/datasets/HuggingFaceTB/stackexchange_2025_md)

**Other Stack Exchange copies**

| Dataset | What it holds | Size | Licence as stated |
|---|---|---|---|
| [flymin/stackexchange_20260331](https://huggingface.co/datasets/flymin/stackexchange_20260331) | Raw community dump to 2026-03-31, one `.7z` per site, 365 files; newest data | 98.45 GB | `LICENSE.txt` in the repository, not read |
| [flymin/stackexchange](https://huggingface.co/datasets/flymin/stackexchange) | Earlier raw dump; has `stackoverflow.com-Comments.7z` as its own file | 100.07 GB; comments file 7.0 GB | none in metadata |
| [flax-sentence-embeddings/stackexchange_xml](https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_xml) | Official dump of 2021-06-07; `stackoverflow.com-Comments.7z` 5.05 GB | 78.45 GB | "Attribution-ShareAlike 4.0 International" on the card |
| [common-pile/stackexchange](https://huggingface.co/datasets/common-pile/stackexchange) | Question, its comments, answers and their comments merged into one plain-text document; 33,415,400 documents. Comment-to-post links are lost | 39.19 GB | per document in `metadata.license` |
| [raj2708/stackexchange-all](https://huggingface.co/datasets/raj2708/stackexchange-all) | March 2026 question-answer pairs; the documented record format has no comments | 130.9 GB | cc-by-sa-4.0 |
| [mikex86/stackoverflow-posts](https://huggingface.co/datasets/mikex86/stackoverflow-posts) | Stack Overflow posts only | 34.06 GB | `other` |

**Ready-made clarification-question sets**
- Rao and Daumé (2018) covers three sites (askubuntu, unix, superuser). The repository only links to Google Drive. [read] — [README](https://raw.githubusercontent.com/raosudha89/ranking_clarification_questions/master/README.md)
- ClarQ has "~2M examples distributed across 173 domains of stackexchange", selected by a bootstrapped classifier. [read] — [abstract](https://arxiv.org/abs/2006.05986). Its fields are `id`, `context`, `cquestion`, `answer`; the original files are on Google Drive, and the README shows a by-nc badge next to the words "Creative Commons Attribution 4.0", so the licence is contradictory. [read] — [README](https://raw.githubusercontent.com/vaibhav4595/ClarQ/master/README.md)
- A copy of ClarQ on the Hub, [DeepPavlov/clarq](https://huggingface.co/datasets/DeepPavlov/clarq), has 1,871,293 training and 208,007 test rows, 1.38 GB, split into `corpus`, `queries` and `qrels`. No licence is stated. [read]
- None of these three marks the phrase the question is about.

### Inferences
- [estimate] Stack Overflow: 87.97M comments × 21.5 to 24.8 per 10,000 ≈ 189,000 to 218,000 located pairs. Other English sites: about 34M comments × 15 to 20 per 10,000 ≈ 50,000 to 70,000. Total about 240,000 to 290,000 before cleaning, and about 190,000 to 225,000 at 78% precision.
- A practical first cut is the technical sites without Stack Overflow (superuser, askubuntu, unix, serverfault, stats, dba, softwareengineering, cs, ux, codereview, gis, tex, electronics, devops): about 10.6M comments, about 4.9 GB of comment and body columns, and roughly 20,000 located pairs. That is enough for a first model and can be streamed in minutes.
- Ready-made sets (ClarQ, Rao and Daumé) are worse than mining the comments directly: most of their questions ask for missing facts ("which version?"), not for the meaning of a phrase, and none give the span.
- The labels are positive-only. Other phrases in the same post were not declared clear; nobody asked. Train with that in mind (see the recipe section).
- Stack Exchange posts are questions by people with a problem, not documentation. Answers are closer to explanatory prose, and 47% of comments hang on answers, so prefer answer comments when genre matters.

### Gaps
- Whether the share-alike licence of the text reaches a model trained on it is a legal question and was not researched.
- The precision figure rests on 45 cases and one reader.

## Reddit, Hacker News, mailing lists, Wikipedia, peer reviews, code review: what has marked spans?

### Takeaway
Wikipedia's `{{clarify}}` family is the only large source where the mark sits in the text itself: about 45,000 to 50,000 tags, recoverable from the raw wikitext column of `HuggingFaceFW/finewiki`. Peer reviews and code review comments on documentation files are closest to the target genre but small after filtering. Hacker News works like Stack Exchange at about a fifth of the yield.

### Cited Findings

**Wikipedia inline templates**
- `HuggingFaceFW/finewiki` has a `wikitext` field, "original wikitext when available", from August 2025 snapshots; English is 6,614,655 pages; licence CC BY-SA 4.0 and GFDL. [read] — [dataset card](https://huggingface.co/datasets/HuggingFaceFW/finewiki/raw/main/README.md). The English part is 15 parquet files, and the wikitext column is 23.98 GB compressed. [measured] — [dataset](https://huggingface.co/datasets/HuggingFaceFW/finewiki/tree/main/data/enwiki)
- In 6,000 random English pages (all had wikitext): 41 `{{clarify}}`, 3 `{{clarify span}}`, 2 `{{clarification needed}}`, 3 `{{vague}}`, 3 `{{quantify}}`, 3 `{{explain}}`, 3 `{{example needed}}`, 2 `{{technical}}`, 1 `{{confusing}}`, and a few others, 67 in total. 17 of the 67 had a `reason=`, only 5 marked the exact text. No `{{jargon inline}}`, `{{definition needed}}` or `{{specify}}` occurred in the sample. [measured] — [dataset](https://huggingface.co/datasets/HuggingFaceFW/finewiki)
- The template page says it is used on approximately 45,000 pages, that the tag goes immediately after the unclear material, and that the `text=` parameter wraps the unclear passage. [summariser] — [Template:Clarify](https://en.wikipedia.org/wiki/Template:Clarify)
- The category page was read as "approximately 6,073 total", which conflicts with 45,000. [summariser] — [category](https://en.wikipedia.org/wiki/Category:All_Wikipedia_articles_needing_clarification). The random sample above fits the larger number (46 tags in 6,000 pages × 6.61M pages ≈ 50,000).
- What the tags look like: "provide better support for joints,{{vague}}", "300{{clarify|reason=300 what? Meters?}}", "often {{clarify span|relate archaeology to the Bible,}}". Many concern facts, dates and quantities, not wording. [measured] — [dataset](https://huggingface.co/datasets/HuggingFaceFW/finewiki)
- Talk pages: [lflage/wiki-talks](https://huggingface.co/datasets/lflage/wiki-talks), 180 files, 122.24 GB, one JSONL per language from the 2024-06-01 `pages-meta-current` dumps, tagged MIT. Not sampled. [read]

**Hacker News**
- [open-index/hacker-news](https://huggingface.co/datasets/open-index/hacker-news): 51,088,893 items from 2006-10 to 2027-01, 12.4 GB, one parquet per month, with `id`, `parent`, `text`; licence odc-by. [read]
- One month (May 2011, 80,789 comments): 145 ask "what do you mean by" or similar (17.9 per 10,000), 54 with a quoted phrase, 34 with the phrase found in the parent comment (4.2 per 10,000). [measured] — [dataset](https://huggingface.co/datasets/open-index/hacker-news)

**Reddit and mailing lists**
- [fddemarco/pushshift-reddit-comments](https://huggingface.co/datasets/fddemarco/pushshift-reddit-comments) has `body`, `link_id`, `subreddit`, `id`; no `parent_id` field and no licence are listed. [read] Without the parent comment the phrase cannot be located, so it is a poor fit.
- [dwablimol/r-mailing-lists-raw](https://huggingface.co/datasets/dwablimol/r-mailing-lists-raw): R mailing lists, R-help alone 421,096 messages, 0.76 GB, no licence stated. [read] Quoted replies ("> text") would give the source sentence. Not sampled.

**Peer reviews**
- [creativityschapiro/openreview_raw](https://huggingface.co/datasets/creativityschapiro/openreview_raw): 626,430 notes (186,462 official reviews) on 49,023 papers, with the abstract but not the paper text; 0.90 GB; odc-by. [read]
- In 97,660 notes (31,872 of them reviews), a pattern for "unclear / not clear what … means", "what do the authors mean", "what is meant by", "never explained / undefined" matched 3,657 times in reviews, 1,522 of these with a quoted string nearby. Only 247 quoted strings across all notes occur in the abstract. [measured] — [dataset](https://huggingface.co/datasets/creativityschapiro/openreview_raw)
- Examples: "it is not immediately clear what is meant by (triplet) constraints (which is one of the central terms in the whole work)", "What do you mean by 'align'.", "what exactly do the authors mean by 'linear change'?" Many others concern mathematical symbols. [measured] — [dataset](https://huggingface.co/datasets/creativityschapiro/openreview_raw)
- Paper text to join: [ulab-ai/ResearchArcade-openreview-paragraphs](https://huggingface.co/datasets/ulab-ai/ResearchArcade-openreview-paragraphs) (1M to 10M rows, no licence tag) with [the matching reviews](https://huggingface.co/datasets/ulab-ai/ResearchArcade-openreview-reviews) (823,170 rows, 1.33 GB). [read] The join was not tested.

**Code review comments with text**
- [Zenodo-ML/AgenticReviewers-…-23774223](https://huggingface.co/datasets/Zenodo-ML/AgenticReviewers-Agentic-Code-Review-Interactions-Wild-23774223): 4,346,595 pull request review comments with `body`, `diff_hunk`, `path`, `line`, `is_bot`, `in_reply_to_id`; 1.85 GB; cc-by-4.0. [read]
- In 364,425 of these, 237,273 (65%) are human, and 14,006 of the human ones (5.9%) are on `.md`, `.mdx`, `.rst`, `.adoc` or `.txt` files. On those, 26 per 10,000 match the "what do you mean by" pattern and 116 per 10,000 match a wider one (unclear, confusing, vague, ambiguous). On code files the strict rate is 12 per 10,000. [measured] — [dataset](https://huggingface.co/datasets/Zenodo-ML/AgenticReviewers-Agentic-Code-Review-Interactions-Wild-23774223)
- Examples on documentation files: "What does the term 'main input side' mean?", "what does 'eye to eye' mean here?", "Unclear what this means. What is demo purpose?", "can you qualify what you mean by 'access' to the repo?" [measured] — [dataset](https://huggingface.co/datasets/Zenodo-ML/AgenticReviewers-Agentic-Code-Review-Interactions-Wild-23774223)
- [Suzhen/SWE-Review-Chat](https://huggingface.co/datasets/Suzhen/SWE-Review-Chat): 1M pull request conversations from 207 projects, with inline comments, file path, diff context and reviewer type; 1.83 GB; apache-2.0. [read] Not sampled.
- [open-index/open-github-issues](https://huggingface.co/datasets/open-index/open-github-issues): full issue and review threads of a few large repositories (rust-lang/rust alone 1,241,954 comments); 2.56 GB; odc-by. [read]
- [open-index/open-github](https://huggingface.co/datasets/open-index/open-github) mirrors GitHub Archive as parquet (52.7 GB, odc-by), but its review comment files start in 2015 and number 224 days, so it does not replace data.gharchive.org for recent years. [read, file list]

**Small sets with human-marked spans**
- INQUISITIVE: readers highlighted a span in news articles and asked a question about it. The TSV has `Sentence`, `Span`, `Question` and positions. [read] — [repository](https://raw.githubusercontent.com/wjko2/INQUISITIVE/master/README.md). It has 19,816 rows, of which 496 ask for meaning ("What does 'to task' mean?", "what does scratchy mean here?"). [measured] — [questions.txt, 4.8 MB](https://raw.githubusercontent.com/wjko2/INQUISITIVE/master/questions.txt). The README states no licence and says the full articles are copyrighted.
- CLAIRE (SemEval-2022 Task 7): wikiHow sentences with a phrase inserted by a later editor to make something implicit explicit; 6,014 implicit references, 1,929 fused heads, 5,759 noun compounds and 1,855 metonymies were extracted. [read] — [paper](https://aclanthology.org/2022.lrec-1.354.pdf). Licence CC BY-NC-SA 3.0. [read] — [README](https://raw.githubusercontent.com/acidAnn/claire/main/README.md)
- MedReadMe: 4,520 medical sentences with complex-span annotation, including "Google-Easy" and "Google-Hard" jargon. [read] — [abstract](https://arxiv.org/abs/2405.02144)
- Personalized jargon: over 10,000 term-familiarity judgements by 11 computer science researchers on terms from 100 abstracts; familiarity "vary widely across annotators". [read] — [abstract](https://arxiv.org/abs/2311.09481)
- Google Docs-like review comments: only [citruschao/revision_comment_intent2](https://huggingface.co/datasets/citruschao/revision_comment_intent2) turned up (under 1 MB, no card, no licence). [read]

### Inferences
- [estimate] Hacker News: about 45M comments × 4.2 per 10,000 ≈ 19,000 located pairs; technical but conversational.
- [estimate] AgenticReviewers: 4.35M × 65% × 5.9% ≈ 167,000 human comments on documentation files, so about 440 strict and 1,900 wider matches. Few, but the best genre match found. Better as a second test set than as training data.
- [estimate] Reviews: about 215,000 reviews × 4.8% ≈ 10,000 quoted "unclear" phrases, useful only after joining the paper text.
- Wikipedia tags give the end of the unclear phrase, not its start. They suit a sentence-level label ("an editor found something here unclear") better than a span label, except for the few percent with marked text.
- There is no large ready-made dataset of technical prose with reader-marked opaque spans. It has to be mined, and Stack Exchange comments are the volume source.

### Gaps
- Overleaf or Google Docs comment corpora: none found.
- Yield on Reddit, mailing lists, talk pages and SWE-Review-Chat was not measured.
- The licence of MedReadMe and of the personalized jargon data was not checked.

## Small encoders and small causal models: sizes, licences, scores, speed

### Takeaway
Ettin-17M (MIT, 17.0 MB in int8, 7,999-token context) is the best starting point: on this machine it reads about 16,000 to 22,000 tokens per second on one thread, and published span-tagging models built on it exist. Ettin-32M costs about three times the compute for a modest gain. DeBERTa-v3 tags tokens better than the ModernBERT family at base size, but its int8 files are 87 to 162 MB because of a 128,100-word vocabulary.

### Cited Findings

**Encoders** (sizes from the Hugging Face API, [read]; each name links to the repository)

| Model | Parameters | int8 ONNX | Full-size file | Layers × width | Max tokens | Licence |
|---|---|---|---|---|---|---|
| [jhu-clsp/ettin-encoder-17m](https://huggingface.co/jhu-clsp/ettin-encoder-17m) | 16.8M | 17.0 MB (in the repository) | 67.7 MB | 7 × 256 | 7,999 | MIT |
| [jhu-clsp/ettin-encoder-32m](https://huggingface.co/jhu-clsp/ettin-encoder-32m) | 31.9M | 36.7 MB ([onnx-community](https://huggingface.co/onnx-community/ettin-encoder-32m-ONNX)) | 128.3 MB | 10 × 384 | 7,999 | MIT |
| [jhu-clsp/ettin-encoder-68m](https://huggingface.co/jhu-clsp/ettin-encoder-68m) | 68M | none found | 273.9 MB | 19 × 512 | 7,999 | MIT |
| [answerdotai/ModernBERT-base](https://huggingface.co/answerdotai/ModernBERT-base) | 149.7M | 151.1 MB | 598.6 MB | 22 × 768 | 8,192 | Apache-2.0 |
| [ibm-granite/granite-embedding-small-english-r2](https://huggingface.co/ibm-granite/granite-embedding-small-english-r2) | 47.7M | not listed there | 95.3 MB | 12 × 384 | 8,192 | Apache-2.0 |
| [microsoft/deberta-v3-xsmall](https://huggingface.co/microsoft/deberta-v3-xsmall) | not listed | 87.2 to 90.4 MB (size of a [fine-tuned version](https://huggingface.co/Xenova/nli-deberta-v3-xsmall)) | 241.5 MB | 12 × 384 | 512 | MIT |
| [microsoft/deberta-v3-small](https://huggingface.co/microsoft/deberta-v3-small) | not listed | 161.7 MB ([onnx-community](https://huggingface.co/onnx-community/deberta-v3-small)) | 286.1 MB | 6 × 768 | 512 | MIT |
| [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | 22.7M | 23.0 MB | 90.9 MB | 6 × 384 | 512 | Apache-2.0 |
| [microsoft/MiniLM-L12-H384-uncased](https://huggingface.co/microsoft/MiniLM-L12-H384-uncased) | 33M | none | 133.5 MB | 12 × 384 | 512 | MIT |
| [TaylorAI/bge-micro-v2](https://huggingface.co/TaylorAI/bge-micro-v2) | 17.4M | 17.4 MB | 34.8 MB | 3 × 384 | 512 | MIT |
| [google/bert_uncased_L-2_H-128_A-2](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2) (tiny) | 4.4M | none | 17.7 MB | 2 × 128 | 512 | Apache-2.0 |
| [google/bert_uncased_L-4_H-256_A-4](https://huggingface.co/google/bert_uncased_L-4_H-256_A-4) (mini) | 11M | none | 45.1 MB | 4 × 256 | 512 | Apache-2.0 |
| [google/bert_uncased_L-4_H-512_A-8](https://huggingface.co/google/bert_uncased_L-4_H-512_A-8) (small) | 29M | none | 116.3 MB | 4 × 512 | 512 | Apache-2.0 |
| [google/electra-small-discriminator](https://huggingface.co/google/electra-small-discriminator) | 13.5M | none | 54.2 MB | 12 × 256 | 512 | Apache-2.0 |
| [distilbert-base-uncased](https://huggingface.co/distilbert/distilbert-base-uncased) | 67.0M | not listed | 268.0 MB | 6 × 768 | 512 | Apache-2.0 |
| [NeuML/bert-hash-nano](https://huggingface.co/NeuML/bert-hash-nano) | 0.95M | none | 3.8 MB | 2 × 128 | 512 | Apache-2.0 |

(Counts without an API figure, such as BERT-mini, BERT-small, ELECTRA-small and MiniLM-L12, are file size divided by 4 bytes.)

**Static embeddings** [read]
- [potion-base-8M](https://huggingface.co/minishlab/potion-base-8M): 7.56M parameters, 30.2 MB, MIT. [potion-base-2M](https://huggingface.co/minishlab/potion-base-2M): 7.6 MB. [potion-base-32M](https://huggingface.co/minishlab/potion-base-32M): 129.2 MB. [potion-code-16M-v2](https://huggingface.co/minishlab/potion-code-16M-v2): 32.5 MB.
- [blink-8M](https://huggingface.co/minishlab/blink-8M) (November 2026, MIT, 30.7 MB) "fully supersedes" potion-base-8M according to its card, though the same card shows it 2.53 points lower on classification (67.88 against 70.41).

**Small causal models for surprisal** [read]

| Model | Parameters | Size | Context | Licence |
|---|---|---|---|---|
| [jhu-clsp/ettin-decoder-17m](https://huggingface.co/jhu-clsp/ettin-decoder-17m) | 17M | 67.7 MB full size | 7,999 | MIT |
| [jhu-clsp/ettin-decoder-32m](https://huggingface.co/jhu-clsp/ettin-decoder-32m) | 32M | 128.3 MB full size | 7,999 | MIT |
| [EleutherAI/pythia-14m](https://huggingface.co/EleutherAI/pythia-14m) | 14.1M | 28.1 MB fp16 | 2,048 | Apache-2.0 |
| [EleutherAI/pythia-31m](https://huggingface.co/EleutherAI/pythia-31m) | 30.5M | 61.0 MB fp16 | 2,048 | Apache-2.0 |
| [PleIAs/Monad](https://huggingface.co/PleIAs/Monad) | 56.7M | 113.4 MB fp16 | 2,048 | Apache-2.0 |
| [HuggingFaceTB/SmolLM2-135M](https://huggingface.co/HuggingFaceTB/SmolLM2-135M) | 134.5M | 144.8 MB Q8, 101.0 MB Q4_K_M ([GGUF](https://huggingface.co/ggml-org/SmolLM2-135M-GGUF)) | 8,192 | Apache-2.0 |
| [Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) | 751.6M | 1,503 MB fp16 | 40,960 | Apache-2.0 |

**Scores**
- GLUE average: BERT-mini 76.4, TinyBERT 77.0, Ettin-17M 79.2; BERT-small 79.0, Ettin-32M 83.5, MiniLM-L12 84.6; DistilBERT 81.5, Ettin-68M 87.2; ModernBERT-base 88.4, Ettin-150M 88.9. [read] — [Ettin paper, tables 3 and 7](https://arxiv.org/pdf/2507.11412)
- On CoLA (is this sentence acceptable?) the tiny models differ most: TinyBERT 22.4, BERT-mini 33.9, Ettin-17M 43.9, Ettin-32M 57.4, MiniLM-L12 59.1. [read] — [same, table 7](https://arxiv.org/pdf/2507.11412)
- Token classification with tiny Ettin models, 50+ personal-data types: 94.21 F1 (17M), 95.73 (32M), 96.27 (68M), on synthetic data. [read] — [article](https://huggingface.co/blog/kalyan-ks/tiny-pii-entity-detection-models). A third party re-scoring the 32M model on 32 linguistic types by exact span got 81.88. [read] — [model card](https://huggingface.co/rulesentry-io/ettin-32m-nemotron-pii-onnx)
- Token classification for unsupported claims (RAGTruth): Ettin-17M 68.52 F1, ModernBERT-base 76.07, ModernBERT-large 79.22. [read] — [TinyLettuce-17M card](https://huggingface.co/KRLabsOrg/tinylettuce-ettin-17m-en)
- At base size the ModernBERT family is weak at entity tagging. Average over materials-science sets: ModernBERT 74.28, NeoBERT 76.56, RoBERTa 80.37, DeBERTaV3 81.48. The authors pass on an explanation from the mmBERT paper: the tokenizer omits prefix spaces. [read] — [ManufactuBERT, LREC 2026](https://aclanthology.org/2026.lrec-1.827.pdf). Vehicle specifications: DeBERTa-v3-base 0.901, RoBERTa-base 0.895, ModernBERT-base 0.829 micro-F1. [read] — [AutoSpecNER](https://arxiv.org/pdf/2606.24387)

**CPU speed**
- Published, Intel Core i7-13700K, PyTorch fp32, query-document pairs per second: Ettin-17M 267.4, MiniLM-L6 143.9, Ettin-32M 92.5, MiniLM-L12 75.9, Ettin-68M 31.2, 150M models about 14. [read] — [Ettin reranker article](https://huggingface.co/blog/ettin-reranker)
- On this machine (4-core Xeon 2.3 GHz with AVX-512 VNNI and AMX flags), ONNX Runtime 1.29, int8, one thread, [measured]:

| Tokens per window | [Ettin-17M int8](https://huggingface.co/jhu-clsp/ettin-encoder-17m) | [bge-micro-v2 int8](https://huggingface.co/TaylorAI/bge-micro-v2) |
|---|---|---|
| 64 | 2.4 ms | 2.6 ms |
| 128 | 5.7 to 6.2 ms | 5.6 ms |
| 256 | 15 to 16 ms | 13.2 ms |
| 512 | 49 to 57 ms | 38.6 ms |

- Other work was running at the same time (load average 12 to 14 on 4 cores), so these are pessimistic, and the 4-thread runs were slower than 1 thread. Thread scaling could not be judged.

### Inferences
- [estimate] A 2,000-word document is roughly 2,700 tokens, about 0.17 s on one busy thread with Ettin-17M int8 in windows of 256. Around 10,000 tokens stay under a second. Short windows are cheaper per token than long ones.
- For span labels with an Ettin or ModernBERT tokenizer, add the prefix space and align labels by character offsets; otherwise the known tagging weakness is likely to appear.
- Ettin-17M has only 3.9M parameters outside its 50,368 × 256 embedding table, and Ettin-32M 12.5M. That ratio, not the headline size, sets training and inference cost.
- Surprisal from the 17M Ettin decoder would reuse the encoder's tokenizer and runtime. SmolLM2-135M would add 100 MB or more to the download.

### Gaps
- No published named-entity scores were found for DeBERTa-v3-small or xsmall against Ettin-17M or 32M on the same data. The comparisons above are at base size.
- No surprisal quality comparison between these tiny causal models was looked for here.

## Running the model from Rust

### Takeaway
RTen is the best fit: pure Rust, reads the int8 ONNX file directly, and a stripped test program was 5.1 MB. It ran Ettin-17M as fast as ONNX Runtime at 512 tokens, 1.2 to 1.7 times slower at 256 and 2.2 to 2.5 times slower at 128. Candle gives the smallest program (2.6 MB) but runs full-size weights only for this model family. `ort` is fastest but brings a C++ library of about 30 MB.

### Cited Findings

| Crate | Latest version | Licence | Language | int8 | Notes |
|---|---|---|---|---|---|
| [rten](https://crates.io/crates/rten) | 0.28.0, 2026-11-08 | MIT OR Apache-2.0 | Rust only | yes | "End-to-end Rust. This project and all of its required dependencies are written in Rust"; f32 and int8 weights; AVX2, AVX-512, Neon, WebAssembly; CPU only ([README](https://raw.githubusercontent.com/robertknight/rten/main/README.md)) |
| [ort](https://crates.io/crates/ort) | 2.0.0-rc.15, 2026-10-19 | MIT OR Apache-2.0 | wraps C++ | yes | Still a release candidate. Static linking works with a self-built ONNX Runtime via `ORT_LIB_PATH`; a `load-dynamic` feature exists ([linking guide](https://raw.githubusercontent.com/pykeio/ort/main/docs/content/setup/linking.mdx)). Can use tract or candle underneath, marked experimental ([backends](https://raw.githubusercontent.com/pykeio/ort/main/docs/content/backends/index.mdx)) |
| [candle-core](https://crates.io/crates/candle-core) | 0.11.1, 2026-10-31 | MIT OR Apache-2.0 | Rust | GGUF quantization for some models | Has [modernbert.rs](https://raw.githubusercontent.com/huggingface/candle/main/candle-transformers/src/models/modernbert.rs) (base model, masked LM, sequence classification; no token-classification struct) and [debertav2.rs](https://raw.githubusercontent.com/huggingface/candle/main/candle-transformers/src/models/debertav2.rs) with a named-entity model. The quantized variants in the [model list](https://raw.githubusercontent.com/huggingface/candle/main/candle-transformers/src/models/mod.rs) that matched the search are Llama and T5, none BERT-like |
| [tract-onnx](https://crates.io/crates/tract-onnx) | 0.22.7, 2026-12-18 | MIT OR Apache-2.0 | Rust | yes | Used in production at Sonos; the internal crates "are not stable surface", use the `tract` crate ([README](https://raw.githubusercontent.com/sonos/tract/main/README.md)) |
| [burn](https://crates.io/crates/burn) | 0.23.0-pre.4, 2026-12-21 | MIT OR Apache-2.0 | Rust | not checked | Converts ONNX into Rust source at build time; pure-Rust CPU backend "Flex" ([README](https://raw.githubusercontent.com/tracel-ai/burn/main/README.md)) |
| [llama-cpp-2](https://crates.io/crates/llama-cpp-2) | 0.1.161, 2026-11-03 | MIT OR Apache-2.0 | wraps C++ | yes (GGUF) | "does not follow semver meaningfully" ([README](https://raw.githubusercontent.com/utilityai/llama-cpp-rs/main/README.md)); for causal models |
| [model2vec-rs](https://crates.io/crates/model2vec-rs) | 0.6.1, 2026-12-12 | MIT (licence file) | Rust | yes, `quantize_int8()` | Loads from memory with `from_bytes`; `local-only` feature ([README](https://raw.githubusercontent.com/MinishLab/model2vec-rs/main/README.md)). Satz already depends on 0.5.1 with `local-only` |
| [tokenizers](https://crates.io/crates/tokenizers) | 1.0.1, 2026-12-24 | Apache-2.0 | Rust | n/a | Needed by all of them |

**Measured on this machine** [measured], release builds with thin link-time optimization and stripping, tokenizer not included, machine under load as above:

| Runtime | Program size | Ettin-17M, 128 / 256 / 512 tokens | Load time |
|---|---|---|---|
| ONNX Runtime 1.29 from Python, 1 thread, int8 | library about 30.1 MB | 5.7 / 15 / 50 ms | not timed |
| [rten 0.28](https://crates.io/crates/rten), 1 thread, int8 | 5.06 MB | 13 to 14 / 19 to 26 / 54 ms | 14 to 29 ms |
| [rten 0.28](https://crates.io/crates/rten), 2 threads, int8 | same | 9.4 / 19 / 53 ms | 10 ms |
| [candle 0.11](https://crates.io/crates/candle-transformers), 1 thread, fp32, random weights | 2.65 MB | 27 / 59 / 149 ms | n/a |
| [tract-onnx 0.22](https://crates.io/crates/tract-onnx) | 16.55 MB | failed | n/a |

- An empty Rust program built the same way is 0.32 MB. [measured]
- tract rejected both int8 files tried (Ettin-17M and bge-micro-v2) with "Impossible to unify Sym(batch_size) with Val(1)", also when the shapes were set afterwards. A re-export with fixed shapes may work; not tried. [measured]
- rten ran both files without changes. On bge-micro-v2 it took 9.0 / 18.8 / 51.5 ms. [measured]

### Inferences
- Shipping cost with rten: about 5 MB of code, 17.0 MB of weights and 2.1 MB of tokenizer, so about 24 MB added. Embedding the files with `include_bytes!` keeps the tool offline and a single file.
- Published ONNX Runtime x86 numbers will overstate rten's speed somewhat at short windows; at 512 tokens the two were equal here.
- Training in PyTorch, exporting to ONNX, quantizing with ONNX Runtime's dynamic quantization and running in rten is a path whose last two steps were exercised here with a published model.

### Gaps
- Speed on Apple or AMD laptops was not measured. The int8 numbers rely on AVX-512 VNNI, which many laptops lack.
- burn and llama.cpp were not built or timed.
- The accuracy loss from int8 on a token-tagging task was not measured.

## Training on 4 CPU cores: what is realistic?

### Takeaway
Fine-tuning Ettin-17M on 100,000 passages of 128 tokens should take roughly 15 to 55 minutes per epoch here, and Ettin-32M roughly 45 minutes to 3 hours. DistilBERT or DeBERTa-v3-small would take most of a day for three epochs. These are estimates; the first job should be a 200-step timing run.

### Cited Findings
- The one published anchor found: DistilBERT on SQuAD, one epoch, PyTorch with Intel's extension and bf16: about 26 minutes on a 32-core Sapphire Rapids server with AMX, 3 hours 30 minutes on a comparable Ice Lake server without AMX. [read] — [Hugging Face article](https://huggingface.co/blog/intel-sapphire-rapids)
- This machine reports the `amx_bf16`, `amx_int8`, `avx512_bf16` and `avx512_vnni` flags (`lscpu`). [measured] Whether PyTorch actually uses AMX here was not tested, because PyTorch is not installed.
- Forward pass at full precision in candle, one thread, machine under load: Ettin-17M 4,400 to 5,100 tokens per second; Ettin-32M on 4 threads 800 to 1,900. [measured]
- Intel Extension for PyTorch is archived: "THIS PROJECT IS ARCHIVED", with most features already moved into PyTorch itself. [read] — [README](https://raw.githubusercontent.com/intel/intel-extension-for-pytorch/main/README.md). Use plain PyTorch with bf16 autocast.
- ONNX Runtime training targets "multi-node NVIDIA GPUs" in its own README. [read] — [README](https://raw.githubusercontent.com/microsoft/onnxruntime/main/README.md). The last `onnxruntime-training` release on PyPI is 1.19.2, while `onnxruntime` is at 1.32.0. [read] — [PyPI](https://pypi.org/project/onnxruntime-training/)
- PyTorch on PyPI for Linux x86-64 is a 547 MB wheel (2.16.0) that also pulls in CUDA packages. [read] — [PyPI](https://pypi.org/project/torch/). The CPU-only wheels are on a host that is blocked here (see the last section).
- SetFit: the authors say one "can even train SetFit on CPU in just a few minutes". [read] — [article](https://huggingface.co/blog/setfit). It classifies whole sentences, not spans.
- Recipes for tiny taggers that worked:
  - TinyLettuce-17M: about 20,000 training samples, AdamW, learning rate 1e-5, weight decay 0.01, batch 16, 5 epochs, label −100 on tokens to ignore; on one A100. [read] — [model card](https://huggingface.co/KRLabsOrg/tinylettuce-ettin-17m-en)
  - With only 3,000 synthetic samples from the target domain, the 17M model reached 90.87 F1 at example level, above GPT-5-mini's 83.69 on the same synthetic test. [read] — [article](https://huggingface.co/blog/adaamko/tinylettuce). The test data come from the same generator as the training data, which flatters the result.
  - Spans are built by thresholding token probability at 0.5 and merging neighbours. [read] — [same article](https://huggingface.co/blog/adaamko/tinylettuce)
- Distillation: the Ettin rerankers were trained by plain mean squared error on a large teacher's scores. [read] — [article](https://huggingface.co/blog/ettin-reranker). In Google's miniature-BERT paper, BERT-mini pre-trained and then distilled matched its teacher on a book review task with 5 million unlabelled transfer examples, and distillation "requires an in-domain transfer set". [read] — [Turc et al.](https://arxiv.org/pdf/1908.08962)

### Inferences
- [estimate] Throughput. SQuAD has about 88,000 training questions at 384 tokens (both from memory, not checked), so the anchor is about 21,700 tokens per second on 32 cores with AMX, or 680 per core, and 84 per core without AMX. DistilBERT has about 43.5M parameters outside its embeddings against 3.9M for Ettin-17M and 12.5M for Ettin-32M. Scaling to 4 cores by that ratio and halving the AMX case, because small matrices use AMX less well:

| Model | Tokens per second, 4 cores | One epoch, 100,000 × 128 tokens | One epoch, 100,000 × 256 tokens |
|---|---|---|---|
| Ettin-17M, BERT-mini | 4,000 to 15,000 | 14 to 53 min | 28 min to 1.8 h |
| Ettin-32M, MiniLM-L6 | 1,200 to 5,000 | 43 min to 3 h | 1.4 to 6 h |
| DistilBERT, DeBERTa-v3-small | 350 to 1,400 | 2.5 to 10 h | 5 to 20 h |

- The forward-pass measurement supports the lower half of these ranges: a training step costs about three forward passes, and 5,000 tokens per second on one busy thread allows a few thousand per second in training on four free cores.
- Memory is no constraint: Ettin-17M with AdamW needs about 270 MB for weights, gradients and optimizer state.
- Other jobs must be stopped while training. The machine was oversubscribed threefold during these measurements.
- Suggested order of work:
  1. **Baseline without a transformer.** Static vectors (already in satz) plus frequency and syntax features into logistic regression or LightGBM, per candidate phrase. Trains in minutes and shows what the encoder has to beat.
  2. **Frozen encoder.** Run Ettin-17M once over the corpus, store span vectors, train a light head. One forward pass over 100,000 × 128 tokens takes about 10 to 15 minutes at the int8 speeds above.
  3. **Full fine-tune of Ettin-17M** as a token tagger with the marked sentence plus one or two neighbours, 128 to 256 tokens, on the located Stack Exchange pairs, then a second pass on GitHub and documentation-review pairs.
  4. **Ettin-32M** only if step 3 clearly beats step 2.
  5. **Teacher labels.** Let a large model mark a few tens of thousands of README and design-document passages and train the small model on those soft labels. This attacks the genre gap between question posts and documentation, which mined comments cannot close.
- Handling the positive-only labels: give loss only to the quoted span and to phrases that are probably clear (for example, phrases in posts with many comments and no such question, or the same phrase type in highly voted answers), and mask the rest with −100. A ranking loss within one post (the quoted phrase above its neighbours) avoids declaring the neighbours clear.
- Keep the 595 reviewed cases untouched for testing, and split training data by site and by phrase, so that the model cannot pass by memorising phrases. That is the blacklist failure in another form.

### Gaps
- No published throughput was found for fine-tuning a 4M to 35M parameter model on 4 cores.
- Adapters (LoRA) on models this small were not researched. With 3.9M active parameters they would save little time.

## Blocked sources

| Host | What happened | Why it matters |
|---|---|---|
| `download.pytorch.org` | refused by the network policy | CPU-only PyTorch wheels, needed for training. Without it, PyPI's 547 MB CUDA build and its NVIDIA packages must be installed. **Most important one to open.** |
| `drive.google.com`, `drive.usercontent.google.com` | refused (seen in the proxy log) | Original files of Rao and Daumé (2018) and ClarQ. Low priority; mining the comments is better. |
| `dumps.wikimedia.org` | refused (seen in the proxy log) | Full Wikipedia wikitext and talk page dumps. `HuggingFaceFW/finewiki` covers articles, so medium to low priority. |
| `datasets-server.huggingface.co` | refused | Row search and filtering on the Hub without download. Convenience only; range requests on parquet work. |
| `cas-server.xethub.hf.co` | refused (seen in the proxy log) | Used by newer Hugging Face download clients. Plain `https://huggingface.co/.../resolve/main/...` downloads worked. |
| `en.wikipedia.org` API | open, but answered "429 Too Many Requests" twice | Exact template counts and fetching only tagged pages. Not pursued. |
| `api.github.com` for other repositories | refused by the session's repository access rule | Repository licences could only be read from README files. |
| Not tried: the host serving prebuilt ONNX Runtime libraries for `ort` | unknown | Only needed if `ort` is chosen over rten. |
