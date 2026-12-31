# Style guides and prose linters as sources of lint rules

State: December 2026. Scope: English technical and expository prose (documentation, READMEs, design documents, reports, blog posts, pull request descriptions).

Marks used below:

- **[SR]** = known only through a search result; the page itself was not opened.
- **exists** = satz has the rule today (`docs/rules.md`). **writable** = could be written with today's query language (`docs/query.md`); these judgements come from reading the reference, and no query was run. **parser/model** = needs a part-of-speech tagger, a syntax parser or a language model.
- Numbers called "own count" were counted for these notes from the cloned repositories. They are rough.

## What do the guides agree on, where do they contradict each other, and what have linguists refuted?

### Takeaway

The guides agree on short sentences and paragraphs, common words, one term per thing, verbs instead of nominalisations, informative headings, the main point first, and no text about the text. They contradict each other on contractions, the order of condition and instruction, heading form and the exact sentence limit; the blanket ban on the passive is the advice with the weakest support.

### Cited Findings

#### What each guide says

- **ISO 24495-1:2023** has four principles: readers get what they need (relevant), can find it, can understand it, can use it. [IPL Federation, SR](https://www.iplfederation.org/the-iso-plain-language-standard-part1). Its third principle has headings on familiar words, clear sentences, concise sentences, clear paragraphs, images, tone and cohesion. [DIN table of contents, SR](https://www.din.de/de/mitwirken/normenausschuesse/nat/veroeffentlichungen/wdc-beuth:din21:370015899/toc-3456451/download)
- Of roughly 485 ideas in ISO 24495-1 only about 7% concern word choice, and sentence length is left to each country. [Our Languages blog, Government of Canada, SR](https://our-languages.canada.ca/en/blogue-blog/iso-langage-simple-plain-language-eng)
- **GOV.UK**: paragraphs of at most 5 sentences; split sentences over 25 words; active voice with stated exceptions; "buy" not "purchase"; explain specialist terms at first use; titles up to 65 characters, summaries up to 160. No maximum page length. [GOV.UK content guidance repository](https://github.com/alphagov/govuk-content-publishing-guidance)
- **plainlanguage.gov**: paragraphs of at most 150 words in 3 to 8 sentences, never over 250; one topic each, topic sentence first; one-sentence paragraphs are allowed; no hidden verbs, noun strings or double negatives; the same term for the same thing; subject, verb and object close together; main idea before exceptions; at most 2 to 3 heading levels; no capitals for emphasis. [plainlanguage.gov repository, `_pages/guidelines`](https://github.com/GSA/plainlanguage.gov)
- **ASD-STE100** (Issue 9, January 2025): 53 writing rules and about 900 approved words. At most 20 words per sentence in procedures and 25 in descriptions, 6 sentences per paragraph, 3 words per noun cluster, one instruction per sentence. [Wikipedia: Simplified Technical English](https://en.wikipedia.org/wiki/Simplified_Technical_English)
- A secondary paraphrase of the STE rules adds: one name per item; condition before command; one new fact per sentence; no semicolons; no contractions; a warning starts with the command. It also gives counting rules: a colon ends the lead-in, each list item counts separately, and code, parentheses and hyphenated words count as one word. [SimpleEnglish rule catalogue](https://github.com/AminBlg/SimpleEnglish)
- **Microsoft**: get to the point fast; contractions; sentence-style capitals; at most seven steps per procedure; "to" for "in order to"; no second heading level unless there are at least two topics; avoid two headings in a row without text between them, "but don't insert filler text just to separate the headings". [Microsoft Style Guide mirror (pages dated 2018)](https://github.com/MicrosoftDocs/microsoft-style-guide)
- **Google**: short sentences without a number; name the circumstance before the instruction. [Google: Write for a global audience, SR](https://developers.google.com/style/translation)
- **Red Hat**: every module opens with a short description of 50 to 300 characters that says what and why; no "This topic covers…"; never open with an admonition; headings of 3 to 11 words. [Red Hat supplementary style guide, `structure.adoc`, `grammar.adoc`](https://github.com/redhat-documentation/supplementary-style-guide)
- **GitLab**: no self-referential writing ("This page shows…"); active voice except where awkward; AI-generated text tends to repeat itself, make vague or unverifiable claims, and have the wrong scope. [GitLab documentation style guide](https://github.com/gitlabhq/gitlabhq/blob/master/doc/development/documentation/styleguide/_index.md)
- **Kubernetes**: present tense, active voice, "you" not "we", no "please", no "in order to", no "just/simply/easily", no "currently/new", no idioms, no statements about the future, no bold text to split paragraphs, descriptive link text. [Kubernetes style guide](https://github.com/kubernetes/website/blob/main/content/en/docs/contribute/style/style-guide.md)
- **Rust**: "Everything should have examples"; module documentation gives a high-level summary. [RFC 1574](https://github.com/rust-lang/rfcs/blob/master/text/1574-more-api-documentation-conventions.md)
- **Orwell** (1946): no familiar metaphors, no long word where a short one will do, cut words, active not passive, no jargon, and "break any of these rules sooner than say anything outright barbarous". [Wikipedia: Politics and the English Language](https://en.wikipedia.org/wiki/Politics_and_the_English_Language)
- **Strunk & White**: "omit needless words", active voice, parallelism. [Wikipedia: The Elements of Style](https://en.wikipedia.org/wiki/The_Elements_of_Style)
- **Williams**: chapters on actions, characters, cohesion, emphasis, concision and the framing of documents and sections. [Wikipedia: Style: Lessons in Clarity and Grace](https://en.wikipedia.org/wiki/Style:_Lessons_in_Clarity_and_Grace)
- **Gopen & Swan**: follow the subject with its verb as soon as possible; put what deserves emphasis at the end of the sentence and known information at the start. They say these are not "rules" and may be broken. [The Science of Scientific Writing, SR](https://www.cs.columbia.edu/~djhsu/coms6998-f17/science-of-writing.pdf)
- **Pinker**: separates rules that aid clarity from those based on myths, citing work on grammar and memory load. [Wikipedia: The Sense of Style](https://en.wikipedia.org/wiki/The_Sense_of_Style)
- **Chicago**: has not discouraged split infinitives since 1983 [Chicago Q&A, SR](https://www.chicagomanualofstyle.org/qanda/data/faq/topics/SplitInfinitives/faq0001.html), and has never prohibited a preposition at the end of a sentence. [Chicago Q&A, SR](https://www.chicagomanualofstyle.org/qanda/data/faq/topics/Prepositions/faq0006.html)

#### Contradictions

| Topic | One side | Other side |
|---|---|---|
| Contractions | [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide) uses them | [STE paraphrase](https://github.com/AminBlg/SimpleEnglish) and [Canonical](https://github.com/canonical/documentation-style-guide) forbid them; [GOV.UK](https://github.com/alphagov/govuk-content-publishing-guidance) allows only positive ones, because readers misread "can't" and "don't" |
| Condition and instruction | Condition first: [STE paraphrase](https://github.com/AminBlg/SimpleEnglish), [Google, SR](https://developers.google.com/style/translation) | Main idea before exceptions and conditions: [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov) |
| Headings | No gerunds in titles: [Red Hat Vale package](https://github.com/redhat-documentation/vale-at-red-hat) | "Getting a permit" worked better than "How to…" on every heading; question headings beat noun headings: [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov) |
| "allows you to" | Replace with "lets you": [Docker](https://github.com/docker/docs-toolkit) | "lets you" is also flagged as product-centred: [Red Hat](https://github.com/redhat-documentation/vale-at-red-hat) |
| "This page teaches…" | Banned as self-reference: [GitLab](https://github.com/gitlabhq/gitlabhq) | Used in a recommended example: [Kubernetes](https://github.com/kubernetes/website) |
| Semicolons | Banned: [STE paraphrase](https://github.com/AminBlg/SimpleEnglish) | Rewriting correct semicolons as two sentences did not make machine translations easier to understand: [O'Brien & Roturier 2007](https://aclanthology.org/2007.mtsummit-papers.46.pdf) |
| Sentence limit | 20/25, 25, 30, 32 or 40 words | See the threshold table in the next section |

#### Refuted or weakened advice

- Strunk & White themselves write that the active-voice rule "does not, of course, mean that the writer should entirely discard the passive voice, which is frequently convenient and sometimes necessary". Williams writes that "the passive is often the better choice". Garner lists six cases where the passive is preferred. [Wikipedia: English passive voice](https://en.wikipedia.org/wiki/English_passive_voice)
- About 25% of finite clauses in academic prose are passive and about 15% in news. [Wikipedia, after the Longman Grammar](https://en.wikipedia.org/wiki/English_passive_voice)
- Orwell's own essay uses the passive in about 20% of its constructions, against at most 13% in the periodicals studied. [Wikipedia, after Merriam-Webster's Dictionary of English Usage](https://en.wikipedia.org/wiki/English_passive_voice)
- Pullum argues that Strunk & White misunderstood what a passive is, and criticises their bans on split infinitives and on restrictive "which". [Wikipedia: The Elements of Style](https://en.wikipedia.org/wiki/The_Elements_of_Style)
- Pullum calls Orwell's demand to avoid all familiar phrases "insane and unfollowable". [Wikipedia: Politics and the English Language](https://en.wikipedia.org/wiki/Politics_and_the_English_Language)
- The Chicago Q&A calls the ban on the passive a superstition, but advises against using it to hide who did something. [Chicago Q&A, SR](https://www.chicagomanualofstyle.org/qanda/data/faq/topics/Usage.html?page=11)
- "relieved" in "He was relieved" is an adjective, not a passive. A match on be + participle cannot tell the two apart. [Wikipedia: English passive voice](https://en.wikipedia.org/wiki/English_passive_voice)

### Inferences

- Most of the agreement concerns the document and the paragraph: main point first, one topic, informative headings, no repetition. Existing linters mostly check words and phrases, because those are easy to match. ISO's 7% share for word choice points the same way.
- Contradictory points (contractions, heading form, order of conditions) should be project options or be left out. They should not be defaults.
- "Avoid the passive" belongs in no default error set. The part that survives criticism is narrower: do not hide an agent the reader needs. That needs meaning, not a pattern.
- Do not enforce: split infinitives, prepositions at the end, sentence-initial "And/But", restrictive "which", E-Prime.

### Gaps

- Not opened: the text of ISO 24495-1 (sold by ISO), asd-ste100.org (blocked in this session; Wikipedia and a secondary paraphrase used), pullum.ppls.ed.ac.uk (blocked), developers.google.com (search result only), and the books by Williams, Pinker, Strunk & White and the Chicago Manual. Opening the blocked pages needs their hosts allowed in the session's network settings.
- The Microsoft mirror shows pages dated 2018; the live guide may differ.
- No source found that counts how many guides share each rule.

## Which rules do the linters ship, which carry thresholds, and where do the thresholds come from?

### Takeaway

Linters ship mostly phrase lists and regular expressions, plus a few counters. Sentence limits run from 20 to 40 words; those with a stated origin come from another style guide (STE, IBM), and no linter gives a measurement as its reason.

### Cited Findings

#### Packages

- **Vale Google** (about 50 rules): Passive, Will, We, FirstPerson, Latin, Parens, Semicolons, OxfordComma, Headings, LinkText, Jargon, Timeless, Anthropomorphism, ExcessiveClaims, CodeOmissions, Placeholders, AltText and others. Its rule comments hold counts on a corpus of 950 files. [vale-cli/Google](https://github.com/vale-cli/Google)
  - ExcessiveClaims: "never/always/ensure" made up 125 of 142 hits and were usually legitimate instructions, so they were removed. What remains: best (not "best practices"), simplest, fastest, guarantee.
  - Timeless: adding "now" and "new" raised hits from 14 to 117. Kept: currently, latest, soon.
  - Anthropomorphism: wants/knows/thinks gave about 8 false alarms for 2 real hits. Kept: sees, tells.
  - Jargon: "solution", "support" and "workload" accounted for every hit and were dropped.
- **Vale Microsoft**: 57 rules, among them SentenceLength (30), Wordiness, Adverbs, Passive, Contractions, HeadingPunctuation, Vocab. [vale-cli/Microsoft](https://github.com/vale-cli/Microsoft)
- **write-good**: passive, doubled word, sentence-initial "so", "there is", weasel words, adverbs, wordy phrases, clichés, E-Prime (off by default). It calls itself a "naive linter". [btford/write-good](https://github.com/btford/write-good)
- **proselint**: 121 rule files in the Vale port, mostly usage, redundancy, clichés, hedging and jargon. Its principle: "Better to say nothing than to say the wrong thing". [amperser/proselint](https://github.com/amperser/proselint)
- **alex** and **Joblint**: insensitive or condescending wording, and job advertisements. alex's Condescending rule is its only one about clarity. [get-alex/alex](https://github.com/get-alex/alex), [vale-cli/Joblint](https://github.com/vale-cli/Joblint)
- **Vale Readability**: seven formulas with fixed limits: ARI 8, Coleman–Liau 9, Flesch–Kincaid 8, Flesch ease 70, Fog 10, LIX 35, SMOG 10. The package names no origin for them. [vale-cli/Readability](https://github.com/vale-cli/Readability)
- **Red Hat**: SentenceLength 32 and SelfReferentialText, both attributed to IBM's style guide; ReadabilityGrade 9; ProductCentricWriting; Conjunctions; NoGerundsInTitles; SimpleWords; RepeatedWords. [vale-at-red-hat](https://github.com/redhat-documentation/vale-at-red-hat)
- **GitLab**: SentenceLength 25, HeadingContent (How it works, Limitations, Overview, Use cases, Important notes), HeadingDepth, SelfReferential, Simplicity, Wordy, UnclearAntecedent (a sentence that starts "This is", "There are"), FutureTense, CurrentStatus, MeaningfulLinkWords, Repetition (error), Uppercase. ReadingLevel reports a score for every file for a quarterly audit; it does not gate. [GitLab `gitlab_base`](https://github.com/gitlabhq/gitlabhq/tree/master/doc/.vale/gitlab_base)
- **Docker**: Avoid (easily, just, please, powerful, robust, seamlessly, simply, very…), MetaCommentary (worth noting, important to note, keep in mind), PromotionalOpeners ("In today…", "Whether you're…"), GenericCTA. [docker/docs-toolkit](https://github.com/docker/docs-toolkit)
- **Elastic**: Wordiness, Negations, DirectionalLanguage and others. On 592 sampled files one fix removed 14 alerts, all false. [elastic/vale-rules](https://github.com/elastic/vale-rules)
- **Vale Std**: a rule enters only "once it exists in two or more published styles, or has otherwise proven itself". Members include PassiveVoice, SentenceLength (25, from IBM), Latin, Acronyms, OxfordComma. [vale-cli/Std](https://github.com/vale-cli/Std)
- **Vale STE**: rules that count (sentence, step and paragraph length, semicolons, contractions) are errors. Rules that read grammar (passive, tenses, -ing forms, noun clusters) are warnings, "because a part-of-speech tagger is sometimes wrong". A numbered list is read as a procedure. [vale-cli/agent-tools, `skills/ste`](https://github.com/vale-cli/agent-tools)
- **LanguageTool**: long sentences (40 words for English, adjustable), long paragraphs, readability, four nouns in a row, passive, repeated sentence openings, a large redundancy list. The passive rule, the three-noun rule and the Plain English category are off by default. [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool)
- **retext-readability**: warns only if 4 of 7 formulas agree that a sentence is too hard for age 16, and ignores sentences under 5 words. [retextjs/retext-readability](https://github.com/retextjs/retext-readability)
- **textlint**: sentences up to 100 characters by default. [textlint-rule-sentence-length](https://github.com/textlint-rule/textlint-rule-sentence-length)
- **markdownlint**: heading levels rise by one (MD001), no duplicate heading (MD024), one H1 (MD025), no emphasis used as a heading (MD036), a language on each code fence (MD040), first line is a heading (MD041), no empty links (MD042), alt text (MD045). [DavidAnson/markdownlint](https://github.com/DavidAnson/markdownlint)
- **GitHub Docs** enforces structure as errors (heading steps, code language, no generic link text, alt text of 40 to 150 characters, no placeholders). Its list contains no prose-style rule at error level. [GitHub content linter rules](https://github.com/github/docs/blob/main/data/reusables/contributing/content-linter-rules.md)

#### Thresholds and their origin

| Threshold | Who | Stated origin |
|---|---|---|
| 20 words per sentence (procedures), 25 (descriptions) | [STE](https://en.wikipedia.org/wiki/Simplified_Technical_English) | The specification |
| 25 words | [GOV.UK](https://github.com/alphagov/govuk-content-publishing-guidance), [GitLab](https://github.com/gitlabhq/gitlabhq), [Datadog](https://github.com/DataDog/datadog-vale), [Vale Std](https://github.com/vale-cli/Std), [voices](https://github.com/jdkato/voices) | Std names IBM; the others name none |
| 30 words | [Vale Microsoft](https://github.com/vale-cli/Microsoft); [Temporal](https://github.com/temporalio/documentation) raised its limit from 25 to 30 | None |
| 32 words | [Red Hat](https://github.com/redhat-documentation/vale-at-red-hat) | IBM, "Conversational style" |
| 40 words | [LanguageTool](https://github.com/languagetool-org/languagetool) | None |
| 5 or 6 sentences per paragraph | [GOV.UK](https://github.com/alphagov/govuk-content-publishing-guidance), [STE](https://en.wikipedia.org/wiki/Simplified_Technical_English) | None |
| 150 words per paragraph, never over 250 | [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov) | None |
| 3 words per noun cluster | [STE](https://en.wikipedia.org/wiki/Simplified_Technical_English) | The specification |
| 7 steps per procedure | [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide) | "Try to fit all the steps on the same screen" |
| Short description of 50 to 300 characters | [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide) | None |

#### Shared phrases in the word lists

- Own count over 11 lists (Vale Google, Microsoft, write-good, proselint, Red Hat, GitLab, Elastic, Docker, Datadog, retext-simplify, plainlanguage.gov). In 9 lists: utilize. In 8: in order to. In 7: a number of. In 6: eliminate. In 5: due to the fact that, as a means of, at the present time, in a timely manner, in an effort to, in lieu of, in the near future, pertaining to, prior to, until such time as, with the exception of, successfully complete, facilitate, in addition, very. Sources: the repositories linked above and [retext-simplify](https://github.com/retextjs/retext-simplify).
- The lists are not independent. "aircraft → plane" stands in [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov/blob/main/_pages/guidelines/words/use-simple-words-phrases.md), [write-good](https://github.com/vale-cli/write-good), [Red Hat](https://github.com/redhat-documentation/vale-at-red-hat) and [retext-simplify](https://github.com/retextjs/retext-simplify).

### Inferences

#### Catalogue of candidate rules

Rule sets named in the table are the ones linked above, or in the section on AI slop below. The false-alarm column mixes cases recorded by those projects with my own judgement; recorded cases are marked °. "Measured" means that someone published a precision or an effect. The evidence itself is in the section on measurements.

| # | Rule in one sentence | Found in | Match | Threshold | Known false alarms | Measured? | satz |
|---|---|---|---|---|---|---|---|
| 1 | Do not repeat a word by accident ("the the"). | write-good, proselint, GitLab (error), Red Hat, LanguageTool | adjacent equal words | – | "that that", "had had", UI text "Select Select"° | no | writable for a fixed list; a general check may need engine support, since Rust regexps have no backreferences |
| 2 | Keep sentences short. | STE, GOV.UK, GitLab, Datadog, Microsoft, Red Hat, Std, LanguageTool | word count | 20–40 | table rows and list items joined into one sentence° | yes: machine translation, mixed | writable |
| 3 | Keep paragraphs short. | GOV.UK, STE, plainlanguage.gov, LanguageTool | sentence or word count | 5–6 sentences; 150–250 words | narrative and legal text | no | writable |
| 4 | Replace a wordy phrase with its short form. | nearly all guides and linters | phrase list | – | fixed terms, quotations | partly: "in order to" had no effect on translation | writable |
| 5 | Turn a hidden verb back into a verb ("make a decision" → "decide"). | plainlanguage.gov, STE, krishnasunkam | light verb + -tion/-ment/-ance | – | "provide documentation", "perform validation" as names | no | writable with a list |
| 6 | Do not announce that something is noteworthy ("note that", "keep in mind"). | GitLab, Docker, voices, ai-tells, skills | phrase list | – | real warnings | no | partly exists (`signpost`, `salience-flag`); rest writable |
| 7 | Do not describe the document ("This page describes…"). | GitLab, Red Hat/IBM, humanizer, ai-tells | "This page/guide/section" + verb | – | scope statements in specifications; the Kubernetes example° | no | writable |
| 8 | Do not call a task easy ("simply", "easily", "obviously"). | Kubernetes, GitLab, Docker, Microsoft, alex | word list | – | "simple" and "just" in other senses | no | writable |
| 9 | Say in the link text where the link leads. | Google, GitLab, GitHub (error), Canonical, Kubernetes | link text in a list | – | few | no | writable |
| 10 | Do not use a generic heading ("Overview", "How it works"). | GitLab, ai-tells; Microsoft and plainlanguage.gov in principle | heading in a list | – | templates with fixed headings (RFC, KEP) | partly: reader studies on headings | writable |
| 11 | Do not skip heading levels or nest too deeply. | markdownlint, GitHub, GitLab, Kubernetes, plainlanguage.gov | level comparison | depth 3–5 | generated reference pages | no | writable |
| 12 | Put text between two headings; do not create a single sub-heading. | Microsoft, OpenSearch | headings without text; count | 2 sub-headings | reference pages; the fix may be filler text° | no | writable |
| 13 | Do not use a bold line as a heading. | markdownlint, Kubernetes | paragraph that is only bold text | – | labels, notes | no | writable; close to `bold-emphasis` |
| 14 | Give code fences a language, images an alt text, links a target. | markdownlint, GitHub | empty attribute | – | plain output blocks | no | writable |
| 15 | Leave no chat residue or placeholder ("I hope this helps", TODO). | voices, GitHub, Canonical, Google, humanizer | phrase list | – | documents about TODO markers or chatbots | no | writable |
| 16 | Do not stack hedges ("may possibly"). | ai-tells, voices, proselint | two hedges next to each other | 2 | few | no | writable |
| 17 | Name the source of a claim ("studies show", "experts agree"). | no-ai-slop, voices, ai-tells | phrase list, no link in the sentence | – | a citation in the next sentence | no | writable |
| 18 | Do not repeat a passage or section. | GitLab (AI section), ai-tells (experimental) | shingles, embeddings | similarity | templates, parallel reference entries | no | exists (`duplicate-content`, `similar-content`, `semantic-content`, `recap-echo`) |
| 19 | Do not restate the heading in the first sentence. | GitLab, Red Hat, humanizer | shared words, heading and sentence | share of words | definitions ("A pod is…") | near relative: "lazy" documentation, F1 0.95 | writable, approximately |
| 20 | Keep procedures short. | Microsoft | items in an ordered list | 7 | installation guides, ranked lists | no | writable |
| 21 | Write one instruction per step. | STE | commands per sentence | 1 | "Click OK and wait" | only within a parser's total (87% precision) | parser/model; approximation with a list of verbs |
| 22 | Prefer the active voice. | nearly all | be + participle | – | adjectives, fixed phrases ("is deprecated"), unknown agent° | yes: small effects | regexp writable; reliable only with a tagger |
| 23 | Do not start with "There is" or "This is". | write-good, GitLab | sentence start | – | existence statements | no | writable, noisy |
| 24 | Avoid vague pronouns ("this", "it" without a noun). | GitLab, requirements tools | pronoun without a noun | – | most pronouns are clear° | yes: strong effect, low precision | parser/model |
| 25 | Avoid future "will". | Google, Kubernetes, GitLab, Datadog | word | – | declarative technical text° | no | writable, noisy |
| 26 | Avoid words that age ("currently", "soon", "latest"). | Google, Kubernetes, GitLab | word list | – | "now/new" very noisy°; versions named "latest" | no | writable for the short list |
| 27 | Cut intensifiers and vague adverbs. | Microsoft, write-good, proselint, Docker | word list | – | meaningful adverbs | partly: requirements 0.70–0.81 | writable as density |
| 28 | Avoid double negatives. | plainlanguage.gov, Elastic | "not un-", two negations | 2 | logic, security text | single negative words: 1 right in 3–4 | writable for "not un-…" |
| 29 | Break up noun strings. | STE, plainlanguage.gov, LanguageTool, ai-tells | nouns in a row | 3–4 | technical compounds° | yes: mixed | parser/model (tagger) |
| 30 | Explain an acronym at first use. | GitLab, Google, Microsoft, OpenSearch | capitals without "(…)" | 3–5 letters | common acronyms, product names° | no | writable with exceptions, noisy |
| 31 | Use one term per thing. | STE, plainlanguage.gov, Microsoft | known variants | – | real distinctions | no | exists in part (`term-drift`) |
| 32 | Say what a comparison compares with ("significantly faster"). | ai-tells | comparative without "than" | – | "than" in the next sentence | partly: comparatives ≈ 0.5 | writable, noisy |
| 33 | Do not start many sentences the same way. | LanguageTool, ai-tells (experimental) | equal first words | 3 in a row; 30% | lists, parallel instructions | no | writable for a fixed list of words |
| 34 | Vary sentence and paragraph length. | ai-tells (experimental) | coefficient of variation | 0.30 / 0.25 | reference pages | no | exists (`sentence-rhythm`, `paragraph-rhythm`) |
| 35 | Keep the grade level low. | Readability, GitLab, Red Hat, retext | formula | grade 8–9 | technical terms | yes: weak | reject as a gate |
| 36 | No Latin abbreviations. | Google, Kubernetes, Std | word list | – | established usage: 303 cases in one project° | no | writable; house style |
| 37 | Do not write "allows you to". | Red Hat | phrase | – | permissions | no | writable |
| 38 | Open the document with a summary, not an admonition or list. | Red Hat, Kubernetes, Rust | type and length of the first block | 50–300 characters | changelogs, generated files | no | writable in part |
| 39 | Keep subject and verb close together. | plainlanguage.gov, Gopen & Swan | distance in the parse tree | – | – | yes, for legal text | parser/model |
| 40 | Give each paragraph one topic, with the topic sentence first. | plainlanguage.gov, STE, ISO | meaning | – | – | no | parser/model; `disjoint-sentences` and `weak-carry` are proxies |

- Agreement between word lists is weak evidence, because they copy from one another. Agreement between a style guide, a linter with counts and a working project's configuration is stronger.
- A phrase list for satz should start from the phrases that at least 5 lists share, minus words with their own technical sense ("eliminate", "facilitate", "in addition").
- satz calibrates its density rules on human documents. That already gives its thresholds a better basis than the numbers in the table above.

### Gaps

- The Vale versions of IBM's guide and the IBM Style book were not opened; "from IBM" is what Red Hat and Std state.
- Commercial checkers (Acrolinx, Congree, HyperSTE) publish no rule list or precision that could be found.
- The own count of shared phrases depends on a rough expansion of regular expressions and may miss variants.

## Which newer rule sets target AI slop, and what do they add beyond word lists?

### Takeaway

The 2025–2026 rule sets add sentence shapes (contrast formulas, colon reveals, trailing participles, one-line closers), document-level repetition and conversation residue. The best of them check each pattern against text from before language models; none reports a labelled precision.

### Cited Findings

- **tbhb/vale-ai-tells** (v1.37, more than 134 rules, aimed at technical documentation) adds contrast and negation shapes, pseudo-clefts, colon reveals, consequence clauses (", so the X does…"), trailing participles (", leaving…"), summative appositives (", a cost that…"), verdicts ("X is the point"), about 40 figurative verbs, generic and marketing headings, incomplete comparisons, stacked hedges, strings of four nouns, and rules for commit messages. [Repository](https://github.com/tbhb/vale-ai-tells)
- Its method is worth copying. Each pattern is counted on seven bodies of text from before June 2022 (Go and Python standard libraries, PEPs, Go proposals, Rust RFCs, the Go blog, Pro Git), and the counts stand in the rule comments. [Repository](https://github.com/tbhb/vale-ai-tells)
  - "rather than" has about 540 hits and "instead of" about 1,200, so only the variant after a comma is flagged.
  - ", so" has about 5,000 hits, so it is flagged only together with a further condition.
  - A general rule for "all <object>" was judged "unbuildable".
- Its experimental part has counters: sentence-length variation below 0.30 per section, paragraph variation below 0.25, more than 30% equal sentence openings, paragraph overlap above 60%, contraction ratio below 0.10, average sentence over 25 words. The changelog calls these "starting points pending calibration on a larger corpus". [Repository](https://github.com/tbhb/vale-ai-tells)
- **jdkato/voices** (by Vale's author) offers packages per voice: Direct (25 words, Flesch ease at least 50, no hedging, no preamble), Human (tics, openers, closers, at most one dash per paragraph), Claude (at most 3 bold spans, 2 headers and 15 sentences). A builder measures an author's own range. [Repository](https://github.com/jdkato/voices)
- Its argument for a linter over a prompt: a prompt is paid for on every request, a rule only when it is broken. [Vale blog](https://vale.sh/blog/voices)
- **krishnasunkam/vale-ai-tells** adds hidden verbs, triads of abstract nouns, epigram-like contrasts, and file paths or code tokens in running prose. [Repository](https://github.com/krishnasunkam/vale-ai-tells)
- **Agent skills** are instructions to a model, not checks:
  - [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop): smallest effective edit; a "portability test" (would the sentence fit any other subject?); synonym cycling; false insight; vague attribution; recap endings.
  - [blader/humanizer](https://github.com/blader/humanizer): 26 patterns with before/after pairs and "keep" exceptions, including the heading repeated in the first sentence, writing about the document, and one-line closers.
  - [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop): bans all adverbs, the passive, three-item lists and em dashes, and scores five dimensions.
  - [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish): a rule set based on STE.
- **textlint-ja preset-ai-writing** (Japanese) checks bold or emoji list items, hype, emphasis patterns, colons before blocks, redundancy and consistency. [Repository](https://github.com/textlint-ja/textlint-rule-preset-ai-writing)
- **Project guides** now cover this too. GitLab names repetition, vague claims and incorrect scope as typical AI faults [GitLab](https://github.com/gitlabhq/gitlabhq/blob/master/doc/development/documentation/styleguide/_index.md); Docker ships MetaCommentary and PromotionalOpeners. [Docker](https://github.com/docker/docs-toolkit)
- **Shared vocabulary**: across 122 published ban lists, 69 terms are named by at least 8. The most frequent: delve 28, pivotal 27, tapestry 26, vibrant 25, robust 22, intricate 21, crucial 21, realm 20, groundbreaking 20, seamless 18. [SimpleEnglish `evals/slop.tsv`](https://github.com/AminBlg/SimpleEnglish/tree/master/evals)
- The vocabulary moves: "delve" was common in 2023 and early 2024, and dropped off sharply in 2025. [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- **Effect of a rule skill**: SimpleEnglish reports 81.3% fewer linter violations across 9 models. Its own audit says this measures "rule obedience, not what a reader sees", and an 8-line prompt beat the skill with 50 rules on everything a reader sees. [SimpleEnglish results](https://github.com/AminBlg/SimpleEnglish/tree/master/evals/results)
- **Harm to facts**: in the same project, fidelity checks passed 68 of 96 with an early version of the skill, 77 of 96 without a skill, and 81 of 96 with version 3.0.0. [SimpleEnglish results](https://github.com/AminBlg/SimpleEnglish/tree/master/evals/results)

### Inferences

- satz already covers most of the sentence shapes: contrast, cleft, tricolon, participle tail, copula avoidance, signposts, recap, bold and dash habits. New from these sets: summative appositives, consequence clauses, colon reveals, marketing or verdict headings, chat residue, vague attribution, stacked hedges, incomplete comparisons.
- Even the most used ban-list word appears in only 28 of 122 lists. Published lists therefore agree little beyond a small core, and words age. Shapes and repetition are the more durable targets.
- A linter message is safer than an automatic rewrite. The one project that checked facts found that an early rule set damaged them.
- Blanket bans (all adverbs, all three-item lists, all em dashes) will flag ordinary human prose. satz's density approach is the better form.

### Gaps

- No independent precision study of any slop rule set was found. The counts in vale-ai-tells are base rates on human text, not labelled precision.
- The SimpleEnglish results come from the project itself and were not repeated by others.

## Which rules do projects switch off, and why?

### Takeaway

Projects switch off "we", "will", passive, heading case, parentheses, quotes, exclamation marks and E-Prime, mostly because ordinary technical prose sets them off. Other reasons are conflicts with house style, a second rule for the same fault, and pages where any prose rule misfires.

### Cited Findings

Own reading of 33 configurations: 29 `.vale.ini` files plus GitLab, Docker, Grafana and Datadog.

- **Pulumi** gives its reasons in comments [`.vale.ini`](https://github.com/pulumi/docs/blob/HEAD/.vale.ini):
  - Google.Will: "Too noisy on declarative technical prose"; replaced by a rule tied to product names as subjects.
  - Google.Parens: "Vague rule… not actionable".
  - Google.EmDash and Google.OxfordComma: "false-positive rate exceeds signal"; a regexp cannot tell a serial list from an introductory clause.
  - write-good.E-Prime: "Banning all forms of 'to be' is impractical for technical docs".
  - write-good.Passive reports the same finding as the Google rule. Google.Latin had 303 existing cases. 97% of Google.Exclamation hits were in blog posts.
  - First person and future tense are off for blogs.
- **Prefect**: Exclamation, Headings and We "would be helpful in some cases but get really noisy"; Will, Quotes and OptionalPlurals are off too. [`.vale.ini`](https://github.com/PrefectHQ/prefect/blob/HEAD/docs/.vale.ini)
- **Spectro Cloud**: Headings, Parens, Spacing, We, Acronyms, OptionalPlurals off. It pins package versions, because an update raised ThereIs from 40 to 56 findings. [spectrocloud/librarium](https://github.com/spectrocloud/librarium)
- **OpenSearch**: passive, future tense and "simple" off. [documentation-website](https://github.com/opensearch-project/documentation-website)
- **Fluent Bit**: passive, future tense, subjunctive and colons off. [fluent-bit-docs](https://github.com/fluent/fluent-bit-docs)
- **ntc-templates**: E-Prime, alex.Condescending, proselint.Hyperbole and four Microsoft rules off. [ntc-templates](https://github.com/networktocode/ntc-templates)
- **Temporal**: dropped the Google, Microsoft and alex packages for Std and raised the sentence limit from 25 to 30. [temporalio/documentation](https://github.com/temporalio/documentation)
- **CircleCI**: SentenceLength off for port tables, since rows without a full stop join the sentence before. [circleci-docs](https://github.com/circleci/circleci-docs)
- **LangChain**: SentenceLength and Parentheses off on some paths. [langchain-ai/docs](https://github.com/langchain-ai/docs)
- **kernel.org documentation**: both passive rules off, TooWordy and Weasel downgraded. [kernel.googlesource.com, SR](https://kernel.googlesource.com/pub/scm/docs/docsko/korg/+/bfc2d5668a7d3c5d0f4c58830eb06044d2e48cb8/.vale.ini)
- **Own tally** of generic rules turned off across these configurations: Google.We 3, Google.Headings 3; Google.Will, Quotes, Parens, OptionalPlurals and Exclamation 2 each; passive rules in 3 to 4 projects, future tense in 3 or more.
- **GitLab** tells contributors to weigh "the noise it creates", says a rule that is too subjective "cannot be adequately enforced", and raises a rule to error only after existing hits are fixed. [GitLab Vale documentation](https://github.com/gitlabhq/gitlabhq/blob/master/doc/development/documentation/testing/vale.md)
- **proselint** once scored itself with a "lintscore" that punishes false alarms, and dropped the badge in April 2016 until it could be linked to a corpus. [amperser/proselint](https://github.com/amperser/proselint)

### Inferences

- Four causes cover almost every case:
  1. The pattern is normal in technical prose (will, passive, we, parentheses).
  2. The pattern cannot decide the question (Oxford comma, passive versus adjective).
  3. Two rules report the same thing.
  4. The page is not prose: generated reference, tables, changelogs, or style guides that quote bad examples.
- Rules that survive: spelling of terms, doubled words, wordy phrases, link text, heading structure, self-reference, long sentences as a suggestion.
- For satz this suggests:
  - one finding per construct
  - profiles per kind of document (blog, reference, design document)
  - no prose rules in tables
  - a count on human documents before a rule ships
  - an off switch with a reason

### Gaps

- 33 configurations are not a random sample; they were chosen because they are public and known.
- Most projects switch rules off without a reason. Pulumi and Prefect are the exceptions.

## What has been measured: precision, effect on readers, writers' acceptance?

### Takeaway

Checkers with a parser reached 79 to 89% precision; word lists range from 96% (subjective words) to 12% (weak words). Effects on readers are proven for few rules: ambiguous pronouns and centre-embedded clauses do harm, the passive hardly any, and results for simplified English are mixed.

### Cited Findings

#### Precision of checkers

| Checker | Precision | Recall | Note |
|---|---|---|---|
| [SECC, 1995](https://aclanthology.org/www.mt-archive.info/TMI-1995-Adriaens.pdf) | 87% | 93% | Simplified English, full parser, own test suite |
| [Boeing BSEC, reported in the same paper](https://aclanthology.org/www.mt-archive.info/TMI-1995-Adriaens.pdf) | 79% | 89% | Real text, 10 most frequent rules; "missing article" only 32% |
| [Simplified Technical Spanish parser, 2003](https://aclanthology.org/www.mt-archive.info/CLT-2003-Ruiz.pdf) | 87% | 68% | 100 sentences, all error types |
| [Requirements smells, Femmer et al.](https://arxiv.org/abs/1611.08847) | 59% | 82% | Word lists and simple grammar; 616 findings inspected |
| [Paska, requirements, 2023](https://arxiv.org/abs/2305.07097) | 89% | 89% | Syntactic patterns |
| [API documentation smells, length at the 90th percentile](https://arxiv.org/abs/2102.08486) | 97% | 85% | "Bloated" documentation |
| [API documentation smells, similarity to the signature](https://arxiv.org/abs/2102.08486) | 96% | 93% | "Lazy" documentation that only repeats the name |
| [API documentation smells, readability and acronym counts](https://arxiv.org/abs/2102.08486) | 26% | 96% | "Tangled" documentation |

- By word class in Femmer et al.: subjective language 0.96; vague adverbs, loopholes and unverifiable terms 0.70 to 0.81; comparatives and superlatives about 0.5; negative words and vague pronouns right only once in 3 to 4 findings. [arXiv 1611.08847](https://arxiv.org/abs/1611.08847)
- The same paper cites a weak-word detector with 12% precision, whose authors also saw many false alarms for the passive. [arXiv 1611.08847](https://arxiv.org/abs/1611.08847)
- For the API smells, the paper tried five thresholds per measure and reports each on the same data; the rows above are the best ones, so they are optimistic. [arXiv 2102.08486](https://arxiv.org/abs/2102.08486)
- In SECC, 35% of the false alarms came from sentences parsed wrongly. [Adriaens & Macken 1995](https://aclanthology.org/www.mt-archive.info/TMI-1995-Adriaens.pdf)

#### Effect on readers, translation and later work

- **Passive and pronouns**: 25 participants built models from requirements. The passive had only a minor effect. Ambiguous pronouns had a strong one: a 44.6% chance of more wrong associations against 5.2% for fewer. [Frattini et al. 2025](https://arxiv.org/abs/2401.01154)
- **Machine translation**: two studies of English to German compared controlled-language rules. [O'Brien & Roturier 2007](https://aclanthology.org/2007.mtsummit-papers.46.pdf)
  - High impact in both: misspelling, wrong punctuation, sentences over 25 words, personal pronouns without an antecedent in the sentence.
  - No impact in either: the rule on "in order to".
  - Mixed: noun clusters (strong for 3 or more nouns in one study, little for 4 or more in the other) and the passive (3 of 12 rewrites to the active made the output worse).
  - The basis is small. For sentences over 25 words it is 2 of 3 cases in one study and 1 of 3 in the other.
- **Simplified English**: readers understood the harder of two procedures significantly better in Simplified English, non-native speakers most. There was no significant effect for the easier procedure and none on reading time. [Holmback et al. 1996](https://aclanthology.org/www.mt-archive.info/90/CLAW-1996-Holmback.pdf)
- A 1998 thesis found no significant difference for non-native readers. [UBC, SR](https://open.library.ubc.ca/collections/831/items/1.0078187)
- **Headings**: of 48 people, 90% found warranties with headings easiest, though they also found answers without headings. Question headings were faster than noun headings in another study. [plainlanguage.gov, `organize/effective-headings.md`, after Redish](https://github.com/GSA/plainlanguage.gov)
- **Web text**: against promotional text, concise text raised measured usability by 58%, scannable text by 47%, objective wording by 27%, all three by 124%. [Nielsen Norman Group 1997, SR](https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/)
- **Legal text**: centre-embedded clauses hurt recall more than the passive; rare words hurt too. [Martínez et al., SR](https://escholarship.org/content/qt5k09w2td/qt5k09w2td.pdf)
- **Readability formulas**: lowering the score of a text did not raise comprehension. [Government of Canada language blog, SR](https://www.noslangues-ourlanguages.gc.ca/en/blogue-blog/readability-formulas-eng). AHRQ also warns against relying on them. [AHRQ, SR](https://www.ahrq.gov/talkingquality/resources/writing/tip6.html)

#### Writers' acceptance

- At SAP, 8 of 13 testers of a checker for controlled authoring thought it found most errors correctly. They also said that some rules gave too many false alarms, wanted to choose the rules, and asked for clearer help texts with examples. Most would use it once the rules were more accurate. [Lieske et al. 2002](https://aclanthology.org/www.mt-archive.info/Aslib-2002-Lieske.pdf)
- 11 users of a README linter tuned thresholds, rejected wrong fixes, and valued warnings that are local, adjustable and explained. [LintMe, CHI 2026](https://arxiv.org/abs/2603.00331)
- Cochrane authors preferred writing with a checker. [Rossetti & O'Brien 2019, SR](https://doras.dcu.ie/23896/1/Rossetti%20and%20O%27Brien_2019_Translation%20Studies.pdf)
- An Acrolinx presentation says automatic replacement is "generally very difficult because precision needs to be very high". [Lehmann et al. 2012](https://aclanthology.org/www.mt-archive.info/CNL-2012-Lehmann.pdf)

### Inferences

#### Shortlist

Selection: several sources of different kinds agree (guide, linter, working project); the text alone decides; few false alarms are recorded. Apart from the marked measurements, "few false alarms" rests on published configurations and rule comments. satz should count each rule on its own human documents before it ships.

**Presence rules (one hit is a finding)**

1. **Doubled word** (#1). Exceptions: "that that", "had had", text in UI labels.
2. **Wordy phrase with a short form** (#4). Start from the phrases shared by at least 5 lists. The message should claim concision, not better comprehension: "in order to" showed no effect in translation.
3. **Vague link text** (#9): here, click here, this page, read more, link.
4. **Self-reference to the document** (#7): "This page/guide/section/document describes/covers/explains/shows…".
5. **Meta-commentary** (#6): "note that", "it is worth noting", "keep in mind"; join with `signpost` and `salience-flag` so that one phrase gives one finding.
6. **Ease words** (#8): simply, easily, obviously, of course. Leave out "just" and "simple".
7. **Heading structure** (#11, #12, #13): level skipped, two headings without text, single sub-heading, bold line as a heading.
8. **Generic heading** (#10): Overview, Introduction, How it works, Important notes. Off for documents that follow a template.
9. **Chat residue and placeholders** (#15).
10. **Stacked hedges and vague attribution** (#16, #17).
11. **Missing code language, alt text or link target** (#14).
12. **Repeated passage** (#18): exists.

**Counts**

13. **Long sentence** (#2): report single sentences over 40 words, and use a density rule for the share over 25 to 30. Do not count table cells, code or list items as part of the sentence.
14. **Long paragraph** (#3): over 150 words or 6 sentences as a hint, over 250 words as a finding.
15. **Heading restated in the first sentence** (#19): high share of the heading's words in a sentence that adds few others. The "lazy documentation" result shows that this kind of check can be precise.
16. **Long procedure** (#20): more than 7 to 10 steps, as a hint.

**Density or hint only**: intensifiers (#27), hidden verbs (#5), "There is/This is" (#23), currently/soon/latest (#26), passive (#22), incomplete comparison (#32), undefined acronym (#30), "allows you to" (#37).

**Not worth building without a tagger or parser**: noun strings (#29), vague pronouns (#24), subject and verb distance (#39), one instruction per step (#21).

**Reject**: E-Prime; bans on all adverbs, all passives, all em dashes or all lists of three; a readability grade as a gate.

#### Other conclusions

- The two faults with the clearest harm (ambiguous pronouns, centre embedding) are the ones a word list cannot find. That is an argument for a parser or a model as a second stage, not for a noisy regexp.
- A length limit taken from the corpus can be precise: the 90th percentile gave 97% for bloated API documentation. satz's 99th percentile is stricter still.
- Precision of about 80% or more is what parser-based checkers reached. Word lists reach it only if the words are subjective or empty in nearly every context.
- A rule needs a message that explains, a local position and an adjustable limit. Both acceptance studies name these.

### Gaps

- No published precision for Vale packages, write-good, proselint, textlint or alex.
- No measured acceptance rate (share of findings that writers fix) was found for any prose linter.
- No study was found that measures the effect of a prose linter on documentation in a real project.
- Most of the evidence is on requirements, aircraft maintenance, legal text and translation, not on READMEs or design documents. Part of the requirements data is German.
- Several effect studies are known only through search results; see the marks. No precision was measured for these notes.

## Which rules concern the document rather than the word?

### Takeaway

Guides ask for a first paragraph that says what and why, headings that carry information, one topic per paragraph, short procedures, examples and no repetition. Structure and repetition can be checked from the text; topic, order and usefulness cannot, though a few have a cheap approximation.

### Cited Findings

- **Opening**: Red Hat requires a short description of 50 to 300 characters that says what and why, builds on the title without repeating it, and never starts with an admonition. [Red Hat `structure.adoc`](https://github.com/redhat-documentation/supplementary-style-guide)
- **Opening in AI text**: GitLab says not to restate the title or introduction in the first paragraph and not to summarise what was just explained. [GitLab style guide](https://github.com/gitlabhq/gitlabhq/blob/master/doc/development/documentation/styleguide/_index.md)
- **Headings**: Microsoft asks for headings that are as specific as possible, parallel in form, with text between them and at least two per level. [Microsoft `headings.md`](https://github.com/MicrosoftDocs/microsoft-style-guide)
- GitLab flags generic ones and asks to rename them or move the content. [GitLab HeadingContent](https://github.com/gitlabhq/gitlabhq/blob/master/doc/.vale/gitlab_base/HeadingContent.yml)
- **Paragraphs**: one topic each, topic sentence first, varied length. [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov)
- **Procedures**: at most seven steps, one numbered entry per step; short steps in the same place may be combined. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide). One instruction per sentence. [STE](https://en.wikipedia.org/wiki/Simplified_Technical_English)
- **Examples**: "Everything should have examples." [Rust RFC 1574](https://github.com/rust-lang/rfcs/blob/master/text/1574-more-api-documentation-conventions.md)
- **Repetition**: each section should add new information. [GitLab style guide](https://github.com/gitlabhq/gitlabhq/blob/master/doc/development/documentation/styleguide/_index.md). Minimise cross-references, but do not repeat bulky material. [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov)
- **Documentation smells**: bloated, lazy, tangled, fragmented, and overloaded with structural information. Developers rated lazy documentation as the most frequent and most harmful. [arXiv 2102.08486](https://arxiv.org/abs/2102.08486)
- **Detection of those smells**: simple measures worked for bloated (F1 0.90) and lazy (0.95), and poorly for tangled (0.41), fragmented (0.47) and structural overload (0.42). [arXiv 2102.08486](https://arxiv.org/abs/2102.08486)
- **README linting**: LintMe combines programmatic checks with checks by a language model in one rule language. [arXiv 2603.00331](https://arxiv.org/abs/2603.00331)

### Inferences

| Document rule | What text alone can decide | Status in satz |
|---|---|---|
| First sentence says what the thing is | There is a paragraph before the first sub-heading; it has 50 to 300 characters; it is not an admonition, list, badge row or self-reference | approximation writable; meaning needs a model |
| Heading is informative | Not in the generic list; not a single word; 3 to 11 words | writable |
| Headings are parallel | Same form among sister headings (all -ing, all questions) | crude version writable; reliable with a tagger |
| Text between headings, at least two sub-headings | Structure | writable |
| One topic per paragraph | Length; low overlap between neighbouring sentences | length writable; `disjoint-sentences` and `weak-carry` exist; the rest needs a model |
| Steps in order | Sequence words ("first", "then") in an unordered list; number of steps | hint writable; logical order needs a model |
| Has an example | A command or API page without a code block | approximation writable |
| No repeated content | Duplicate, similar and semantically similar blocks; recap endings | exists |
| Heading not restated | Shared words between heading and first sentence | approximation writable |
| Claims have evidence | "studies show", "significantly faster" without a number or link | hint writable; the rest needs a model |

- Document rules are where satz can add most. The Vale packages read here mostly match words, sentences and headings one at a time; satz can compare blocks with each other and already does so for repetition.
- The opening rule and the heading rules address what readers called useful in the heading studies. They also address the GitLab list of AI faults, which contains no single word.
- A model-based second stage fits questions such as "Does the first paragraph say what this is and who needs it?". LintMe shows both kinds of check in one rule set.

### Gaps

- No precision was found for any opening, heading or paragraph-topic rule.
- The heading studies concern warranties and government rules, not software documentation.
- The share of human documents that break the structural rules is unknown. It should be counted on satz's own corpus before defaults are set.
