# Relations between parts of a text that mark weak or machine-written expository prose

State of knowledge: 31 December 2026. English expository prose.

Labels:

- `[R]` read in the original (paper, code or data). `[S]` seen only as a search extract; check before quoting.
- `[N]` taken from the earlier notes in `research_notes/`, which hold the original link and label. Not read again here.
- `[Own]` my own check, made for these notes, unpublished. Two were made, both on public annotated data and not on our corpora:
  - **GUM check**: 128 human documents of the [GUM corpus](https://github.com/amir-zeldes/gum) (version of 10 November 2026) in the genres academic, biography, essay, news, textbook, travel guide and how-to. People annotated every discourse relation and whether each noun phrase is new. I used 2,174 pairs of neighbouring sentences that a relation links directly, both with five or more tokens, headings left out.
  - **HEROS check**: 1,000 sentences, each with a synonym, an antonym or a negation put in ([dataset](https://huggingface.co/datasets/dcml0714/Heros)), run through potion-base-8M and potion-base-2M.

Rules that satz already has (`:carry`, `disjoint-sentences`, `weak-carry`, `term-drift`, `recap-echo`, `exemplar-echo`, `similar-content`, `semantic-content`, `recap-marker`, `bare-comparison`, `unnamed-source`) are not proposed again.

## What do studies from 2024 to 2026 say about discourse structure in LLM text against human text?

### Takeaway

The differences are real in aggregate: more elaboration, less attribution, fixed order of moves, templates, recaps. Almost no study asked whether readers minded, and none located a bad passage by its discourse relation. The best leads for a linter are layout relations and repeated content, because discourse parsers are too weak to accuse one sentence.

### Cited Findings

**Discourse relations**

- Fomsgaard et al. (ACL 2026) parsed argumentative essays by people and by models up to ChatGPT 5.2. Models write more generic statements. Earlier ChatGPT models, Gemma and Ministral hang generic elaborations on generic statements, where people use an elaboration to narrow down to a person, place or case. ChatGPT 5.2 relies on elaboration "less systematically". `[R]` — [paper](https://aclanthology.org/2026.acl-long.1521.pdf)
- In the same data, chains of three loosely joined statements are **not** a machine trait. People rank second, behind only Text-DaVinci-003, and recent models use such chains less. The parser reached F1 .70, .71 for the joining relation. `[R]` — [same](https://aclanthology.org/2026.acl-long.1521.pdf)
- RACE (2026) reports more attribution and temporal relations in human text and more elaboration and cause in LLM text, for GPT-3.5 to GPT-4o, Claude 3.5 and Gemini 1.5. The paper shows this as a figure, without values. `[R]` — [paper](https://arxiv.org/html/2604.04932)
- Connectives in 300 explanations by Llama 3.1 8B, Gemma 2 9B and Mistral 7B: 56–66% are elaborative against 38% in human answers. Causal ones are 14–18% against 25%, contrastive 6–8% against 13%, conditional 2–3% against 9%. After sorting out ambiguous words the gap is 42–51% against 31%. `[R]` — [WNUT 2026](https://aclanthology.org/2026.wnut-1.5.pdf)
- For Opus 5 this no longer holds at the level of words: it uses *furthermore*, *moreover* and *additionally* far less than people and *because* more (0.01 to 0.05 and 1.66 times the human rate). `[N]` — [Graphite term rates](https://graphite.io/articles/ai-tells-opus-5-5-update/term-rates.json)

**Order of moves and closings**

- LLM op-eds go from support to a proposal more often (29% of transitions against 12%), and Opus 4.8 introductions always cover all three standard moves, which 28% of human ones do not. `[N]` — [Argument Collapse](https://arxiv.org/pdf/2606.01736), [CARS](https://arxiv.org/abs/2610.01353)
- LLM texts share a discourse structure across prompts more than human texts do. Word overlap and cosine do not detect this, because the content differs. `[R]` — [QUDsim](https://arxiv.org/pdf/2504.09373)
- Last paragraph echoes the first: human 0.12, Opus 4 0.51, Opus 4.6 0.29, Opus 5 0.20, GPT-6 Astra 0.31. `[N]` — [Graphite feature values](https://graphite.io/articles/ai-tells/feature-values.json)

**Similarity from sentence to sentence**

- LLM text has bursts of similarity between neighbouring sentences, which the authors attribute to paragraph boundaries, restated topics and templated transitions. They stress that the mean over a document hides this. The detector was tested on Claude Sonnet 4.6 and GPT-5 among others (89% accuracy on Sonnet 4.6). `[R]` — [ROR, Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1988.pdf). It has a false-positive rate of 64–71% on short texts. `[N]`
- Treating the sentence embeddings of a text as a signal, models match human text in local steps, but the pattern breaks off after fewer sentences. No reader test. `[R]` — [Allan deviation, 2026](https://arxiv.org/pdf/2601.21678)

**Templates and evenness**

- Repeated part-of-speech sequences of length six occur in 95% of model summaries of film reviews against 38% of the human texts, 90% in news summaries, and 88% against 83% in medical abstracts, where the genre is formulaic. The measure works **across** texts, not between neighbouring sentences. `[R]` — [Shaib et al. 2024](https://arxiv.org/pdf/2407.00211)
- Across 18 models of 2024–2026, each model has become more similar to itself over time and not more similar to the others. `[R]` — [2611.01549](https://arxiv.org/pdf/2611.01549)
- Training on human preferences makes documents more alike in how evenly they spread information. `[R, abstract and results]` — [CoNLL 2026](https://aclanthology.org/2026.conll-main.43.pdf). Llama 3.1 abstracts spread it more evenly than human ones. `[R, abstract]` — [LREC 2026](https://aclanthology.org/2026.lrec-1.304.pdf)

**Did readers notice?**

- Editors cut redundant exposition in 18% of their edits, and 64% of those passages were deleted outright. `[N]` — [LAMP](https://arxiv.org/abs/2409.14509)
- Experienced readers name conclusions as a clue in 13% of their explanations, sentence structure in 36%. `[N]` — [Russell et al.](https://arxiv.org/abs/2501.15654)
- In LLM answers of similar length, readers preferred the one whose closing paragraph did not repeat an earlier one in 61% of pairs (cosine ≥ .85). In human answers the vote showed no effect. `[N]`
- Italian translators who recognised machine-written stories named repetition and monotonous structure. Others read the same text as human because it was smooth. `[R]` — [Farrell 2026](https://arxiv.org/pdf/2601.15828)

### Inferences

- "Few connectives" and "many short joined statements" are bad AI signals for current models. Both are common in human prose.
- The attribution gap supports rules that ask for a source. satz has `unnamed-source`; a claim with a figure and no source nearby is the natural extension.
- Fixed order of moves cannot be reported at one passage and suggests no single edit. Leave it out.

### Gaps

- No study found that compares implicit with explicit relations in LLM and human text using a discourse parser.
- No study found on coreference or lexical chains in expository text by models from late 2025 on.
- No study found on repeated paragraph plans *within* one document.
- Reader evidence on discourse structure comes from fiction, essays and chat answers, not from documentation.

## How reliably can overlap and static embeddings find a restatement?

### Takeaway

Not between neighbouring sentences in human prose: precision stays below .4 even at thresholds so strict that they report 6 to 11 of 2,174 pairs. Static embeddings ignore word order and nearly ignore "not", so a high score means "same words", not "same statement". Restatement becomes findable when the pair is fixed by the layout (heading and first sentence, label and item, header and cell, first and last paragraph) and when the test asks what the second part *adds*.

### Cited Findings

**Neighbouring sentences** `[Own, GUM check]`

- Restatement is rare in edited human prose: 60 of 4,620 relations between sentences (1.3%). Among the 2,174 neighbouring pairs it is 39 (1.8%). Elaboration and the joining relations make up 55% of all relations.

| Measure | AUC for restatement | Best precision with 5 or more hits | Recall there |
|--|--|--|--|
| Content-word overlap, share of the shorter sentence | .62 [.52, .72] | .33 at ≥ .9 (6 hits) | .05 |
| Cosine, potion-base-8M | .66 [.56, .75] | .11 at ≥ .8 (9 hits) | .03 |
| Cosine, potion-base-2M | .64 [.54, .73] | .10 at ≥ .8 (31 hits) | .08 |
| Soft carry: for each content word of the second sentence the best cosine to a word of the first, averaged | .66 [.57, .75] | .27 at ≥ .8 (11 hits) | .08 |

- What scores high instead: at soft carry ≥ .6, 58 pairs, of which 11 are list members, 10 elaborations, 8 contrasts, 8 background and 6 restatements. Typical: "When a data set has an even number of values, the median is …" followed by the same sentence for odd numbers.
- Real restatements often share no word: "(6.8+7.2)/2=7. The median is seven." has overlap 0 and cosine .43.
- Cue phrases do not settle it either. Of nine sentences opening "In other words", four carry a restatement label.

**What negation, order and numbers do to static embeddings** `[Own, HEROS check]`

| Change to a sentence | Mean cosine 8M | Mean cosine 2M | Share ≥ .9 (8M) |
|--|--|--|--|
| Main verb negated | .98 | .99 | 98% |
| One word replaced by a synonym | .88 | .88 | 56% |
| One word replaced by a random fitting word | .86 | .86 | 39% |
| One word replaced by its antonym | .83 | .83 | 31% |
| Two unrelated sentences | .15 | .22 | – |

- Single examples, 8M: "enabled / disabled by default" .88; "30 / 60 seconds" .91; "Version 2.4 / 3.1 adds support for sockets" .98; "the client sends a message to the server" with the roles swapped 1.00.
- True paraphrases I wrote in technical wording scored .56 to .69 (8M) and .64 to .76 (2M). A threshold of .9 therefore selects near-copies, including contradictory ones, and misses paraphrases.
- The published HEROS table shows the same for averaged GloVe vectors: .99 for negation against .86 for a synonym. Contextual models trained on question and answer data are no better (negation .91–.98). Models trained on paraphrase or inference data drop to about .69–.84, one small model aside (.90). `[R]` — [HEROS](https://arxiv.org/pdf/2306.05083)
- Contextual general-purpose embeddings reached 59% on a negation benchmark where guessing gives 33%; two older sentence models stayed at 33%. `[R]` — [2504.00584](https://arxiv.org/pdf/2504.00584)

**Alternatives to a cosine**

- For judging whether two texts mean the same, matching sentence by sentence agrees better with people (ρ .61) than one embedding per text (.42), and so do BLEU (.54) and ROUGE-L (.53). `[R]` — [2611.01549](https://arxiv.org/pdf/2611.01549)
- Removing sentences that add nothing new was a TREC task. The authors separate partial overlap (common facts) from complete overlap (the second adds nothing). Symmetric similarity and one-sided overlap came out equal on all four test sets of news sentences (for example F .79 and .79, .61 and .61). `[R]` — [Zhao, Zhang & Ma](https://arxiv.org/pdf/cs/0510054)
- LLM checkers of 27B to 122B parameters find synthetic paraphrased paragraphs when they see one pair at a time: AUC .97–.99, about 81% found at 1% false alarms for the two best. Asked "does the last paragraph add anything?" over the whole context, they flagged 15–77% of normal paragraphs. The authors advise leaving literal repeats to rules. The texts are model reasoning, not documents. `[R]` — [2612.00779](https://arxiv.org/pdf/2612.00779)
- Annotators agree only moderately on which sentence holds a redundancy (κ .48). `[N]`
- Where the pair is fixed, simple word comparison does work: documentation that only repeats the method signature was found with 96% precision and 93% recall. `[N]` — [Khan et al. 2021](https://arxiv.org/abs/2102.08486)

### Inferences

- Do not build "this sentence restates the one before it" on overlap or static embeddings. Human prose has about 2 such pairs per 100, and the tools flag contrasts.
- Use a different test for fixed pairs, **nothing new**: remove from the second part the stopwords, the words of the first part and their close neighbours (word cosine ≥ about .6, to be tuned), and count what is left. Report at 0 or 1.
- Guard every similarity rule with a **difference check**. Stay silent if one side has a negation, number, unit, version, code span or name that the other lacks. This removes the known failures at no cost. It also answers the contrast pairs, whose point is the word that differs.
- Swapped roles cannot be guarded with word lists. Such pairs are rare enough to accept.
- The same guard would improve `recap-echo`, `semantic-content` and `similar-content`.
- `recap-echo` at .85 will mostly find paragraphs with the same vocabulary. Comparing sentence by sentence (the share of the last paragraph's sentences that have a close match in the section) should be more precise than comparing whole paragraphs.

### Gaps

- The GUM figures rest on 39 cases in human text. In LLM text restatement may be more frequent, which would raise precision. GUM has no LLM text.
- No published threshold for restatement with static embeddings was found.
- HEROS sentences are short forum lines.

## Which relations can be defined locally, and what is known about each?

### Takeaway

Pairs fixed by the document tree are the best ground: heading and opening sentence, label and item, header and cell, item and item, introduction and closing. Relations that need to know what the reader knows (missing antecedent, unexplained term) fail even for people.

### Cited Findings

**Heading and section**

- The humanizer guide, GitLab and Red Hat object to a first sentence that only repeats its heading. Humanizer's test: keep a sentence that says something the title does not. `[R]` for [humanizer](https://github.com/blader/humanizer), `[N]` for the others. 13% of human RFC sections repeat all content words of the heading in the first sentence. `[N]`
- Title and body that do not match have been studied for news headlines. Simple similarity performed badly there because of length and vocabulary. `[S]` — [MuSeM](https://arxiv.org/pdf/2010.03617)

**Definite noun phrase without an earlier mention**

- In 33 newspaper articles about 50% of "the …" phrases were new to the text, 18% leaned on something related and 30% repeated a known thing. `[R]` — [Poesio & Vieira 1998](https://arxiv.org/pdf/cmp-lg/9710007)
- The same in GUM's written expository genres: of 6,248 phrases opening with "the" (nested ones counted separately), 43% are new, 18% inferable and 37% given. `[Own]`
- Annotators of machine summaries had a category for exactly this fault, "mentioned for the first time, but the phrasing strongly implies that it must have been introduced previously". Expert agreement on the words was α .25 and crowd agreement .10. A tuned model reached F1 .21, a held-out person .22. Yet it was the coherence error that correlated most with a lower coherence rating (r −.29, p < .05). `[R]` — [SNaC](https://arxiv.org/pdf/2205.09641)

**Pronouns and bare "this"**

- Ambiguous pronouns do measurable harm in requirements. `[N]` — [Frattini et al.](https://arxiv.org/abs/2401.01154)
- A trained classifier finds ambiguous pronouns in requirements with 100% recall and about 60% precision. `[R]` — [TAPHSIR](https://arxiv.org/pdf/2206.10227). Word patterns for vague pronouns are right once in 3 to 4 findings. `[N]` — [Femmer et al.](https://arxiv.org/abs/1611.08847)
- Bare "this" slows reading and makes the referent harder to find, but essays with more of it got higher grades. `[S]` — [Crossley et al. 2017](https://asu.elsevierpure.com/en/publications/that-noun-phrase-may-be-beneficial-and-this-may-not-be-discourse-)
- In GUM's 5,654 written sentences, 78 open with a bare "this" and 62 of them refer to something in the sentence before. `[Own]`

**A term that changes its name**

- No experiment on readers found. Guides ask for one term per thing, and practitioners list "synonym cycling" as a tell. `[N]`; `[R]` — [ZeroSlop](https://github.com/manavmishra/ZeroSlop), [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing)
- No tool found that detects it with embeddings and reports precision. Acrolinx compares with a term list and flags "software update" beside "software upgrade". `[S]` — [Acrolinx](https://www.acrolinx.com/blog/how-a-technical-writing-checker-streamlines-enterprise-documentation). textlint's `no-synonyms` uses a synonym dictionary for Japanese. `[R]` — [README](https://github.com/textlint-ja/textlint-rule-no-synonyms)

**Consecutive sentences of the same shape**

- LanguageTool warns when three sentences in a row begin with the same word. It ignores sentences without end punctuation, so table cells pass. `[R]` — [source](https://github.com/languagetool-org/languagetool/blob/master/languagetool-core/src/main/java/org/languagetool/rules/WordRepeatBeginningRule.java). Users complain about three sentences with "The". `[S]` — [forum](https://forum.languagetool.org/t/three-successive/4293)
- ZeroSlop's script looks for pairs of short sentences with the same frame and swapped content. Its author noted that a specification has the same form ("The free tier includes ten seats. The pro tier includes fifty seats.") and stays silent when the differing part holds a number or a date: "A specification varies a VALUE … The figure varies a CONCEPT." `[R]` — [register.py](https://github.com/manavmishra/ZeroSlop)
- Parallel form is easy to process and pleasing in experiments. `[S]` — [Menninghaus et al. 2015](https://pure.mpg.de/pubman/item/item_2246247_6/component/file_2623589/Menninghaus_2015.pdf). Microsoft requires it in lists. `[N]`

**Claims without support**

- Statistics are among the main reasons why Wikipedia editors ask for a citation. A neural model finds sentences that need one with F1 .90. `[R]` — [Redi et al. 2019](https://arxiv.org/pdf/1902.11116)
- In a benchmark for related-work sections, short unsupported claims can be located, and simple checks for a citation matter more than the model. Missing synthesis cannot be located reliably. `[R]` — [2611.38499](https://arxiv.org/pdf/2611.38499)
- Comparatives without the thing compared: a word-based check was right in about half the cases. `[N]` — [Femmer et al.](https://arxiv.org/abs/1611.08847)

**Closings and recaps**

- Frequent summaries *within* a document that point to the numbered passage helped readers. `[S]` — [van der Meij 2012](https://eric.ed.gov/?id=EJ965702). Previews in technical prose helped as well. `[N]`
- Practitioners object to the closing line that repeats the paragraph as a verdict. `[R]` — [humanizer](https://github.com/blader/humanizer), section 2. No measurement of such lines was found.

**No study found** on: list items that repeat their lead, table cells that repeat their header, two bullets that say the same, a paragraph that would fit elsewhere, headings whose words never return.

### Inferences

- **Definite phrases**: reject. In edited prose, about 6 in 10 phrases with "the" have no earlier mention, and trained people do not agree on which of them are faults.
- **Pronouns**: only one narrow form is worth a try. A sentence opens on bare "This" plus verb and the sentence before is long or holds several statements. The edit is to add a noun.
- **Same shape**: habit rule at most, over three or more sentences, silent if the differing words are numbers, code or names, and silent in steps.
- **Lone paragraph** ("fits elsewhere"): the measure would be the similarity to the own section against the best other section. Short paragraphs give noisy vectors, and cross-topic remarks are often deliberate. Try only as a hint to move a paragraph, with a margin.
- **Heading words never return**: normal for headings such as "Usage", "Notes" or "Caveats", so it needs meaning as well as words and a table of plain headings.

### Gaps

- Precision for all layout relations is unknown until measured on our corpora.
- The reader objections for most of them come from guides and practitioners only.

## What do existing tools do?

### Takeaway

Research tools give document averages. Commercial tools check terms against lists. Slop linters are mostly phrase lists; the relational checks they describe are instructions for a language model. A linter that computes relations on the document tree would be new.

### Cited Findings

- **Coh-Metrix** reports overlap of nouns and arguments between neighbouring sentences, connectives and latent semantic similarity, as document averages. `[S]` — [overview](https://pubmed.ncbi.nlm.nih.gov/15354684/)
- **TAACO** adds overlap between paragraphs, givenness and word2vec similarity. Its authors found word2vec similarity between larger units an important predictor of expert coherence ratings. `[S]` — [TAACO](https://soletlab.asu.edu/taaco/), [TAACO 2.0](https://www.doi.org/10.3758/S13428-018-1142-4)
- **Writer's Diet** colours five word classes by percentage and looks at no relation. `[S]` — [user guide](https://helensword.com/writersdiet-user-guide)
- **Grammarly** checks a document for mixed spellings, dates, capitals, hyphens and acronyms. `[S]` — [VentureBeat](https://venturebeat.com/business/grammarly-can-now-keep-tabs-on-consistent-capitalization-spelling-acronyms-and-more)
- **slop-detector** has two relational rules: a second "Summary" heading in one document, and a code comment of up to six content words that all occur in the next line of code, with a small table of synonyms. `[R]` — [agent-dx](https://github.com/LanNguyenSi/agent-dx/tree/HEAD/packages/slop-detector)
- **textlint's preset for AI writing** covers list formatting, hype words, emphasis, colons and guideline checks, none relational in the sense used here. `[R]` — [README](https://github.com/textlint-ja/textlint-rule-preset-ai-writing)
- **humanizer** and **ZeroSlop** tell a language model to look for headings repeated below, labels that repeat their item, paragraphs with the same sequence of moves, and paragraphs that could be shuffled. `[R]` — [humanizer](https://github.com/blader/humanizer), [ZeroSlop](https://github.com/manavmishra/ZeroSlop)

### Inferences

- The "all content words occur in the neighbour" test of slop-detector is the nothing-new test in its simplest form and a good precedent for headings, labels and cells.
- An optional second stage could pass a flagged *pair* to a language model with one narrow question. The evidence above says pairs work and open questions do not.

### Gaps

- The rules inside Acrolinx and Grammarly are not public.
- No published precision was found for any structural slop rule.

## Rule candidates

### Takeaway

Build the pairs that the layout fixes and test what the second part adds. Try closings, shape and terms as habits with a limit from human documents. Reject everything that guesses at the reader's knowledge or relies on similarity between neighbouring sentences.

### Cited Findings

"Objection" is what is documented: **readers** (measured), **editors** (observed edits), **guides** (advice only). Thresholds without a source are starting points of mine for the measurement, not findings.

| Relation | How to detect it | Evidence | Objection | Expected false alarms | Edit to suggest | Verdict |
|--|--|--|--|--|--|--|
| 1. **Heading echo**: the first sentence adds nothing to its heading | Content words of the first sentence minus heading words and near neighbours; report at ≤ 1 left. Not "the heading's words return", which 13% of human sections do | Same test on signatures 96% precision `[N]` ([Khan](https://arxiv.org/abs/2102.08486)) | Guides; developers for lazy API text | Definitions, very short headings, expected sections | Delete the sentence or start with the fact it announces | **Build** |
| 2. **Label echo**: a list item's text only repeats its bold label, or the item repeats the sentence above the list | Label against rest of the item, nothing-new test; also items whose first words all equal the lead's | Precedent only in guides ([humanizer](https://github.com/blader/humanizer)) | Guides | Glossaries, option lists where the label is a code name | Drop the label or say what the option does | **Build** |
| 3. **Header echo**: cells of a column repeat the header or each other | Cell words ⊆ header words; or one opening of 2+ words in most cells of a column | None found | None found | Reference tables, "yes / no" columns | Move the repeated words into the header | **Build**, low cost |
| 4. **Twin items**: two items of one list say the same | Compare only siblings: content-word overlap or soft overlap high in **both** directions, then the difference check (no number, negation, code or name on one side only) | Overlap is as good as similarity on news ([Zhao](https://arxiv.org/pdf/cs/0510054)); no study on lists | Editors cut redundancy, 18% of edits `[N]` | Parallel options that differ in one word, which the difference check must catch | Merge the two, or name the difference | **Build** if the guard holds |
| 5. **Closing echo**: the last paragraph adds nothing to the opening | Share of closing sentences with a close match in the first paragraph, plus new content words ≤ 2 per sentence; compare by sentence, not whole paragraphs | Human .12, Opus 5 .20, Opus 4 .51 `[N]`; answers without a recap preferred in 61% of pairs `[N]` | **Readers**, in short answers | Long documents, where recaps may help `[S]`; abstracts | Delete it, or end on the last new fact or next step | **Build** for short files, else off |
| 6. **Figure without source**: a number with a claim, and no link, note, table or measurement context in the paragraph | Digit with % or a factor or unit, plus a comparing or finding verb; no link, footnote, code or table in the paragraph or next to it | Statistics are a main reason for citation requests; F1 .90 with a neural model ([Redi](https://arxiv.org/pdf/1902.11116)); fewer attributions in LLM text ([RACE](https://arxiv.org/html/2604.04932)) | Editors (Wikipedia) | Settings, limits, versions, the author's own results | Link the source, or say how it was measured | **Try** |
| 7. **Paragraph closer**: the last sentence repeats the first in general words | Last sentence of a paragraph of 3+ sentences, short, no number, code or name, and soft carry from the first sentence high | Named by guides; restatement is hard to detect (AUC about .65, `[Own]`) | Guides; editors cut exposition | Real conclusions, short paragraphs | Delete it if the paragraph stands without it | **Try** as a habit |
| 8. **Same shape in a row**: 3+ sentences of the same form | Same first two words, or same sequence of function words and similar length; skip lists of steps; silent if the differing words are numbers, code or names | LanguageTool uses three in a row; templates 95% against 38%, but across texts ([Shaib](https://arxiv.org/pdf/2407.00211)) | Readers of fiction; parallelism also pleases `[S]` | Comparisons, specifications, instructions | Merge into one sentence, or use a list or table | **Try** as a habit |
| 9. **Two names for one thing** | Two noun phrases with the same head or a word cosine ≥ about .7, same neighbours, one defined or in a heading, that alternate and never occur in one sentence | No reader experiment; tools use term lists | Guides | Real distinctions ("update" / "upgrade"), broader terms | Use the defined name throughout, or state the difference | **Try**, needs measurement |
| 10. **Bare "This" after a packed sentence** | Sentence opens "This" + verb; the one before has 25+ words or two statements | Slower reading `[S]`; ambiguous pronouns do harm `[N]`; 79% point to the sentence before `[Own]` | **Readers** (reading time) | Most uses are clear | Add the noun: "This limit …" | **Try**, as a hint |
| 11. **Heading not covered**: no word or near neighbour of the heading occurs in its section | No shared content word and best word cosine below about .4 for each heading word; skip plain headings and sections under 40 words | Only studied for news headlines `[S]` | None found | Task headings, metaphors, sections made of code | Rename the heading after what the section says | **Try** |
| 12. **Lost paragraph**: a paragraph closer to another section than to its own | Cosine to the rest of its section against the best other section, with a margin; 40+ words | No study found | None found | Cross-references, summaries | Move it, or say why it is here | **Try** last |
| 13. **Sentence restates the one before** | Overlap, cosine or soft carry between neighbours | Precision < .4 even at the strictest thresholds, AUC .62–.66 `[Own]` | Editors | Contrasts, list-like sentences, elaborations | – | **Reject**; exact and near copies only |
| 14. **Unknown thing with "the"** | First mention with a definite article | 43–50% of such phrases are new; people agree at α .25 ([SNaC](https://arxiv.org/pdf/2205.09641)) | Readers (r −.29) | Most hits | – | **Reject** |
| 15. **Pronoun with several antecedents** | Needs a parser and agreement in number | About 60% precision when trained ([TAPHSIR](https://arxiv.org/pdf/2206.10227)) | Readers `[N]` | – | – | **Reject** without a parser |
| 16. **Short statements without connectives** | Missing connective between short sentences | People do it more than most models ([ACL 2026](https://aclanthology.org/2026.acl-long.1521.pdf)) | None found | Most human prose | – | **Reject** |
| 17. **Comparison without the thing compared** | Comparative without "than" | Right in about half the cases `[N]` | Guides | "earlier", "later", "higher level" | – | **Reject** beyond `bare-comparison` |
| 18. **Even information density, order of moves, paragraph plans** | Language model or discourse parser | Differences only on average | None found | – | No local edit exists | **Reject** |

### Inferences

- Order of work: 1, 2, 4 and 5 share the nothing-new test and the difference check, so one new primitive in the query language would serve all four. A useful form is a key like `:carry` between **any** two nodes that returns the words the second one adds.
- Words should be compared after reducing inflection ("configure", "configures", "configuration"); otherwise the count of new words is too high.
- For 1, 2 and 3, words alone may be enough. Test the embedding step separately and keep it only if it adds correct findings.
- Every candidate should be tested on praised documentation first, since reference pages repeat structure on purpose.

### Gaps

- No candidate has reader evidence from technical documents. The strongest are 5 (chat answers) and 10 (reading time).
- Whether current models (Opus 5 and later) show 1 to 4 more often than people do is unknown from the literature. The measurement on our corpora has to decide.
- Sources not reachable from here: the full texts on Coh-Metrix, TAACO, bare "this" and QuikScan, a 2025 review of cohesion in AI text at MDPI, and the TREC paper by Allan, Wade and Bolivar.
