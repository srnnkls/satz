# Measuring information density, specificity, redundancy and structure at lint time

State of knowledge: 31 December 2026. English, expository and technical text first.

How to read the labels:

- `[R]` I read the paper, dataset card or repository. `[S]` I saw only an abstract or a search snippet, because the host is blocked from this machine. Check `[S]` numbers before quoting them as fact.
- `[Own]` is my own measurement, made on 2026-12-31 for these notes. It is unpublished and not reviewed. The link names the texts measured. The scripts are in `scripts/pair_tests/`.
- **Length-controlled ρ** is a partial Spearman correlation with the word count (and its square) removed, within prompt or question.
- **Pair test** compares two answers to the same question whose lengths differ by at most about 25%. The number is the share of pairs that the *unflagged* answer wins, so .50 means no signal. Brackets are 95% bootstrap intervals over questions. I ran dozens of these tests without a multiple-comparison correction, so an interval that barely excludes .50 is weak evidence.
- **Votes** are scores of 31,600 human answers on four Stack Exchange sites (software engineering, computer science, security, writers). **LLM answers** are the human-rated answers in HelpSteer2.
- **Design docs** are Rust RFCs, Go proposals and, where the count is 1,373, Python PEPs, each with 100–5,000 words. They show how often a rule would fire on respected human technical writing.
- Statements about satz come from `docs/query.md` and from running the release binary on test files.

## Which measures are most likely to work as lint rules?

### Takeaway

Overlong paragraphs are the only document measure that readers clearly penalised at equal length in both human and LLM answers. Simple counts capture specificity well, but specificity has no shown link to quality votes. No cheap measure found the sentences that professional editors mark as vague or redundant, so these rules should report countable facts and not claim to detect "says little".

### Cited Findings

The evidence for each row is cited in the sections below.

**Measures sorted by what they separate**

| Group | Measures | Main evidence |
|--|--|--|
| Separates better from worse prose in human judgements | Overlong paragraphs; long mean sentence length (votes only); lists for 10–60% of the words (positive) | Pair tests on votes and on LLM answers `[Own]` |
| Separates better from worse only in LLM answers, weakly | Closing paragraph that repeats an earlier one; near-duplicate sentences; sentences without new content words | Pair tests .55–.62 on LLM answers, about .50 on votes `[Own]` |
| Predicts another human judgement, but not quality | Specificity counts (rated specificity); word rarity, new words per sentence and nominalisations (rated ease of reading) | Ratings of single sentences and of excerpts `[Own]`, papers |
| Mostly separates AI from human text | Low variation of paragraph and sentence length; low word carry-over; high word variety; closing recap (GPT models); fewer specifics; rigid order of moves | Human and LLM texts on the same topic `[Own]`, papers |
| Fails, or adds nothing after simpler measures | Idea density, noun stacks, dependency length, tree depth, entity grid, compression ratio, vague-word list, hedge and connective counts, repeated openers | Near zero after control `[Own]`, papers |

**Ranking for Markdown files of 100 to 5,000 words** (costs are `[Own]`, whole-process time on a loaded machine)

| # | Measure and definition | Inputs | Agreement with human labels | Length and genre dependence | Cost | satz today / single addition |
|--|--|--|--|--|--|--|
| 1 | **Overlong paragraph**: a paragraph of ≥ 150 prose words (strict) or ≥ 100 | tokens | Any ≥ 150: .63 [.59, .66] votes, .79 [.68, .89] coherence of LLM answers. Any ≥ 100: .57 and .67 | Measured per paragraph. 12% of design docs have one ≥ 150, 43% one ≥ 100 | about 3 ms per RFC | Yes |
| 2 | **No specifics**: sentences without number, name, quote or code, as a paragraph, run or share | tokens, regex | Rated specificity: ρ .69–.80 for sentence length plus count of specifics. Quality votes: none (.48–.51) | Strongly bound to genre | about 2.7 ms per RFC | Yes |
| 3 | **Restatement**: paragraph or sentence whose best earlier match has cosine ≥ .9 | static embeddings | Same-meaning precision .82 at .9. Closing paragraph ≥ .85: .61 in LLM answers, no effect on votes | The chance of a match grows with file length; use a rate or a small window | embedding plus pairs, not timed in satz | Yes, `(similar ?t 0.9 @s)` |
| 4 | **Nothing new**: share of sentences with ≤ 10% content words not seen earlier | tokens | LLM answers .56 [.51, .61] helpfulness, .62 [.55, .68] coherence; votes .53 [.47, .59] | Grows strongly with file length; needs a window | 291 ms on a 13,457-word RFC | Partly, with `gap`. Addition: an upper bound on the distance in `gap` |
| 5 | **Long sentences**: mean > 30 words | tokens | Votes .60 [.57, .63]; LLM answers none | 99th percentile of design docs is 27.5 words | about 2.7 ms per RFC | Yes |
| 6 | **Rare words**: mean rarity per word; new content words per sentence | tokens, frequency table | Teacher-judged ease: ρ −.56 and −.48. Votes: none | Technical terms are rare by nature | one table lookup per word | No. Addition: a mean of a word table's value over a node's words |
| 7 | **Specificity score**: row 2 plus concreteness, rarity, lexical density | tokens, word table | Rated specificity ρ .75–.82, against .69–.80 for row 2 | As row 2 | As row 6 | As row 6 |
| 8 | **Heading echo**: the first sentence repeats all content words of its heading | tokens | No human test found | 13% of sections in human RFCs do it | about 3.5 ms per RFC | Yes, best as a rate |
| 9 | **Uniform rhythm**: low variation of sentence or paragraph length | tokens | Votes .50–.52; LLM answers .53–.59; essays negative; preferred by editors of LLM prose | Needs about 8 sentences | cheap | Yes, `sentence-rhythm` and `paragraph-rhythm` exist |
| 10 | **Repeated openers**: three neighbouring sentences with the same first word | tokens | Votes .49; LLM answers .60 [.49, .71] coherence, 82 prompts | 10% of design docs, 4% without I/you/the/it/we | cheap per file | Yes |
| – | **Surprisal** from a small language model | GPT-2 | ρ −.57 ease, −.12 votes, +.13 helpfulness | The sign changes with the genre | about 1 s per 220 tokens | No; not worth adding |

### Inferences

- Rows 1 and 5 are ready as warnings. Rows 2–4 fit as advice that shows its evidence ("this paragraph contains no number, name or code"), so the writer can judge.
- Rows 8–10 suit a detection or style profile, not a claim about quality.
- Two additions to the language would unlock the rest: a bound on the `gap` distance (row 4), and a mean of a table value over a node's words (rows 6 and 7).

### Gaps

- I found no open dataset with human clarity ratings of READMEs or design documents. The target genre is covered only by proxies: Stack Exchange answers, LLM answers, essays and paper reviews.
- The quality labels cover mostly short texts. For long files the thresholds rest on human base rates alone.

## 1. Specificity and concreteness

### Takeaway

Counts of numbers, names and code, together with sentence length, predict human specificity ratings about as well as the published neural model. The published tools do not transfer across technical corpora, and specificity did not predict document quality at fixed length.

### Cited Findings

**Published models**

- Ko et al. had 984 Twitter, 845 Yelp and 920 movie-review sentences rated by at least 5 people each. Their neural model reaches Spearman .679 / .750 / .706, the older Speciteller .553 / .633 / .575. Sentence length alone reaches .445 / .676 / .581 and beats Speciteller on two of the three sets. `[R]` [Ko et al. 2019](https://arxiv.org/abs/1811.05085)
- Speciteller uses shallow features without part of speech or parsing. `[S]` [Li & Nenkova 2015](https://ojs.aaai.org/index.php/AAAI/article/view/9517)
- On Wikipedia and on GitHub, Ansible and Python documentation, two specificity tools rank the same sentences with an agreement of only −.066 to .510, and the order of the corpora flips between the tools. Speciteller correlates .754 with the token count on Wikipedia and .242–.417 in the technical corpora. `[R]` [D'Antonio et al. 2026](https://arxiv.org/abs/2610.01046)
- In the same study Speciteller agrees with pooled human labels at ρ .480 [.126, .723] on Ansible and .715 [.518, .844] on GitHub documentation. This is a pilot with 40 sentences per corpus and 3 non-expert raters who agreed poorly (κ .07–.49). `[R]` [D'Antonio et al. 2026](https://arxiv.org/abs/2610.01046)
- The authors call the scores "most defensible for comparisons within a characterized document family", not for thresholds across corpora or automatic rejection. `[R]` [D'Antonio et al. 2026](https://arxiv.org/abs/2610.01046)
- Human essays contain fewer generic statements than LLM essays. A text-level measure of genericity agrees with human ratings at Kendall τ .41; ChatGPT as rater reaches .46. `[R]` [ACL 2026 paper on generics](https://aclanthology.org/2026.acl-long.1521)

**Concreteness norms**

- The Brysbaert norms rate about 37,000 words and 3,000 two-word expressions on a 5-point scale. A copy of the file is public. `[R]` [repository](https://github.com/ArtsEngine/concreteness)
- Mean concreteness correlates .222 with the scores of 940 student narratives. The genre is narrative only. `[R]` [Somasundaran & Flor 2019](https://aclanthology.org/W19-3408)
- Mean ratings in the middle of the scale do not describe what single raters judged. `[S]` [Pollock 2017](https://link.springer.com/article/10.3758/s13428-017-0938-y)

**Which proxies carry the signal** `[Own]`, on [Ko's released ratings](https://github.com/wjko2/Domain-Agnostic-Sentence-Specificity-Prediction) (Twitter / Yelp / movies)

- A score without fitted weights, z(log words) + z(log(1 + specifics)), reaches .691 [.649, .726] / .734 [.697, .767] / .803 [.780, .826]. "Specifics" are numbers, capitalised words inside a sentence, and code.
- Concreteness, word rarity and lexical density with fitted weights raise this to .748 / .802 / .816 when trained on the other two domains. This uses human ratings, which Ko's setup did not.
- Mean rating by number of specifics (0, 1, 2, 3 or more): 2.06, 2.52, 2.87, 3.22 / 2.50, 3.02, 3.29, 3.64 / 2.16, 3.05, 3.30, 3.55.
- Sentences without any specific make up 74% / 88% / 93% of the lowest-rated third and 10% / 43% / 9% of the highest-rated third.
- With length controlled: specifics +.59 / +.37 / +.68, rarity +.45 / +.37 / +.39, lexical density +.40 / +.36 / +.34, concreteness +.28 / +.28 / +.13. A list of vague words reaches only −.08 / −.04 / −.05, hedges about 0.

**Specificity against quality** `[Own]`

- Length-controlled ρ of specifics per 1,000 words: −.08 to −.01 with most essay scores ([ELLIPSE](https://github.com/scrosseye/ELLIPSE-Corpus), [AES2](https://huggingface.co/datasets/tasksource/AES2-essay-scoring)), +.10 with helpfulness of LLM answers ([HelpSteer2](https://huggingface.co/datasets/nvidia/HelpSteer2)), +.03 with votes ([Stack Exchange](https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences)).
- Pair test for a paragraph of 60 or more words without a specific: .50 [.48, .52] votes, .50 [.44, .56] helpfulness. For a run of 5 or more such sentences: .48 [.46, .50] votes, .53 [.48, .58] helpfulness, .59 [.53, .65] coherence.
- In the abstracts of 2,482 papers, none of 26 cheap measures, specificity included, passes ±.05 with the reviewers' clarity score ([OpenReview](https://huggingface.co/datasets/nhop/OpenReview)). The reviewers rated the whole paper, not the abstract.
- Professional writers labelled their edits of LLM paragraphs: 1,715 of 9,593 are "Unnecessary Exposition" and 1,011 "Lack of Specificity and Detail" ([LAMP data](https://github.com/salesforce/creativity_eval)). In the 311 non-fiction paragraphs no cheap measure separates the sentences marked as unspecific from untouched ones (best AUC .56). For unnecessary exposition the best is the share of abstract words, AUC .57.

**Human base rates** `[Own]`, 1,373 design docs, percentiles 1 / 5 / 50 / 95 / 99

- Specifics per 1,000 words: 30 / 49 / 105 / 234 / 436.
- Share of sentences (5 or more words) without any specific: .06 / .13 / .34 / .58 / .71.
- Vague words per 1,000: 0 / 6 / 14 / 29 / 43.
- Of 702 RFCs and Go proposals, 25% hold a paragraph of 60 or more words without a specific and 12% a run of 8 such sentences.

**In satz**: expressible today. The first query finds paragraphs, the second the share per file.

```
(paragraph :prosewords (>= 60) :prose (not /[0-9]|["“]|[a-z,;:)] [A-Z][A-Za-z]/) (not [(code :inline true) (link)])) @p
(file) @f (group @f (count (sentence :prosewords (>= 5)) @n) (count (sentence :prosewords (>= 5) :prose (not /[0-9]|["“]|[a-z,;:)] [A-Z][A-Za-z]/) (not (code :inline true))) @v) (let @share (/ @v @n)))
```

- A mean concreteness over distinct words is possible in a lint module with a word table. A mean over all words needs one addition: a mean of a table value over a node's words.

### Inferences

- "Could this sentence stand in any document" has no validated cheap measure. "Contains no number, name, code or quote" comes closest. It means "unspecific", not "bad".
- Set the threshold per genre. A share above .6 is rare in design docs, but some long, well-rated conceptual answers have no specifics at all.

### Gaps

- I found no study that links concreteness or specificity to rated clarity of expository or technical text.
- The Ko ratings cover social media and reviews. The only technical set I found has 40 sentences per corpus.
- I did not test the number of examples ("for example", code after a claim) against ratings.

## 2. Information density

### Takeaway

Idea density predicts neither ease nor quality in a stable way. Hard, dense text has many rare and new words per sentence in long sentences. A word-frequency table predicts teacher-judged ease as well as GPT-2 surprisal at a far lower cost, and parser features add almost nothing to it.

### Cited Findings

**Idea density**

- Against manual proposition counts on 276 sentences, CPIDR (part-of-speech rules) reaches Spearman .795 and DEPID (dependencies) .839. This validates the count, not a link to quality. `[R]` [Sirts et al. 2017](https://arxiv.org/abs/1706.04473)
- In eye-tracking data, idea density, integration cost and embedding depth are mostly not significant predictors of reading ease. Readability formulas, commercial tools and LLM ratings predict it poorly. Surprisal does best, with word length and frequency also useful. `[R]` [Gruteke Klein et al. 2026](https://arxiv.org/abs/2502.11150)

**Density as a sign of slop**

- Copy-editors agree moderately on density (AC1 .55), better than on relevance (.24), tone (.24) or structure (.15). Relevance, density and tone predict the overall slop label with small coefficients (.05–.06). `[R]` [Shaib et al. 2026](https://arxiv.org/abs/2509.19163)
- In that study automatic features reach AUROC .57–.59 for the slop label, lexical features .49–.50 and syntax .64–.68. Density was measured with surprisal and CPIDR. `[R]` [Shaib et al. 2026](https://arxiv.org/abs/2509.19163)

**What makes dense text hard to read**

- Nine recent frontier models use more low-frequency word sequences and more inanimate subjects with animate verbs than humans. Most also use longer dependencies, more stacked nouns and more reduced relative clauses. The authors suspect a pressure for density over communication. They ran no reader experiment on these texts. `[R]` [Clark et al. 2026](https://arxiv.org/abs/2610.29162)
- In 496 pairs, LLM rewrites are shorter but have a higher predicted reading time per word, with longer, rarer and more varied words. The reading time comes from a model. `[R]` [2026 reading-time study](https://arxiv.org/abs/2610.23715)
- Uneven surprisal within a sentence predicts lower acceptability (p < .001). `[R]` [Meister et al. 2021](https://arxiv.org/abs/2109.11635)

**Own tests** `[Own]`

- Teacher-judged ease of 4,724 excerpts of about 176 words ([CLEAR](https://github.com/scrosseye/CLEAR-Corpus)), length-controlled ρ: rarity −.56, new content words per sentence −.48, sentence length −.41, nominalisations −.41, word length −.34. Easier texts repeat their terms: share of the most frequent words +.38, near-duplicate sentences +.34, concreteness +.37.
- Parser features on 1,500 CLEAR excerpts: tree depth −.42, dependency length −.37, noun stacks −.14, idea density −.06. With sentence length and rarity also controlled they fall to −.04, −.06, −.03 and .00.
- Idea density against quality: +.01 essay organisation, +.18 ELLIPSE overall, .00 helpfulness, +.02 coherence, −.03 and −.16 votes on two sites.
- GPT-2 surprisal (300–500 texts each): −.57 CLEAR ease, −.33 essay organisation, −.59 ELLIPSE overall, −.12 votes on one site, but +.13 helpfulness and +.04 coherence of LLM answers. Rarity alone reaches −.56 on the same CLEAR texts. With length, sentence length and rarity controlled, surprisal keeps −.38.
- Variation of surprisal within a text also changes sign: +.31 ease, +.25 votes, −.15 helpfulness.
- Clarity edits in about 1,000 sentence pairs ([IteraTeR](https://huggingface.co/datasets/wanyu/IteraTeR_human_sent)): the word count rises in only 35% and new words per sentence in 43%. Specifics rise in 53% and vague words in 54%, so neither changes systematically.
- Compression ratio (zlib) mostly follows length: raw ρ −.50 to −.68; length-controlled −.14 to +.14 on essays, +.11 on LLM answers, 0 on votes.
- Rated verbosity of LLM answers is mostly length: ρ +.67 within a prompt. No other feature exceeds .08 after length control.
- Cost on this loaded machine: GPT-2 about 1 s per 220 tokens on one thread, spaCy's small model about 20 ms per 174 words, all of my roughly 55 cheap measures together 4–13 ms per 120–400 words in Python.

**In satz**

- Compression ratio, idea density, dependency length and surprisal would each need a new measure. This evidence does not justify one.
- For new words per sentence, `gap` finds words seen earlier. The share of old words per sentence therefore works today, but only for sentences with at least one recurring word. Mean rarity needs the table mean named in section 1.

### Inferences

- Dense good prose and dense unreadable prose differ in packaging. The first introduces few new terms per sentence and repeats them; the second stacks rare words in long sentences. A rule against "low density" should not push writers to put more new words into each sentence.
- "Says little" is best approached through its parts: no specifics (section 1) and restatement (section 3).
- The learner errors in ELLIPSE probably raise surprisal, which would explain part of its strong correlation there.

### Gaps

- "Claims per 100 words" needs a claim extractor, which means a model. I found no lint-time method with human validation.
- The original agreement figures between CPIDR and human raters are on a blocked host and are not confirmed here.

## 3. Redundancy

### Takeaway

Sentence embeddings find repeated meaning much better than word overlap, but a threshold of .8 is too loose for technical text. Restatement goes with slightly lower ratings of LLM answers and leaves votes on human answers unchanged.

### Cited Findings

**Thresholds** `[Own]`, 1,379 sentence pairs of the [STS benchmark](https://huggingface.co/datasets/mteb/stsbenchmark-sts). "Same meaning" is a rating of 4 or more out of 5, which 25% of the pairs have.

| Method | Spearman | Threshold | Precision | Recall |
|--|--|--|--|--|
| potion-base-8M cosine | .754 | .80 | .60 | .67 |
| | | .85 | .69 | .51 |
| | | .90 | .82 | .33 |
| | | .95 | 1.00 | .12 |
| potion-base-2M cosine | .728 | .80 | .52 | .71 |
| | | .85 | .63 | .60 |
| | | .90 | .73 | .40 |
| | | .95 | .89 | .19 |
| 3-word-shingle Jaccard (as in `near`) | .337 | .20 | .40 | .41 |
| | | .50 | .49 | .10 |
| Content-word overlap of the shorter sentence | .634 | .80 | .55 | .50 |

**Human base rates** `[Own]`, potion-base-8M

- In 709 RFCs and Go proposals, sentences whose best earlier match reaches .8 / .85 / .9 / .95 occur 3.2 / 1.2 / 0 / 0 times per 1,000 words at the median and 12.3 / 7.9 / 4.9 / 2.8 times at the 95th percentile.
- 58% of these documents hold a paragraph (20 or more words) that matches an earlier one at .8, 34% at .85, 17% at .9 and 7% at .95.
- 13% of 5,424 sections repeat all content words of the heading in the first sentence. Per document the 95th percentile is 42%.
- 32% of 702 documents have at least one sentence pair with a shingle Jaccard of .5 or more.

**Effect on ratings** `[Own]`, pair tests

| Flag | LLM answers, helpfulness | LLM answers, coherence | Human answers, votes |
|--|--|--|--|
| Closing paragraph ≥ .75 to an earlier one | .57 [.52, .62] | .59 [.53, .65] | .53, not significant |
| Closing paragraph ≥ .85 | .61 [.53, .68] | .61 [.52, .70] | .53, not significant |
| At least 10% of sentences with a match ≥ .8 | .55 [.51, .59] | .56 [.51, .62] | .51, not significant |
| Any sentence pair with shingle Jaccard ≥ .5 | .58 [.53, .63] | .56 [.50, .63] | .48 [.42, .54] |
| At least 10% of sentences with ≤ 10% new content words | .56 [.51, .61] | .62 [.55, .68] | .53 [.47, .59] |

- On student essays near-duplicate measures correlate 0 to +.17 with the score at fixed length, so repetition is not punished there. `[Own]`

**Literature**

- Annotators agree only moderately on which sentence holds a redundancy (κ .482) and on which word (κ .384). `[S]` [Semantic Pleonasm Corpus](https://aclanthology.org/N18-2036)
- In LLM text the variance of sentence similarity comes from bursts at paragraph boundaries. A detector built on it has a false-positive rate of 64–71% on short texts and 25% on news. It was built for detection, not quality. `[R]` [ROR 2026](https://aclanthology.org/2026.findings-emnlp.1988)
- Cosine and word overlap do not capture a discourse structure shared by two documents. `[R]` [QUDsim](https://arxiv.org/abs/2504.09373)

**In satz**: expressible today.

```
(paragraph :node ?n :prose ?t :prosewords (>= 20)) @a (paragraph :node (after ?n) :prosewords (>= 20) :prose (similar ?t 0.9 @s)) @b
(section > (heading :prose /\b(?<w>[A-Za-z]{4,})\b/) @h . (paragraph (sentence :index 0 :prose (word ?w)) @s)) (group @h @s (count ?w @hits))
```

- `std/prose-semantic` uses .8 for `exemplar-echo` and .85 for `recap-echo`. On single sentences the 8M model has a precision of .60 and .69 at these values.
- A test sentence and its paraphrase scored .27 with shingles, so `near` at .3 missed it.
- "Nothing new" by `gap` runs, but on a 13,457-word RFC it flags 141 of 569 sentences, because late in a long file most words have occurred before. The single addition is an upper bound on the distance, for instance "within the last 10 sentences".

### Inferences

- For a finding on a single pair, use ≥ .9 with the 8M model and ≥ .95 with the 2M model. At .85, report a rate instead, above about 8 matches per 1,000 words.
- The evidence against recaps comes from short LLM answers. A recap in a long document may help, so `recap-echo` should stay off for long files until it is tested there.
- STS sentences are short captions, headlines and forum lines. Precision on technical prose is probably lower, because its sentences share more terms.

### Gaps

- I found no published threshold validated for "the conclusion restates the body" or "the heading is echoed".
- Whether readers of long technical documents dislike recaps could not be tested with the open data.

## 4. Structure

### Takeaway

LLM documents are more uniform than human ones and follow a fixed order of moves more often. In technical answers uniform rhythm made almost no difference to votes, while long unbroken paragraphs did. Professional writers who edit LLM prose do raise sentence variation, so its value depends on the genre.

### Cited Findings

**How LLM documents differ from human ones**

- LLM introductions to papers follow a more rigid order of moves. A blind judge identified 108 of 120 correctly and cited structure in 118. The authors "do not claim that a more flexible structure is better in itself". `[R]` [CARS 2026](https://arxiv.org/abs/2610.01353)
- LLMs reuse discourse structures across prompts more than humans do. `[R]` [QUDsim](https://arxiv.org/abs/2504.09373) Human texts vary more in discourse structure. `[R]` [Threads of Subtlety](https://arxiv.org/abs/2402.10586)
- `[Own]` The table compares newly generated texts with the human text on the same topic ([slop-detect v6](https://huggingface.co/datasets/VoightKampffLabs/slop-detect-dataset-v6), kind `mirror`, expository domains, 150 or more words). Values are differences in human standard deviations.

| Model (pairs) | Paragraph-length variation | Sentence-length variation | Sentences without specifics | Word carry-over | Closing paragraph repeats |
|--|--|--|--|--|--|
| Claude Haiku 5.5 (500) | −1.12 | −.60 | +.53 | −.91 | n/r |
| Claude Sonnet 5.5 (41) | −.81 | n/r | +.38 | −.85 | n/r |
| GPT-6.1 Terra (53) | −1.85 | −1.14 | +.67 | n/r | +.72 |
| GPT-6 Luna (500) | −1.34 | −.81 | +.51 | n/r | +.78 |
| Gemini 3.8 Flash (198) | −.98 | n/r | +.19 | −1.03 | n/r |

- "n/r" means that I kept no value in my notes, not that the difference is zero.
- `[Own]` Word variety is higher in LLM text (Haiku +.77, Gemini +1.72). Words on a vague-word list are *rarer* (Haiku −.37, Sonnet −.66), so such a list does not catch it.
- `[Own]` Texts that a model only translated to another language and back show almost no shift in these measures.

**What readers reward** `[Own]`

- Paragraph length, votes: mean ≥ 100 words .65 [.61, .68], mean ≥ 150 .70 [.63, .77]; any paragraph ≥ 150 .63 [.59, .66], any ≥ 200 .69 [.61, .76]. Answers of 250 or more words with almost no paragraph break: .69 [.57, .80], 49 questions.
- Paragraph length, LLM answers: any paragraph ≥ 150 words .79 [.68, .89] coherence (53 prompts) and .61 [.49, .73] helpfulness.
- Sentence length, votes: mean > 25 words .57 [.55, .59], mean > 30 .60 [.57, .63]; any sentence ≥ 40 .53 [.52, .55], any ≥ 50 .55 [.53, .57]. No significant effect in LLM answers.
- Answers with 10–60% of their words in lists win against matched answers: .46 [.44, .48] votes and .39 [.33, .45] in LLM answers, where a value below .50 favours the flagged text. At 80% or more there is no clear difference.
- Low sentence-length variation (≤ .35): .52 [.49, .54] votes, .58 [.54, .62] helpfulness, .53 [.48, .58] coherence. Low paragraph variation (≤ .25): .50 [.48, .53] votes, .59 [.54, .64] helpfulness.
- Low word carry-over between sentences (≤ .03) does no harm: .50 votes, .40 in LLM answers. This does not support `weak-carry` as a quality rule.
- Many one-sentence paragraphs (8 or more paragraphs, 80% with one sentence): .53 [.48, .59] votes. No effect shown.

**Where variation is preferred** `[Own]`

- In length-matched pairs the preferred text has the higher sentence-length variation in 68% of LAMP test pairs, 68% of non-fiction and 81% of fiction training pairs, and 79% of style-mimic and story pairs, but in only 53% of LMArena pairs ([writing-quality data](https://github.com/salesforce/creativity_eval)).
- In several of these sets the version edited or written by a professional counts as the better one by assumption. `[R]` [WQRM 2025](https://arxiv.org/abs/2504.07532)

**Coherence models**

- Against expert coherence ratings in four domains, the entity grid (.110 / .146 / .168 / .121) is no better overall than a Flesch-Kincaid baseline (.089 / .323 / .244 / .200). A neural model reaches .519 / .448 / .454 / .329. `[R]` [Lai & Tetreault 2018](https://arxiv.org/abs/1805.04993)
- The authors see "still a large gap" between these models and high-precision use for finding incoherent texts. `[R]` [Lai & Tetreault 2018](https://arxiv.org/abs/1805.04993)

**Headings and README structure**

- Headings improve memory for topics and organisation, and search. `[S]` [Lorch et al.](https://doaj.org/article/b268e54e7dcb49e7b7daa223464636d6)
- Technical editors rated 41 software documents on 10 dimensions. Structure scored 7.0 for READMEs and 3.8 for blog posts. `[R]` [Treude et al. 2020](https://arxiv.org/abs/2007.10744)

**Human base rates** `[Own]`, 1,373 design docs, percentiles 1 / 5 / 50 / 95 / 99

- Mean sentence length 7.1 / 10.4 / 16.8 / 23.1 / 27.5 words; mean paragraph length 12 / 15 / 31 / 50 / 63 words.
- Variation (standard deviation ÷ mean): sentences .38 / .44 / .60 / .93 / 1.28, paragraphs .40 / .50 / .74 / 1.16 / 1.37.
- One-sentence paragraphs as a share of all: .20 / .29 / .57 / .84 / .93. Share of words in lists: 0 / 0 / .15 / .50 / .64. Headings per 1,000 words: 3 / 4 / 10 / 24 / 40.
- Of 702 RFCs and Go proposals, 43% have a paragraph ≥ 100 words, 12% one ≥ 150 and 5% one ≥ 200. 76% have a sentence ≥ 40 words and 49% one ≥ 50.

**In satz**: expressible today.

```
(paragraph :prosewords (>= 150)) @p
(file) @f (group @f (count (sentence) @n) (sum :prosewords (sentence) @w) (let @m (/ @w @n)))
(file) @f (group @f (count (paragraph . (sentence) .) @one) (count (paragraph) @all) (let @share (/ @one @all)))
(paragraph (sentence :prose /^(?<o>\w+)/) . (sentence :prose /^(?<o>\w+)/) . (sentence :prose /^(?<o>\w+)/)) @p
```

- Order of moves and discourse relations need a model.
- Counting openers, distinct words or sentence pairs over a folder of 648 RFCs fails with "the query produces too many combinations". On one file these queries work.

### Inferences

- Paragraph length deserves its own rule, separate from paragraph *variation*. `paragraph-rhythm` belongs to detection.
- `sentence-rhythm` has some support for edited narrative and magazine prose, not for reference or how-to text. Tie it to a profile.
- The vote effects are observational. Better writers may also break up their paragraphs, so the effect of splitting one is unknown.

### Gaps

- I found no controlled study in which readers judged one technical document with uniform and with varied structure.
- "Badly ordered" has no cheap validated measure. Success at spotting shuffled sentences does not carry over to agreement with human coherence ratings.

## 5. Essay scoring and writing-quality models with length controlled

### Takeaway

Length explains a large part of essay scores. The features that survive reflect language proficiency (longer and more varied words, shorter sentences) and almost disappear on expository answers.

### Cited Findings

- Length alone correlates about .70 with ASAP scores and .57–.59 with TOEFL11 levels. `[R]` [SustaiNLP 2021](https://aclanthology.org/2021.sustainlp-1.4)
- On TOEFL11, document length alone gives 64.3% three-class accuracy, all features 73.2%, discourse features 59.2%. On a second corpus length does not help and discourse features do best. `[R]` [Vajjala 2016](https://arxiv.org/abs/1612.00729)
- For discourse effectiveness in 144,289 PERSUADE segments, length explains about 62% of the main component. `[R]` [AIME-Con 2026](https://aclanthology.org/2026.aimecon-sessions.27)
- A writing-quality reward model reaches 74% on 4,729 paired judgements, and experts prefer its selections in 66% of cases. LLM judges barely beat chance. `[R]` [WQRM 2025](https://arxiv.org/abs/2504.07532)
- The same model correlates only .25 (news) and .15 (web passages) with the copy-editors' slop label. `[R]` [Shaib et al. 2026](https://arxiv.org/abs/2509.19163)
- Wikipedia's language-agnostic quality model weights page length .395, references .181, sections .123, wikilinks .115, media .114 and categories .070. It has no prose feature. `[R]` [Wikipedia quality model](https://arxiv.org/abs/2404.09764)
- For API documentation, a rule-based check finds "bloated" units with F1 .90 and "lazy" ones with .95, but "tangled" with .41 and "fragmented" with .47. `[R]` [API documentation smells](https://arxiv.org/abs/2102.08486) On these data "bloated" is just the word count (AUC 1.00). `[Own]`

`[Own]` Length-controlled ρ:

| Feature | ELLIPSE overall | AES2 | ASAP organisation | HelpSteer2 | Votes |
|--|--|--|--|--|--|
| Raw word count (no control) | .27 | .71 | .54–.56 | .46 (verbosity) | .17 |
| Word length | +.27 | +.18 | +.35 | +.05 to +.06 | +.07 |
| Word variety (moving average, 50 words) | +.33 | +.04 | +.16 to +.20 | +.05 to +.08 | 0 |
| Mean sentence length | −.30 | −.13 | −.18 | no clear effect | −.07 |
| Sentence-length variation | −.23 | −.13 | −.10 | +.02 to +.08 | +.03 |
| Hedges | +.23 | +.13 | not kept | not kept | −.03 |

`[Own]` Variance explained (R², 5-fold), length only → all cheap features:

- ELLIPSE overall .064 → .333; AES2 .484 → .625; ASAP organisation .367 → .490; CLEAR ease 0 → .570.
- HelpSteer2 coherence .004 → .068; helpfulness .009 → .072; verbosity .184 → .205.

### Inferences

- Do not calibrate lint rules for technical text on student essays. Some signs would mislead: essay raters reward nominalisations and longer words, and the CLEAR teachers found texts with them harder.
- Cheap features explained about 7% of the variance in ratings of LLM answers. That is too little to show users a single "quality score".
- Every document measure needs a rate, a window or a length condition.

### Gaps

- PERSUADE 2.0 itself was not analysed, because its file is on a blocked host. AES2, of which I sampled 7,000 essays, has no prompt id, so prompt effects remain in those numbers.
- My analysis of Wikipedia quality classes stopped at a rate limit and gave no result.

## 6. Open datasets with human quality or clarity labels

### Takeaway

For technical English, use Stack Exchange votes (human answers) and HelpSteer2 (LLM answers) now. OpenReview is worth a try next if its other files hold full texts.

### Cited Findings

Locations, sizes and licences come from the dataset cards and repositories, read on 2026-12-31 `[R]`.

| Dataset | Size | Licence | Label | Fit |
|--|--|--|--|--|
| [Stack Exchange preferences](https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences) | one folder per site; I used 31,600 answers | CC BY-SA 4.0 | votes per answer | Human technical prose. Votes also reflect correctness and timing |
| [HelpSteer2](https://huggingface.co/datasets/nvidia/HelpSteer2) | 21,362 answers, 2 per prompt | CC BY 4.0 | helpfulness, correctness, coherence, complexity, verbosity, 0–4 | Markdown answers written by LLMs. Coherence agreement is κ .43 ([paper](https://arxiv.org/abs/2406.08673)) |
| [OpenReview](https://huggingface.co/datasets/nhop/OpenReview) | about 1.2 GB; first file 5,773 papers, 2,490 with clarity | CC BY-NC 4.0 | mean reviewer clarity | Expository technical English. Clarity correlates .45 with the overall score `[Own]`. `full_text` is empty in the first file |
| [IteraTeR](https://huggingface.co/datasets/wanyu/IteraTeR_human_sent) | 3,254 training edits, 1,258 for clarity | Apache-2.0 | intent of the edit | Pairs before and after an edit |
| [LAMP and WQ benchmark](https://github.com/salesforce/creativity_eval) | 1,282 paragraphs with 9,593 labelled edits; 4,729 pairs | BSD-3-Clause (repository) | edit category, preference | Labels for exposition and specificity at the span; mostly fiction |
| [Specificity ratings](https://github.com/wjko2/Domain-Agnostic-Sentence-Specificity-Prediction) | 2,749 sentences | none stated | specificity, 1–5 | Best set for the specificity rule; not technical |
| [CLEAR](https://github.com/scrosseye/CLEAR-Corpus) | 4,724 excerpts | CC BY-NC-SA 4.0 | ease, judged by teachers | Readability |
| [DocSmell](https://github.com/disa-lab/SANER2021-DocSmell) | 1,000 API doc units | none stated | 5 smells, κ .83 | Technical, short units |
| [ELLIPSE](https://github.com/scrosseye/ELLIPSE-Corpus) | about 6,500 essays | CC BY 4.0 | overall, cohesion and five more | English learners |
| [PERSUADE 2.0](https://github.com/scrosseye/persuade_corpus_2.0) | over 25,000 essays | CC BY 4.0 | holistic score, discourse effectiveness | Students, argumentative |
| ASAP++ [1–2](https://huggingface.co/datasets/llm-aes/asappp-1-2-original) and [3–6](https://huggingface.co/datasets/llm-aes/asappp-3-6-original) | 3,583 and 7,101 essays | none stated | content, organisation, fluency and others | Students |
| [Wikipedia quality labels](https://huggingface.co/datasets/groceryheist/enwikipedia_articlequality_labels_01232025) | 235 MB, labels only | CC BY-SA 4.0 | article class | Expository, but length and references dominate |
| [SummEval](https://huggingface.co/datasets/mteb/summeval) | 1,600 summaries | MIT | coherence, fluency, relevance, consistency | Short summaries |
| [GCDC](https://github.com/aylai/GCDC-corpus) | four domains | on request | coherence, by experts | Not freely downloadable |

- The slop annotations of Shaib et al. (150 news articles and 100 web passages) are announced but not released. `[R]` [repository](https://github.com/cshaib/slop)

### Inferences

- A validation set for satz could combine three parts: Stack Exchange pairs for human text, HelpSteer2 pairs for LLM text, and design docs for base rates. Each new rule would show its firing rate on design docs and a length-matched pair test before it becomes a default.
- Datasets without a stated licence should serve for local evaluation only.

### Gaps

- I found no LLM-written READMEs with human quality labels.
- I tested OpenReview clarity on abstracts only. I did not check whether the other five files contain full texts.
