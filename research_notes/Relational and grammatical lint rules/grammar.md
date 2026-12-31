# Grammatical constructions as lint rules

Question: which grammatical constructions separate the prose of current language models from good human prose, which of them do readers or editors object to, and which can be defined over part-of-speech tags or dependency relations?

Marks: **[R]** read in the original. **[S]** seen only as a search extract or abstract. **[local]** measured earlier in this repository. Nothing here was measured on our own corpora for these notes. Numbers from *Deslopper* were read off a figure by eye. Labels are Universal Dependencies (UD) with the spaCy label in brackets where it differs.

## Which constructions do models overuse or underuse?

### Takeaway

The frequency evidence for models from late 2025 on is thin and points at compression: more material hung onto nouns (apposition, postnominal clauses, noun stacks), more verbless sentences, dropped "that", inanimate subjects, and fewer auxiliaries and complement clauses. Older results do not all carry over, and two of the best-known features are mislabelled.

### Cited Findings

**Recent models (late 2025 and later)**

- *Deslopper* compares 43 model datasets (nine Claude versions among them) with eight human ones. Median difference in human standard deviations, same sign in at least 39 of 43 sets: appositions +0.58, sentence fragments +0.45, clausal modifiers of nouns (`acl`) +0.41. Lower in models: variety of sentence openings −0.69, open clausal complements (`xcomp`) −0.58, chains of prepositions −0.55, auxiliaries −0.51, sentences opening with a coordinator −0.37, sentences opening with the subject −0.33, extraposition with "it" −0.16, existential "there" −0.12, possessive markers −0.08. [R] [Deslopper](https://arxiv.org/pdf/2612.41139). It is a preprint. For 39 of the 43 sets the human side comes from other genres, and "fragments" may include list items.
- Nine frontier models all use more inanimate subjects than humans. Most use more stacked nouns and more object relatives without "that", mainly in conversation. [R] [Clark et al. 2026](https://arxiv.org/pdf/2610.29162). Ratios read from its figures earlier: inanimate subjects 4.1–4.6x student essays; relatives without "that" 2.2–2.9x in chat, about 1.0x in essays; stacked nouns 2.8–4.1x in chat, about 1x in essays [local, see `interpretable_features_literature.md`].
- The same paper has a control with fixed content: text translated to Japanese and back. Against that paraphrase, models still overuse inanimate subjects, relatives without "that" and verbs made from nouns, and they *underuse* relatives **with** "that". The authors read this as "a preference for skipping optional words". [R]
- Newer models (2025) writing news leads favour nouns with modifiers, participial phrases at the end ("…crashed, killing all on board") and coordinated nouns. The authors say this adds volume, "not necessarily content". Their grammar is less varied than that of the older models and of the journalists. [R] [Gude et al. 2026](https://arxiv.org/pdf/2605.06030)
- When GPT-5.4, Sonnet 4.6 and Gemini 3.1 Pro rewrite personal stories, causal connectives such as "because" fall (d = −0.47) and abstract nouns rise. [R] [van Nuenen 2026](https://arxiv.org/pdf/2604.22142)
- Contrast in NLP papers, per 1,000 words, ACL 2019 against arXiv 2026: "rather than" 0.134 → 0.993, "X, not Y" 0.049 → 0.201, "not X but Y" 0.097 → 0.126. "instead of" fell from 0.165 to 0.105. [R] [Antithesis study](https://arxiv.org/pdf/2610.10092)
- Mandarin "not X but Y": 2.5 to 9.2 times the human density in five commercial models. Of 307 uses, 52.8% were optional and 1.3% defective. [R, abstract only] [Peng et al. 2026](https://arxiv.org/pdf/2610.22249)

**Older models only (GPT-4o, Llama 3 and earlier)**

- GPT-4o: present participial clauses 5.3x, nominalisations 2.1x, phrasal coordination 1.9x, agentless passives about half. [R] [Reinhart et al., PNAS 2025](https://arxiv.org/pdf/2410.16107)
- Eleven models on RAID: the most overused are subject relatives with "that", contractions, past participles after a noun ("the solution produced by…"), nominalisations and sentence relatives (", which is…"). Underused: concessive clauses and downtoners. Genre explains more than authorship. [R] [Rallapalli et al. 2026](https://arxiv.org/pdf/2604.14111)
- A full grammar parse of news leads, humans against the mean of six models, per 25,000 sentences: double noun-phrase apposition 11 against 5.2, participial clauses 1,736 against 1,116, coordinated adjectives 390 against 625, clauses opening with a conjunction 939 against 2,076. [R] [Zamaraeva et al., ACL 2025](https://arxiv.org/pdf/2506.01407)

**Two labels that mislead**

- Biber feature 29, printed as "'that' clauses as subject" (2.6x in Reinhart et al.), does not count subject clauses. The code selects the token "that" with a dependency containing `nsubj` after a noun: "the dog **that** bit me". [R] [pybiber, `parse_functions.py`](https://github.com/browndw/pybiber); the RAID paper gives the same example. So there is no evidence that models overuse "That X is Y shows…".
- The "clause conjunction fragment" in the grammar-parse study is a full sentence that opens with a conjunction ("But the observation suits him."), so it says nothing about verbless sentences.

### Inferences

- Apposition and participial clauses go in opposite directions in the older and newer studies. Against journalists, older models used *fewer*; against mixed genres, recent models use *more*. A threshold must come from a human corpus of the genre being linted.
- Underuse of auxiliaries, `xcomp`, "there is" and "it is … that" fits the compression picture, but a linter cannot point at a missing construction.
- "Dropped optional words" is the best single description of recent Claude prose. Rules for contact relatives, noun stacks, verbless sentences and long appositives all look at parts of it.

### Gaps

- No published counts for models on: gapping, light verbs, isocolon, sentences ending on their heaviest word, bare abstract subjects, "X is the Y that…", definite noun phrases without an antecedent, clefts. I searched for clefts, light verbs, definites and abstract subjects by name.
- No paper gives Biber features for Opus 5.x, GPT-6 or Gemini 3.x on technical documentation.
- Deslopper's feature table is on a blocked host (deslopper.github.io).

## Which constructions do readers and editors object to?

### Takeaway

Human objection is documented for contrast frames, end-of-sentence participles, "abstract noun of abstract noun", clauses between subject and verb, ambiguous pronouns, and fragments in professional prose. For apposition, contact relatives, noun stacks and postnominal clauses there is only a frequency difference.

### Cited Findings

**Syntax matters to judgements, but nobody has named the feature**

- When expert "slop" labels are predicted from text features, syntax alone does best: AUROC 0.64–0.68, against 0.49–0.50 for vocabulary. The set mixes tag and dependency distributions, tree depth, voice and phrase length, and the paper does not say which one works. [R] [Shaib et al., COLM 2026](https://arxiv.org/pdf/2509.19163)
- Expert detectors cite sentence structure in 35.9% of explanations, and the authors warn that fixating on it causes false positives. [R] [Russell et al. 2025](https://arxiv.org/pdf/2501.15654)
- Professional writers editing model prose: 20% of edits fix "poor sentence structure", 28% awkward word choice. [R] [LAMP, Chakrabarty et al.](https://arxiv.org/pdf/2409.14509)

**Abstract noun + "of" + abstract noun**

- LAMP lists tag patterns that models repeat and writers edit. Share of occurrences edited: `DT NN IN NN CC` ("a mix of pride and") 54%, `IN DT NN IN NN CC` ("with a sense of nuance and") 45%, `DT JJ NN IN PRP$` ("the subtle shift in their") 40%, `NN IN NN CC NN` ("sense of calm and normalcy") 35%, `DT NN IN JJ NN` ("the weight of past grievances") 27%. None occurs in the human seed paragraphs. [R] The models are GPT-4o, Claude 3.5 and Llama 3.1, and much of the text is fiction.

**Participial tails**

- Editors remove -ing tails more often than other text (net −19% and −24%). Of 26 edits read, 14 deleted the tail and 7 gave it a finite verb or its own sentence. SlopBench readers do not quote it more than chance (0.6x). [local, `what_editors_change.md`]
- Wikipedia's editors still list "superficial" -ing analyses, with examples from July 2026. [R] [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

**Contrast**

- Two annotators found 11.5% and 8.3% of the 2026 contrast uses annoying, against 1.6% and 0% in 2019. They rarely picked the same ones (13 of 116). In a scan of about 640 syntactic patterns, few survived correction. Two hold for "annoying to either": a sentence that **opens** with "Rather than" (12% of annoying uses, 2% of legitimate ones) and an **adjective** as the first term ("implicit rather than explicit"; 13% against 3%). [R] [Antithesis study](https://arxiv.org/pdf/2610.10092)
- In a Chinese study with about 242 readers the frame itself cost nothing in ratings. Readers objected when the denied idea was one they had never held: acceptance 69.2% against 84.1%. Five of seven experts deleted the negated clause. [R] [Contrastive negation study](https://arxiv.org/pdf/2612.17367)

**Inanimate subject with a human verb**

- "The pistol injured the cowboy" slows readers at the verb, and much less when subject and verb stand in separate clauses. [S] [Lowder & Gordon](https://www.researchgate.net/publication/269222991). Natural forces are exempt. [S] [follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC4308490/). Familiar metonymy costs less. [S] [review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9363830/)
- Users complain about it by name. Hacker News comments on Opus 5 describe "constantly using inanimate nouns as the subjects" to vary the verb; another commenter answers that inanimate subjects are ordinary English and that only the frequency is odd. [S] [thread](https://news.ycombinator.com/item?id=49296860)
- Scientific prose uses inanimate subjects with active verbs as a norm when the verb names the thing's own function. [S] [study](https://www.researchgate.net/publication/222860315)
- The published count includes ordinary English. I read 150 accepted cases in the authors' validation sample (school essays): 56 are "teach" and 14 "encourage", as in "Community service teaches responsibility". [R] [toolkit](https://github.com/thomashikaru/ai-intelligibility)
- Our own broad pattern, abstract subject + verb of action, was quoted by readers 0.5x as often as chance. Yet of 60 quoted sentences that no rule marked, 13 gave an abstract noun a figurative act. [local]

**Clause between subject and verb; ambiguous pronoun**

- Both are covered in `reader_evidence.md`. Centre-embedded clauses are the best-supported syntactic obstacle. An "it" with several possible referents caused more wrong associations in 44.6% of simulated cases and fewer in 5.2%; the passive had almost no effect. [R] [Frattini et al. 2025](https://arxiv.org/pdf/2401.01154)

**Verbless sentences**

- In Hairston's survey 84 professionals rated 65 sentences, and fragments were among the errors that bothered them most. A 2018 survey of 303 professionals ranks fragments first. [S] [Hairston](https://repositories.lib.utexas.edu/items/1c6f7880-57b2-4963-bb5b-cf51925fc85e), [Gray & Heuser](https://wacclearinghouse.org/docs/jbw/v22n1/gray.pdf). Critics note that asking people to look for errors distorts reading, and that many fragments in good prose pass unnoticed.
- Anthropic's own guide asks Fable 5 for "complete sentences" and says to avoid "arrow chains, hyphen-stacked compounds, or labels you made up earlier". Elsewhere it warns against compressing "into fragments". [R] [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)

**Definite noun phrase without an antecedent**

- Readers need about 181 ms more when the antecedent must be inferred. [S] [Haviland & Clark 1974](https://web.stanford.edu/~clark/1970s/Haviland,%20S.E.%20_%20Clark,%20H.H.%20_What's%20new_%20Acquiring%20new%20information%20as%20a%20process%20in%20comprehension_%201974.pdf). A 2025 study finds that "the" alone does not trigger the inference; relatedness does. [S] [Simons & Rohde](https://escholarship.org/uc/item/4th7k78b)
- Of 228 SlopBench reader reasons, 100 name an "odd or unclear phrase" and 96 a missing link. [local] That fits undefined labels but does not prove it.

**What human editors do to model abstracts**

- Editors mostly substitute (30%), expand (28%) and prune (23%). They restructure least (19%). Their edits raise economy (dz 0.46). [R] [COLM 2026](https://arxiv.org/pdf/2606.15583)

### Inferences

- A construction rule should ask for deletion, substitution or one added word where it can. Editors seldom rebuild a sentence, so a rule whose only fix is "recast this" will be ignored.
- The two contrast patterns are small extensions of rules satz has, and they come with direct evidence of annoyance.
- For inanimate subjects, the useful target is narrow: a noun for an idea or artefact with a verb of feeling, body or conflict. Verbs of reporting, teaching and requiring must be exempt. An earlier word-list version separated nothing on the HAP-E corpus (AUC 0.50), so this rule needs a measured noun-by-verb table before it ships.
- Contact relatives have a causal argument in their favour, since the optional "that" speeds reading (see `reader_evidence.md`, [S]), but no sign that readers notice.

### Gaps

- No study asks readers to judge appositives, contact relatives, verbless sentences or noun stacks *in model prose*.
- Boettger & Moore 2018 was seen only as quoted by others.
- news.ycombinator.com is blocked; those comments come from search extracts.

## Which constructions can be defined over tags and relations?

### Takeaway

About ten can be defined tightly enough to point at one passage. Existing open-source linters already do several of them on a small CPU parser, but none has published a precision figure.

### Cited Findings

- **WritingLint/SlopSift** runs a UD parser as a 15 MB quantised ONNX model, about 21,900 tokens per second and 2.1 ms per sentence. Its `headline-fragment` flags a paragraph's first sentence of 7–32 words with no AUX and no VERB at the root, `conj`, `parataxis`, `ccomp` or `advcl`. `repeated-sentence-frame` needs three sentences and 60% of the paragraph with the same root tag, the same first four tag:relation pairs and similar length. `false-agency` crosses about 20 abstract nouns with about 20 human verbs. On 18 documents a first pass gave 275 findings; the authors kept 12 as defensible and say the false-positive rate is unmeasured. [R] [repository](https://github.com/NikhilVerma/writinglint)
- **proseclean** uses spaCy and WordNet. `literal-verbs` checks each verb's permitted subject classes: it flags "The theorem draws the line" and passes "The study suggests". `first-mention` flags a subject "the" + modifier + noun when the noun has not occurred before, and exempts definitions, dictionary terms, postmodified nouns and words such as "same" or "first"; it is information only. `ambiguous-pronouns` scores the two best antecedents and fires when they are within 5%. No precision numbers. [R] [repository](https://github.com/ayahohner/prose-lint)
- **Clark et al.** define a stacked noun as a connected `compound` group of three or more common nouns, and the contact relative as a relative clause with its own subject, a gapped object and no relativizer. [R] [toolkit](https://github.com/thomashikaru/ai-intelligibility)
- UD facts the definitions depend on. A relative clause on a noun is `acl:relcl`, and one on a whole clause ("…, which was a bad idea") is [`advcl:relcl`](https://github.com/UniversalDependencies/docs/blob/pages-source/_en/dep/advcl-relcl.md). In a copular clause the root is the *predicate noun or adjective* and "is" hangs from it as `cop`, so "no verb at the root" does **not** mean verbless. `appos` also covers brackets and abbreviations ([docs](https://github.com/UniversalDependencies/docs/blob/pages-source/_en/dep/appos.md)). [R]

### Inferences: definitions

`gap(S,V)` counts words between the head noun of the subject and the first of `aux`, `cop` or the verb. "Finite" means a VERB or AUX with `VerbForm=Fin` in the clause.

1. **Clause between subject and verb.** `nsubj`/`nsubj:pass` S left of its head V. The subtree of S contains `acl:relcl`, `acl`, `appos` or `parataxis` to the right of S with a finite verb inside, or an `advcl` of V stands between them; `gap` ≥ about 8. The present `interrupted-sentence` sees only dashes and brackets.
2. **Contrast with an adjective, or opening "Rather than".** (a) Sentence starts with "Rather than"/"Instead of" + VERB or NOUN. (b) An ADJ joined to an ADJ or `VBN` by "rather than" or ", not".
3. **Verbless sentence in a paragraph.** Block is a paragraph with at least two sentences. Sentence has ≥ 3 words and ends in a full stop. Root is not VERB/AUX, has no `cop`/`aux`, and no finite verb in `conj` or `parataxis`. Exempt: a sentence after a question, interjections, a sentence ending in a colon, captions, labels.
4. **Participial tail, any verb.** `advcl` of a finite verb, tagged `VBG`, after a comma, to the right of the verb, no `mark`, no own `nsubj`, reaching the end of the sentence. The bad cases describe the *event* ("…, reducing latency"). A usable proxy is to exempt sentences whose main subject is a person, since "She left, closing the door" describes the subject.
5. **Abstract of abstract.** N1 –`nmod` with `case` "of"→ N2. N1 has "a"/"the". N2 has no determiner or number and has an `amod` or a `conj` noun. Both are in a list of abstract nouns, and N1 is not a word of quantity or kind (*number, set, kind, list, type*).
6. **Personified idea or artefact.** `nsubj` NOUN, not a person, group, animal or natural force; active VERB from a closed list of feeling, wanting, bodily or fighting acts. Exempt reporting and function verbs (*say, show, suggest, mean, assume, require, allow, teach, expect*) and program nouns with their usual verbs (*the server refuses*).
7. **Contact relative after a noun.** `acl:relcl` with an overt `nsubj`, no relative pronoun and no `mark`. Restrict it to clauses whose subject is a full noun phrase, so two noun phrases meet ("the file the parser writes"). "The book I read" is normal English.
8. **Noun stack.** Three or more contiguous common nouns in one `compound` group, counting the parts of hyphenated words. Report a stack once. Exempt proper names and stacks used three times or more as a term.
9. **Commenting appositive at the end.** `appos` after a comma, last in the sentence, headed by a noun with "a"/"an" and carrying `acl:relcl` or `acl`; the noun it explains is not a proper name. Example: "It caches the tree, a choice that costs memory."
10. **Repeated sentence frame.** Three consecutive sentences with the same root tag, the same first four tag:relation pairs and lengths within 30%. Exempt list items and numbered steps.
11. **Ambiguous "it" or "this".** Sentence starts with `nsubj` "it"; the previous sentence has a singular inanimate `nsubj` *and* a singular inanimate `obj`, and neither recurs in the new sentence. For bare "this": the previous sentence has two or more finite clauses.
12. **Term presented as known.** proseclean's `first-mention`, given above.
13. **Crowded abstract subject.** `nsubj` is a nominalisation (*-tion, -ment, -ance, -ity*) and the same clause holds two more. This follows the COLM paper's "abstract-congestion".

### Gaps

- Parser error on technical Markdown is unknown to me. Inline code, identifiers and list items are the likely failure points. In Clark et al. a judge accepted about one in seven parser candidates [local], so a second filter mattered more than the parse.
- Automatic recognition of parallelism is weak: F1 0.40–0.43. [S] [Bothwell et al.](https://arxiv.org/pdf/2312.00100)

## Which style-guide rules can be stated over syntax?

### Takeaway

Besides passives and nominalisations, six rules from the usage books translate directly. Two of them conflict with the evidence.

### Cited Findings

Strunk is the 1918 text. [R] [Elements of Style](https://github.com/obra/the-elements-of-style/blob/main/skills/writing-clearly-and-concisely/elements-of-style.md)

- **Rule 16, keep related words together.** Do not separate subject and verb by a phrase that can move to the front. Strunk *exempts* relative clauses and appositions. The relative pronoun should follow its antecedent: "There was a look in his eye that boded mischief" → "In his eye was a look that boded mischief".
- **Rule 7, dangling participle.** An opening participial phrase must refer to the grammatical subject.
- **Rule 14, no run of loose sentences.** A series of sentences made of two coordinate clauses has "mechanical symmetry and sing-song".
- **Rule 15, parallel form.** Terms joined by *both–and*, *not–but*, *either–or* should be the same part of speech.
- **Rule 18, emphatic words last.** New information belongs at the end.
- **Rule 6, do not break sentences in two.**
- **Garner, noun plague.** More than two nouns in a row become much harder to read. [S] [LawProse](https://www.lawprose.org/garners-usage-tip-of-the-day-noun-plague/)
- **Gopen & Swan.** The verb should follow the subject soon, and the stress position holds what matters. [S] [article](https://www.usenix.org/sites/default/files/gopen_and_swan_science_of_scientific_writing.pdf). The authors deny that this can be a rule. I found no experiment on the stress position. The COLM paper turns these into measures: distance to the subject, subject–verb gap, verb–object gap, old before new. [R]
- **Williams.** Characters as subjects, their actions as verbs; an abstraction can be a character. [S]

### Inferences

- **Subject–verb gap:** Strunk exempts relative clauses, but the reading experiments find the cost in embedded clauses ([Martínez et al. 2022](https://www.sciencedirect.com/science/article/pii/S0010027722000580) [S]). Follow the experiments.
- **Remote relative:** `acl:relcl` with "which"/"that" whose antecedent is not the nearest noun, where the nearest noun agrees with the verb too. The tree says which noun the parser chose, not whether a reader would hesitate, so expect many false alarms.
- **Dangling participle:** opening `advcl` tagged VBG/VBN with no `mark`, and a main subject that is expletive ("it is", "there is") or a main verb in the passive. This narrow form is precise, but I found no evidence that models do it more.
- **Broken parallel form:** compare tags and relations of the two terms after a correlative pair. Parsers often mis-attach these, and nothing suggests models err here. A models-write-too-parallel rule would contradict Strunk's Rule 15.
- **Run of loose sentences:** three consecutive sentences whose root has one `conj` with its own `nsubj` and a `cc`. The evidence on whether models coordinate clauses more is contradictory: GPT-4o does so less than humans (Reinhart et al.), older models do so more than journalists (45 against 105 in the grammar parse).
- **Emphatic end:** no syntax can say what deserves emphasis.

### Gaps

- I had no access to the text of Williams, Garner or Pinker. Their rules are given from search extracts, and Pinker's are left out.

## Constructions from the brief without a case for a rule

### Takeaway

Eight constructions have no evidence of overuse or objection, or cannot be pointed at.

### Inferences

- **Clause as sentence subject** (`csubj`): the only evidence was a mislabelled feature.
- **Broad inanimate subject:** normal in technical prose; readers quote it at half the chance rate.
- **Light verbs** ("make a decision"): sound advice in every usage book, but no sign of overuse. `wordy-phrase` covers the common ones.
- **Isocolon, tricolon:** three-part lists are quoted 0.6–0.7x as often as chance [local], parallel form is recommended, and detection is poor.
- **Possessive chains:** models use slightly fewer possessives.
- **Predicate-noun definition** ("X is the Y that…"; root NOUN with `cop`, "the" and `acl:relcl`): easy to define, no evidence. Definitions in documentation use it properly.
- **Gapping** (`orphan`): no evidence, and parsers handle it badly.
- **Fronted adverbials:** recent models begin with the subject somewhat less often, but fronting is what Strunk and given-before-new advise.
- **Tautology** ("The work is the work"; lemma of `nsubj` = lemma of the root with `cop`): six of 60 unmarked quoted sentences were aphorisms [local]. It is trivial to define and probably too rare to matter.

## Rule candidates

"Habit" means: stay silent until the rate passes the human 95th percentile, then report each place. False-alarm entries are my expectations, not measurements.

| Construction | Definition over POS or UD | Evidence with numbers and source | Do readers object? | Expected false alarms | Edit to suggest | Verdict |
|---|---|---|---|---|---|---|
| Clause between subject and verb | `nsubj` … finite clause in its subtree or an `advcl` … verb; gap ≥ ~8 words | Embedded clauses lowered recall most of all features tested, N=184 ([source](https://www.sciencedirect.com/science/article/pii/S0010027722000580)) [S]; no model count | Yes: worse recall and understanding | Low to medium; short restrictive relatives | Move the clause to its own sentence, or to the front | **build** (extend `interrupted-sentence`) |
| Opening "Rather than"; adjective against adjective | Sentence-initial "Rather than"; ADJ `conj`/`cc` ADJ with "rather than" or ", not" | 12% of annoying against 2% of legitimate uses; 13% against 3% ([source](https://arxiv.org/pdf/2610.10092)) [R] | Yes, two annotators, low agreement | Medium: real technical contrasts | Delete the denied half | **build** (extend `rather-than`, `denied-alternative`) |
| Verbless sentence in running prose | Root not VERB/AUX, no `cop`/`aux`, no finite `conj`/`parataxis`; paragraph of ≥ 2 sentences | +0.45 SD in ≥ 39 of 43 sets ([source](https://arxiv.org/pdf/2612.41139)) [R] | Yes in surveys of professionals [S]; not tested on model prose | Medium: answers, labels, deliberate style, parser errors | Join it to the sentence before, or add the verb | **build**, as habit |
| Noun stack of three or more | Contiguous `compound` group of ≥ 3 NOUN, no PROPN; hyphen parts count | 2.8–4.1x in chat, ~1x in essays ([source](https://arxiv.org/pdf/2610.29162)) [local] | Style guides and Anthropic's guide; slows novices only | High without a term list: "pull request template" | Unpack with a preposition or verb | **build**, once per stack, with term exemption |
| Participial tail, any verb | `advcl` VBG after comma, sentence-final, no `mark`, no own subject | 5.3x in GPT-4o ([source](https://arxiv.org/pdf/2410.16107)) [R]; also favoured by 2025 models [R] | Editors cut it (−19%, −24%); readers do not quote it | Medium: manner and simultaneous action ("ran off, shouting") | Delete, or give it a subject and finite verb | **try** (widen `participle-tail`) |
| Abstract noun of abstract noun | N1 `nmod`(of) N2; N2 bare with `amod` or `conj`; both abstract | 27–54% of occurrences edited ([source](https://arxiv.org/pdf/2409.14509)) [R]; older models, much fiction | Yes, professional writers | High without noun classes: "a list of files and" | Keep the second noun, or name the thing | **try** |
| Personified idea or artefact | Non-person `nsubj` + active verb of feeling, body or conflict; exempt reporting and function verbs | 4.1–4.6x for the broad class ([source](https://arxiv.org/pdf/2610.29162)) [local]; word list alone AUC 0.50 [local] | Mixed: 13 of 60 quoted sentences; broad form 0.5x; user complaints [S] | High unless the table is narrow | Name the person, or state the literal effect | **try**, narrow only |
| Contact relative between two noun phrases | `acl:relcl` with full-NP `nsubj`, no relativizer | 2.2–2.9x in chat, ~1.0x in essays; relatives with "that" underused ([source](https://arxiv.org/pdf/2610.29162)) [R] | Not measured; "that" speeds reading [S] | Low as a match, but often harmless English | Insert "that" | **try**, as habit |
| Commenting appositive at the end | Sentence-final `appos` with "a/an" + `acl(:relcl)`; anchor not PROPN | Appositions +0.58 SD ([source](https://arxiv.org/pdf/2612.41139)) [R]; older models half the journalists' rate [R] | Not measured | Medium: genuine definitions | Own sentence, or cut | **try**, as habit |
| Repeated sentence frame | ≥ 3 sentences in a row with same root tag, first four tag:relation pairs, similar length | Variety of openings −0.69 SD, 41 of 43 ([source](https://arxiv.org/pdf/2612.41139)) [R] | Strunk Rule 14; no reader test | Medium: steps, deliberate comparison | Combine two, or change one opening | **try** |
| Ambiguous "it" or bare "this" | Opening `nsubj` pronoun; previous sentence has two fitting nouns, or two finite clauses for "this" | Wrong associations in 44.6% of cases ([source](https://arxiv.org/pdf/2401.01154)) [R]; no model count | Yes, causal | High: verb meaning often settles it | Repeat the noun | **try** |
| Term presented as known | Subject "the" + modifier + noun; noun unseen, no postmodifier, not a dictionary term | No model count; [proseclean](https://github.com/ayahohner/prose-lint) ships it as information [R] | Indirect: Anthropic's guide on made-up labels [R]; lab results mixed [S] | High: inferable terms | Define it, or use "a" | **try**, off by default |
| Crowded abstract subject | Nominalised `nsubj` + ≥ 2 nominalisations in the clause | Nominalisations 2.1x in GPT-4o ([source](https://arxiv.org/pdf/2410.16107)) [R] | Editing raises economy (dz 0.46) [R]; comprehension unaffected | Medium in technical prose | Make the main action the verb | **try**, low priority |
| Dangling opening participle | Opening `advcl` VBG/VBN, main subject expletive or main verb passive | None for models | Strunk Rule 7; surveys [S] | Low to medium: "using X, it is possible" is accepted | Name the actor as subject | **try**, low priority |
| Sentence relative ", which is…" | `advcl:relcl` with "which", sentence-final | Among the top five in 11 older models ([source](https://arxiv.org/pdf/2604.14111)) [R] | Not measured | Medium | Own sentence starting with a noun | **try**, inside `comma-tail` |
| Noun used as a verb ("gate", "surface") | VERB whose lemma is a noun in ≥ 90% of its uses in a human corpus | Overused against back-translated text with the same content ([source](https://arxiv.org/pdf/2610.29162)) [R] | Not measured | Medium: field terms ("cache", "log") | Use an ordinary verb | **try**; needs a lemma table, no parser |
| Remote relative | `acl:relcl` whose antecedent is not the nearest agreeing noun | None for models | Strunk Rule 16 | High | Move the relative next to its noun | **reject** for now |
| Clause as subject | `csubj` | Mislabelled feature (see above) | None | – | – | **reject** |
| Any inanimate subject + active verb | `nsubj` inanimate, active VERB | 4.1–4.6x [local], but mostly ordinary English [R] | No: quoted 0.5x | Very high | – | **reject** |
| Isocolon, tricolon by tags | `conj` groups with equal tags | Detection F1 0.40–0.43 [S] | No: 0.6–0.7x | High | – | **reject** |
| Light verb + nominalisation | *make/take/give/conduct* + `obj` nominalisation | None | Usage books only | Medium | Use the verb | **reject** as a tell; a word list suffices |
| Possessive chain; gapping; "X is the Y that"; fronted adverbial; emphatic end | `nmod:poss`; `orphan`; NOUN root + `cop` + relative; pre-subject `advcl`/`obl`; none | None, or models use less | None | High | – | **reject** |
