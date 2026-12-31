# What controlled studies say makes English expository and technical prose easy to read

State of knowledge: December 2026. How to read the labels:

- **Access**: `[R]` = I read the paper itself (arXiv or ACL Anthology). `[S]` = I saw only an abstract or a search-result summary, because the host is blocked from this machine. Numbers marked `[S]` are second-hand and should be checked before they are quoted as fact.
- **Evidence**: **strong** = several studies or one large controlled study agree. **mixed** = studies disagree, or the effect depends on reader, text or measure. **weak** = one small study, a correlation, or a secondary report.
- "Causal" means the feature was manipulated. "Correlational" means it was measured in existing texts.

Three limits apply everywhere. Much of the causal work on connectives and dependency length is on Dutch teenagers. Most sentence-level work uses isolated, constructed sentences. Most essay-quality work is on US students' timed essays, where raters reward display of skill, not ease of use.

## Sentence level: length, structure, voice, nominalization, negation, noun stacks, garden paths, hedges, parentheticals

### Takeaway
Structure hurts more than length. Clauses embedded between a subject and its verb, long dependencies and pronouns with two possible referents have causal evidence against them. Passive voice does not, and advice to shorten sentences or undo nominalizations has produced null results on comprehension in several experiments. No study found supports a precise word limit for adult readers of English expository prose.

### Cited Findings

**Centre-embedding (strong, causal; the best-supported syntactic rule)**
- Contracts hold far more centre-embedded clauses, low-frequency words and passives than nine baseline genres. Excerpts written with these features were recalled and understood less well than plain versions with the same meaning (N=184). Centre-embedded clauses lowered recall more than the other features, and passive voice had a weaker effect than centre-embedding and rare words. `[S]` — [Martínez, Mollica & Gibson 2022, Cognition](https://www.sciencedirect.com/science/article/pii/S0010027722000580); same ordering of centre-embedding above passive in 12 excerpt pairs: [Martínez et al. 2021, "What did I sign?"](https://escholarship.org/content/qt5k09w2td/qt5k09w2td.pdf)
- It holds for experts. Across two preregistered experiments with about 105 US lawyers, lawyers also recalled and understood legalese less well than plain versions, and in the second they rated plain contracts equally enforceable and of better overall quality. `[S]` — [Martínez et al. 2023, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC10266064). Press figures: laypeople recalled about 38% of legalese and 45–50% of plain text; lawyers 45% and over 50%. `[S]` — [MIT News](https://news.mit.edu/2023/new-study-lawyers-legalese-0529)
- Double centre-embedding is close to unreadable. In a one-trial-per-person design with sentences shown word by word at 400 ms and 5 s to answer (5,380 data points), human accuracy on hard structures averaged 28.3%, and no structure averaged above 41.7%. The set included double centre-embedding, garden paths and "depth charge" sentences with stacked negations (28.0%). Readers could not look back, so normal reading would probably score higher. `[R]` — [Amouyal et al. 2025](https://arxiv.org/pdf/2510.07141)
- Writers almost never go deep: Karlsson's corpus search found 104 double and 13 triple centre-embeddings in Brown, LOB and other written material. `[S]` — [review in Frontiers in Psychology 2017](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.02268/pdf)

**Dependency length and subject–verb distance (mixed for reading time; moderate for comprehension)**
- Causal: in Dutch texts altered only in syntactic dependency length, longer dependencies lowered cloze comprehension scores in teenagers. `[S]` A smaller eye-tracking study with 47 ninth-graders found longer sentence reading times but no comprehension effect. `[S]` — [Kleijn 2018 dissertation](https://dspace.library.uu.nl/handle/1874/363346), [full text](https://www.lotpublications.nl/Documents/493_fulltext.pdf)
- Correlational, English: with 181 readers and stories built to hold many memory-heavy structures, dependency-locality cost predicted reading time after controls for surprisal. The effect was small: 0.6–1.2 ms per standard deviation for dependency cost, 1.2–1.5 ms per standard deviation for recalling an interrupted structure. 92% of words carry a cost of 1 or less, so only extreme cases matter. Earlier studies on ordinary newswire found null or negative effects. `[R]` — [Shain et al. 2016](https://aclanthology.org/W16-4106.pdf)
- Dependency cost also predicts brain activity in the language network during story listening after controls for surprisal. `[S]` — [Shain et al. 2022, J. Neuroscience](https://pmc.ncbi.nlm.nih.gov/articles/PMC9525168)
- Averages over a sentence or passage are poor measures. In 638 adults, average integration cost and average embedding depth gave no significant correlation with reading ease in most tests. `[R]` — [Gruteke Klein et al. 2026, Computational Linguistics](https://arxiv.org/pdf/2502.11150)
- An adverbial clause that interrupts subject and verb raised go-past reading times in English and Spanish. `[S]` — [Ristic et al. preprint](https://discovery.ucl.ac.uk/10124753/1/Maintenance_cost_in_subject-verb_dependency_preprint.pdf)

**Sentence length (weak as a cause; useful only as a proxy)**
- Five experiments with 1,169 Navy recruits tested revision by "readable writing" rules (familiar words, short direct sentences). With one exception the revisions had no practical effect on comprehension at any reading skill level, and the authors rejected readability formulas as a production criterion. `[S]` — [Duffy & Kabance 1982](https://www.bohrium.com/paper-details/testing-a-readable-writing-approach-to-text-revision/812079882166075392-11152), [technical report](https://apps.dtic.mil/sti/pdfs/ADA114935.pdf)
- 30 Wall Street Journal articles rated by readers: average words per sentence r=0.16 (p=0.39) and maximum words per sentence r=0.09 (p=0.65), neither significant. Verb phrases per sentence correlated **positively** with rated quality (r=0.42, p=0.02), and subordinate clauses leaned the same way (r=0.34, p=0.07). `[R]` — [Pitler & Nenkova 2008](https://aclanthology.org/D08-1020.pdf)
- 2,634 machine-translated sentences: fluency fell slightly with sentence length (r=−0.13), noun phrase length (−0.12), distance between verb phrases (−0.12) and tree depth (−0.11). All are weak, and noun phrase length does as much as sentence length. `[R]` — [Chae & Nenkova 2009](https://aclanthology.org/E09-1017.pdf)
- Thresholds in the literature rest on very small samples: 15–17 words from 37 tenth-graders in Tartu `[S]` ([Mikk 2008](https://www.bohrium.com/paper-details/sentence-length-for-revealing-the-cognitive-load-reversal-effect-in-text-comprehension/811926537258401793-11575)) and 16–20 words from 21 screen-reader users, who scored 85.7% on average `[S]` ([web readability study](https://www.academia.edu/83424003/Impact_of_Sentence_Length_on_the_Readability_of_Web_for_Screen_Reader_Users)). In the second, 10–15 words did not beat 16–20.
- The popular table "8 words = 100% comprehension, 14 words = 90%, 43 words = under 10%" is credited to the American Press Institute. I found no primary source, and pages that repeat it cite each other. `[S]` — [Wylie](https://www.wyliecomm.com/how-long-should-a-sentence-be/), [PRSA](https://prsay.prsa.org/?p=217)
- Human editors who simplified news articles cut mean sentence length from 20.8 to 16.9 words along with rarer words and surprisal. The bundle saved 12 ms per word for native readers (reliable speed gain in 42% of them) and 32 ms for non-native readers (69%). The share due to sentence length was not isolated. `[R]` — [Gruteke Klein et al. 2026](https://arxiv.org/pdf/2502.11150)

**Passive voice (strong evidence against a general ban)**
- Reading: four self-paced reading experiments found passives read **faster** than actives. Lower accuracy for passives in some tests was put down to memory during the question task. `[S]` — [Paolazzi et al. 2019](https://eprints.whiterose.ac.uk/id/eprint/145484/). In German, 83.5% accuracy for passives against 86.1% for actives (n=34), not significant. `[S]` — [Grillo et al.](https://eprints.whiterose.ac.uk/132429/1/German_Passives_pre_final_draft.pdf)
- Scientific prose: fully active reports against versions with 42% passive verbs gave no difference in reading speed or comprehension. `[S]` — [Rhodes 1997](https://digital.lib.washington.edu/researchworks/items/214d8593-77d9-40e8-b735-d92d83fca1c4). Health students answered questions on active and passive biomedical text equally well and rated passive sentences as marginally **more** comprehensible. `[S]` — [Millar & Budgell](https://pmc.ncbi.nlm.nih.gov/articles/PMC6417867)
- Software requirements: 25 participants from industry and university built domain models. Passive voice caused more wrong associations in 11.5% of simulated cases and fewer in 10.5%, so no effect. It had a slight effect on missing associations (more in 45%, fewer in 25%). `[R]` — [Frattini et al. 2025, Empirical Software Engineering](https://arxiv.org/pdf/2401.01154). A reanalysis of the 2014 experiment that had condemned passives found the effect not significant. `[R]` — [Frattini et al. 2024](https://arxiv.org/pdf/2402.10800)
- Where it can hurt: when the passive hides an actor the reader needs. An earlier study cited there found passives mostly unproblematic because nearby text supplies the missing agent. `[R]` — [Frattini et al. 2024, citing Krisch & Houdek 2015](https://arxiv.org/pdf/2402.10800)

**Ambiguous pronouns (moderate, causal, and in software text)**
- In the same experiment an "it" with several possible referents caused more wrong associations in 44.6% of simulated cases and fewer in 5.2%, the largest effect in the study. The authors conclude ambiguous pronouns deserve attention and passive voice rarely does. `[R]` — [Frattini et al. 2025](https://arxiv.org/pdf/2401.01154)

**Nominalization (mixed: slows reading, rarely lowers comprehension)**
- 27 students read four authentic Danish texts with target constructions rewritten as style guides advise (nominalizations, passives and others). Eye tracking showed no difference between recommended and discouraged versions. The author suggests cohesion matters more. `[S]` — [Balling 2018, "No Effect of Writing Advice on Reading Comprehension"](https://journals.sagepub.com/doi/abs/10.1177/0047281617696983)
- 40 Italian adults: comprehension at ceiling in all conditions, but reading was easier when events were verbs, active or passive. `[S]` — [Venagli et al. 2025](https://tmalsburg.github.io/ComprehensionWorkshop/abstracts/VenagliEtAl2025)
- A 2026 study reports that nominalizations did not significantly reduce accuracy but affected reading and question answering online. `[S]` — [Frontiers in Language Sciences 2026](https://www.frontiersin.org/journals/language-sciences/articles/10.3389/flang.2026.1912839/pdf)
- One study on technical text found better recall of important ideas with fewer nominalizations. `[S]` — Spyridakis & Isakson 1998, as cited by [Balling 2018](https://research-api.cbs.dk/ws/files/57294517/laura_winther_balling_no_effect_acceptedmanuscript.pdf)

**Negation (strong for a cost in isolation; context removes much of it)**
- Extra difficulty from negation is among the most consistently documented effects in sentence verification, and verification errors are mostly negation errors. When context makes the negated statement expected, negation can be as easy as affirmation. `[S]` — [J. Psycholinguistic Research 2021](https://link.springer.com/article/10.1007/s10936-021-09798-9), [review, PMC3225068](https://pmc.ncbi.nlm.nih.gov/articles/PMC3225068)
- Stacked negation fails outright: "No head injury is too trivial to be ignored" types gave 28.0% accuracy. `[R]` — [Amouyal et al. 2025](https://arxiv.org/pdf/2510.07141)
- Mock jurors could paraphrase only about half of standard jury instructions, and later work blames embedding, passives, nominalizations and multiple negatives together. No separate effect per feature. `[S]` — [Randall & Graf 2014](https://lingandlaw.northeastern.edu/files/2023/05/2014-Randall-Graf-Ling-meet-Legalese.pdf)

**Noun stacks (weak to mixed; depends on the reader)**
- German textbook reading: compounds with three parts slowed only novices reading outside their field, and only in physics texts. Experts did not slow, even outside their field. Few three-part compounds were in the data. Technical terms slowed every out-of-field reader. `[R]` — [Landwehr et al. 2025](https://aclanthology.org/2025.acl-srw.25.pdf)

**Garden paths and optional "that" (moderate, causal)**
- Readers were much faster on sentences with an overt complementizer than on ones without it; part of the gain is clause structure, not ambiguity. `[S]` — [Parsing Temporarily Ambiguous Complements](https://scilit.com/publications/1bd0b511632b4ef7c8d48d6284f3cde7)
- Garden-path comprehension ran from 13.3% to 41.7% under speeded word-by-word display. `[R]` — [Amouyal et al. 2025](https://arxiv.org/pdf/2510.07141)

**Fronted clauses and left-branching (mixed)**
- 80 adults, eye tracking: main clause first is easier early in the sentence, but whether the information is already given matters more for the whole sentence and overrides clause order. `[S]` — [2022 study, Language, Cognition and Neuroscience](https://informahealthcare.com/doi/full/10.1080/23273798.2022.2077971)

**Hedges (mixed; no evidence that hedges as such hurt)**
- Textbook passages with hedges: students who learned most had read hedged versions. Learning was best with few, mild hedges in the second half of the passage and in personal voice. `[S]` — [Crismore & Vande Kopple 1997](https://www.kuwi.europa-uni.de/de/lehrstuhl/ehemalige_professoren/sw2/forschung/hedging/hedging_and_discourse/crismore/index.html), [companion paper](https://www.doi.org/10.1515/9783110807332.83)
- Hedged cancer news raised trust in researchers and left learning unaffected in one line of studies; a hedged COVID preprint story lowered trust. `[S]` — [Jensen, cancer news](https://www.ideals.illinois.edu/items/88817), [Ratcliff et al., COVID](https://summit.sfu.ca/_flysystem/fedora/2024-07/Ratcliff-et-al_Covid-Uncertainty-Disclosure.pdf)

**Parentheticals (weak)**
- In a rating study, lengthening a restrictive relative clause cost far more acceptability than lengthening a parenthetical. Readers seem to set parentheticals aside. This measures acceptability, not comprehension. `[S]` — [Dillon, Clifton & Frazier 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4010231)

### Inferences
- Rule candidates in order of support: (1) a finite clause between subject and verb, warning at one long clause and error at two nested ones; (2) sentence-opening or clause-opening "it/this/they" with two or more matching antecedents; (3) two or more negative elements in one clause, including "un-" and "without"; (4) many words between subject head and verb.
- A subject–verb distance rule should report the outlier in a sentence, never a file average, because the cost sits in rare extreme cases and averages do not predict reading ease.
- Any word limit for sentences is a convention, not a finding. If one is kept, aim it at the tail (for example over 40 words, my number) and pair it with a structural trigger. A long sentence built from coordinated clauses is not shown to be hard.
- A passive-voice rule should fire at most when no agent is named or recoverable, such as in requirements and procedures.
- A nominalization rule has support for speed only. Rank it as a suggestion.
- Do not lint hedges by presence. Several hedges on one claim is a defensible target, but it rests on judgement.
- For noun stacks, start at three nouns or more and exempt a project's own terms.

### Gaps
- No controlled study found that varies sentence length alone in English expository prose for adults and reports a comprehension curve.
- No per-feature effect sizes from Martínez et al.; the papers are on blocked hosts.
- Limaye & Pompian 1991 on nominal compounds and Bostian on active, passive and nominal styles could not be found beyond citations.
- No study found on em dashes or parenthesis counts and comprehension.

## Between sentences: given-new order, overlap, connectives, coherence breaks, reverse cohesion, and what predicts rated quality

### Takeaway
Causal and contrastive connectives help, mainly in hard texts, and additive ones can hurt. Added cohesion helps readers who lack background. Counting overlap or connectives does not predict how good readers judge a text to be, so cohesion indices are weak grounds for a quality score.

### Cited Findings

**Connectives (moderate to strong, causal, and type matters)**
- 794 Dutch adolescents: connectives changed local comprehension but not global comprehension, except in difficult texts. **Contrastive and causal connectives improved comprehension; additive ones reduced it.** The pattern held across reading proficiency and school level. `[S]` — [Kleijn, Pander Maat & Sanders 2019](https://research-portal.uu.nl/en/publications/comprehension-effects-of-connectives-across-texts-readers-and-coh/)
- 141 Dutch eighth-graders, eye tracking: connectives sped up the words after them and shortened rereading, in narrative and expository text alike. `[S]` — [van Silfhout et al. 2015](https://eric.ed.gov/?id=EJ1048378)
- Placing each sentence on its own line slowed reading. Stronger students did not need connectives when the text ran on as normal paragraphs; weaker students gained from them in either layout. `[S]` — [van Silfhout et al. 2014](https://utrecht-main-test.atmire.com/items/1e805102-41ea-47ce-bb5a-873eba481482)
- In technical prose, previews improved literal and inferential comprehension while headings and logical connectives did not (two experiments). A follow-up found signals helped most after two weeks and for higher-level information. `[S]` — [Spyridakis & Standal 1986](https://scilit.com/publications/86bea384f974fa42d039c8e4935552d6), [Part II](https://scilit.com/publications/c3274c4c6815e8f8bf434b3de0a9bf77)

**Cohesion and prior knowledge (mixed; the reverse effect is real in some studies and absent in others)**
- 1996 origin: all middle-school readers recalled more from the coherent science text, but students with high background knowledge did better on deeper understanding with the less coherent one. `[S]` — [McNamara, Kintsch, Songer & Kintsch 1996](https://scilit.com/publications/301a1d52e5db2c321b87abb1d565f76f)
- 2007 limit: with 143 college students, only **less skilled** high-knowledge readers gained from low cohesion. Skilled high-knowledge readers did better with high cohesion. `[S]` — [O'Reilly & McNamara 2007](https://informahealthcare.com/doi/full/10.1080/01638530709336895)
- 2020: 511 high-school students, scenario-based test, no overall cohesion effect and a large effect of prior knowledge. Preprint with preliminary analyses. `[S]` — [McCarthy et al. 2020](https://easychair.org/publications/preprint/4Krz)
- Repairing places where a 1,000-word text forced an inference brought readers' understanding closer to the author's intended structure than the original did. `[S]` — [Britton & Gülgöz 1991](https://www.scilit.net/publications/d49e85c1dc3924eef4702c7270a3c701)

**Given-new order and topic continuity (moderate for local order; weak at text level)**
- Given information first eases the whole sentence and overrides clause order (80 adults). `[S]` — [2022 eye-tracking study](https://informahealthcare.com/doi/full/10.1080/23273798.2022.2077971). The founding account is [Clark & Haviland 1977](https://web.stanford.edu/~clark/1970s/Clark,%20H.H.%20_%20Haviland,%20S.E.%20_Comprehension%20and%20the%20given-new%20contract_%201977.pdf) `[S]`.
- Repeating a **name** for an entity already in focus slows reading compared with a pronoun; the penalty disappears when the antecedent was the object of the previous sentence. It has been found in adults and in nine-year-olds. `[S]` — [Gordon et al. 1999](https://petercgordon.web.unc.edu/wp-content/uploads/sites/17516/2018/08/GordonHendrickLedouxYangLCP1999.pdf), [Eilers et al.](https://www.psych.uni-goettingen.de/de/education/publication-folder/articlereference-2020-06-02-6047193140/@@download/pdf_file/eilers_tiffin-richards_schroeder_xxxx_the_repeated_name_penalty_effect_in_childrens_natural_reading.pdf)

**Which features predict rated quality (moderate, correlational)**
- 30 Wall Street Journal articles, same audience, "how well written is this?": word overlap (r=−0.05), cosine overlap (−0.10) and noun/pronoun overlap (0.09) between neighbouring sentences did not predict quality. Same-subject continuity across two sentences leaned negative (−0.13). None of these was significant. `[R]` — [Pitler & Nenkova 2008](https://aclanthology.org/D08-1020.pdf)
- In the same data the best single predictors were the likelihood of the text's mix of discourse relations (r=0.48), familiar news vocabulary (0.45), verb phrases per sentence (0.42) and text length (−0.37). Explicit connectives alone did not predict quality (0.15). Removing the cohesion features from the full model **raised** accuracy. n=30, so treat sizes as rough. `[R]` — [Pitler & Nenkova 2008](https://aclanthology.org/D08-1020.pdf)
- Student essays: none of 26 Coh-Metrix cohesion indices separated high-rated from low-rated essays or correlated with ratings. `[S]` — [Crossley & McNamara, overview with the 2010 result](https://files.eric.ed.gov/fulltext/ED565450.pdf). What predicted higher scores was rarer words, more varied words and more words before the main verb, all of which make text **harder**. `[S]` — [McNamara, Crossley & McCarthy 2010](https://glotta.ntua.gr/NLP/NLP-PostGrad/2018/State-Of-The-Art-Creative_Writing/Linguistic_Features_of_Writing_Quality.pdf)
- Raters' sense of coherence does track quality (r=0.80) even though the indices do not. Local overlap is often negative and paragraph-level overlap tends to be positive. `[S]` — [Crossley & McNamara, eScholarship](https://escholarship.org/content/qt6n5908qx/qt6n5908qx.pdf)
- One causal test: 35 students' essays were rated higher after expert cohesion edits, and higher again when content was added too. `[S]` — [Crossley & McNamara 2016](https://www.jowr.org/jowr/article/view/657)

### Inferences
- "Use more transitions" is wrong as a general rule. A defensible rule flags a high share of additive openers ("Additionally", "Moreover", "Furthermore", "Also") and never flags "because", "so", "but", "although".
- The current std/cohesion rules measure overlap, which has null or negative links with judged quality in the only news data and in student essays. They can still detect AI text or topic jumps; the message should not claim that low overlap means poor writing.
- The reverse cohesion effect is no reason to leave gaps on purpose: it covers less skilled, high-knowledge readers on deep questions, and a larger later study found nothing. For documentation with mixed readers, explicit links are the safer default.
- A pronoun rule and a term rule pull in different directions. The repeated-name penalty covers one salient referent; the requirements data show that an ambiguous pronoun costs far more than repetition would. Prefer repeating the noun when two candidates exist.

### Gaps
- No meta-analysis of text cohesion with pooled effect sizes found.
- No study found that relates overlap thresholds to comprehension, so any cut-off for `disjoint-sentences` or `weak-carry` rests on corpus percentiles only.
- Effect sizes for Kleijn et al. 2019 were not visible in the abstract.

## Words: frequency, concreteness, jargon, needless complexity, abstract nouns, variety versus consistent terms

### Takeaway
Familiar, short, concrete words are the best-supported lexical feature, both for reading time and for judged ease. Jargon puts lay readers off even when it is defined. I found no evidence that varying terms helps readers, and only weak evidence that consistent terms do.

### Cited Findings

**Frequency, length and predictability (strong)**
- In 638 adults reading original and simplified versions of the same passages, word length, word frequency and surprisal matched or beat the best readability formulas, commercial tools and language models in most tests. Read off the paper's Figure 1, sentence-level correlations with fixation time were about 0.41 for word length, 0.36 for frequency and 0.38 for surprisal, against about 0.28 for Flesch and 0.17 for Flesch-Kincaid. `[R]` — [Gruteke Klein et al. 2026](https://arxiv.org/pdf/2502.11150)
- Causal, Dutch: lowering only lexical complexity raised cloze comprehension (N=786) and eased reading (N=181). The gain was smaller than readability formulas predict. `[S]` — [Kleijn 2018](https://dspace.library.uu.nl/handle/1874/363346)
- Field experiments with more than 30,000 cases at The Washington Post and Upworthy: readers favoured headlines with common words and readable phrasing. `[S]` — [Shulman, Markowitz & Rogers 2024, Science Advances](https://www.hks.harvard.edu/publications/reading-dies-complexity-online-news-consumers-prefer-simple-writing)

**Concreteness (moderate)**
- Across 4,724 English excerpts, word frequency, concreteness and age of acquisition together explained 36% of the variance in human ease ratings, and all three were significant on their own. `[R]` — [Trott & Rivière 2024](https://arxiv.org/pdf/2410.14028)
- Four experiments found concreteness the variable most related to comprehensibility and recall `[S]`; a 1995 study found a separate, additive effect of familiarity `[S]` — [Sadoski, Goetz & Avila 1995](https://www.bohrium.com/paper-details/concreteness-effects-in-text-recall-dual-coding-or-context-availability/812099592496611328-7455). An older regression study found the recall gain was not explained by comprehensibility. `[S]` — [Anderson et al. 1976](https://www.ideals.illinois.edu/items/18112/bitstreams/64808/data.pdf)

**Jargon (strong for lay readers' engagement; mixed elsewhere)**
- N=650: jargon lowered processing fluency and support for new technology. Giving definitions did not remove the penalty; readers rated defined jargon as hard as undefined jargon. The outcome was perception, not tested comprehension. `[S]` — [Bullock et al. 2019](https://pubmed.ncbi.nlm.nih.gov/31354058/), [OSU summary](https://news.osu.edu/the-use-of-jargon-kills-peoples-interest-in-science-politics/)
- Jargon lowers rated comprehensibility of explanations, yet makes **weak or circular** explanations more satisfying. It lowers satisfaction with complete ones. `[S]` — [Cruz & Lombrozo 2025, Nature Human Behaviour](https://cognition.princeton.edu/document/806)
- 21,000 cave-research papers: more jargon in title and abstract went with fewer citations, with a drop once jargon passed 1% of abstract words. Correlational, one field. `[S]` — [Martínez & Mammola 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059506)
- Opposite sign: about 20,000 funded NSF abstracts with fewer common words went with larger grants. `[S]` — reported in [CBC coverage](https://www.cbc.ca/radio/asithappens/as-it-happens-tuesday-edition-1.5985611/say-what-more-jargon-in-a-paper-means-fewer-scientists-will-read-it-study-finds-1.5985613)

**Needless complexity (moderate, small studies)**
- Swapping in needlessly long words lowered judgements of the author's intelligence, carried by processing fluency. In one of the tests the effect missed significance. A blog gives 4.8 against 4.26 on the rating scale; I could not check it. No replication attempt found, failed or successful. `[S]` — [Oppenheimer 2006](https://zendy.io/title/10.1002/acp.1178), [EurekAlert](https://www.eurekalert.org/news-releases/808085)
- The counter-claim that harder text makes readers learn more is not supported for hard-to-read type: 25 papers, 3,135 participants, d=−0.01 for recall and 0.03 for transfer, with longer study time (d=0.52). A later check found errors in at least two entries but left the transfer result standing. `[S]` — [Xie, Zhou & Liu 2018](https://link.springer.com/doi/10.1007/s10648-018-9442-x), [Weissgerber et al. 2021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7854329/)

**Variety versus consistent terms (weak)**
- Raters of student essays reward varied vocabulary. `[S]` — [McNamara et al. 2010](https://glotta.ntua.gr/NLP/NLP-PostGrad/2018/State-Of-The-Art-Creative_Writing/Linguistic_Features_of_Writing_Quality.pdf). That is a judgement of skill, not of ease.
- On documentation, a 1988 study found that word-processing instructions using terms users chose were understood better than the original technical terms, measured on a transfer task. It compared term choice, not consistency. `[S]` — [Human–Computer Interaction 1988](https://informahealthcare.com/doi/abs/10.1207/s15327051hci0302_3)
- A practitioner review looking for research on terminology consistency found little and argued its main gain is for authors. `[S]` — [Pierrot 2017](https://idratherbewriting.com/2017/03/10/effects-of-terminology-consistency-guest-post/)

### Inferences
- Word-level rules have the best ratio of evidence to effort: replace a long, rare word by a common one of the same meaning ("utilize", "facilitate", "commence"). A fixed substitution table is safer than a rarity score, since technical terms are rare by nature.
- "Define your terms" is not a full fix for lay readers. For documentation, flag undefined acronyms, but do not treat a definition as making dense jargon harmless.
- Surprisal is the best single automatic measure of ease found, and small models predict reading at least as well as large ones. It suits an optional semantic rule better than a formula.
- `word-variety` is best presented as an AI signal or a term-drift hint. No comprehension data support a limit on variety or a minimum of it.
- Rarer, more varied words raise essay grades and slow readers. Do not calibrate rules for documentation on essay scores.

### Gaps
- No experiment found that compares one consistent term with synonyms in technical prose and measures comprehension.
- No randomized test of undefined acronyms in documentation or abstracts found beyond a 2007 master's thesis whose result was not visible ([Beres](https://ils.unc.edu/MSpapers/3322.pdf)).

## Layout: headings, lists, bold, tables, chunking, topic sentences, front-loading

### Takeaway
Signals steer attention, and attention is limited. Lists and bold raise memory for the marked items and can lower memory for the text around them. Headings help readers search and outline; their effect on recall is uneven. A stated topic at the start of a paragraph helps.

### Cited Findings

**Lists versus prose (mixed, causal; the clearest trade-off)**
- Five studies on health flyers, direct mail and recipes: bullets improved recall of the listed items in three, and the gain shrank when items were unlike each other. **In two studies bullets lowered recall of the surrounding text.** Readers rated the bulleted versions better. `[S]` — [Jansen 2014, Information Design Journal](https://benjamins.com/catalog/idj.21.2.06jan)
- Over 300 visitors to a site with list-structured text viewed more pages and liked the site more than visitors to a paragraph version. No knowledge result was visible. `[S]` — [Karreman & Loorbach 2007](https://research.utwente.nl/en/publications/afc8c25e-0fe5-4226-8827-8bb7614e613c)
- Medication instructions as lists were understood and recalled better than as paragraphs, and lists narrowed the gap between older and younger adults. Category headers did not hurt comprehension but lowered recall. `[S]` — [medication instruction study](https://scilit.net/publications/2256be8d2f1979a99ffdfd94861197c4)
- No gain: a structured drug label did no better than cohesive prose, or even scrambled prose, for attention and recall. `[S]` — [PMC5779920](https://pmc.ncbi.nlm.nih.gov/articles/PMC5779920)

**Headings (strong for search and outlining; mixed for recall)**
- Four experiments: headings that show hierarchy gave fuller, more accurate outlines; headings that show sequence sped up search. `[S]` — [Lorch, Lemarié & Grant 2011](https://scholars.uky.edu/en/publications/signaling-hierarchical-and-sequential-organization-in-expository-/)
- Signals had no effect when the topic structure was simple and helped recall when it was complex. `[S]` — [Lorch & Lorch 1996](https://scholars.uky.edu/es/publications/effects-of-organizational-signals-on-free-recall-of-expository-te/)
- Density: on screen, a heading about every 200 words did best, every 300 words middling, and every 100 words no better than none. On paper density made little difference. This is a blog's reading of a graph in the paper. `[S]` — [Bartell, Schultz & Spyridakis 2006, via Effortmark](https://www.effortmark.co.uk/good-headings-help-bad-headings-hurt/)
- Multimedia learning meta-analysis: signalling overall d=0.38 over 29 studies. It pools graphics and text. `[S]` — [Alpizar et al. 2020](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/A-meta-analysis-of-signaling-principle-in/99900601052901842)

**Bold and capitals (moderate, causal)**
- Light marking of target statements improved their recall. **Heavy marking did no better than none.** A second experiment with capitals gave the same pattern. `[S]` — [Lorch, Lorch & Klusewitz 1995](https://scholars.uky.edu/en/publications/effects-of-typographical-cues-on-reading-and-recall-of-text/)
- Capitals raised scores on marked content and lowered them on unmarked content; bold did not show that loss. `[S]` — [comparison of capitals and bold](https://informahealthcare.com/doi/abs/10.1080/00140137708931601)

**Topic sentences and front-loading (moderate for topic sentences; weak for front-loading)**
- Technical paragraphs were read faster and recalled better with the topic stated first than with it buried in the middle, and readers took the first sentence as the main idea. `[S]` — Kieras 1978, seen only as summarised in a later review; related experiments are in [Kieras's technical report](https://apps.dtic.mil/sti/pdfs/ADA089910.pdf)
- News in inverted-pyramid order against chronological order: no memory difference and a marginal gain in comprehension. `[S]` — [University of Missouri dissertation](https://mospace.umsystem.edu/items/4f5c3c35-b2a9-4339-bc2f-4672afe32f88)

**Cutting text (strong for removing detail; one industry figure for concision)**
- Summaries beat full textbook chapters on retention at 20 minutes, one week and 6–12 months, on inference questions and on transfer, even when main points in the full text were underlined. A 1982 follow-up separated two causes: spaced rereading of main points, and freedom from distracting detail. `[S]` — [Reder & Anderson 1980](https://www.andrew.cmu.edu/user/reder/publications/80_lmr_jra.html), [1982](https://pubmed.ncbi.nlm.nih.gov/7087784)
- Interesting but irrelevant details lowered learning across 58 studies. `[S]` — [Sundararajan & Adesope 2020](https://news.wsu.edu/2020/03/19/seductive-details-inhibit-learning/). A 2026 meta-analysis (50 studies, 20,883 students) also finds a small negative effect (p=0.018). `[S]` — [EurekAlert on Cheng & Wang](https://www.eurekalert.org/news-releases/1127304)
- A rewrite that was concise (54% of the length), scannable and neutral in tone scored 124% better on a composite usability measure. Industry study, 81 users across three studies, and the rewrite changed several things at once. `[S]` — [Nielsen Norman Group](https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/?region=iberia)

### Inferences
- Lint lists by fit, not by count alone: flag a list whose items are unlike in form or that carries an argument linked by cause or contrast, since bullets drop the connectives that help comprehension.
- When a key statement sits in prose next to a list, readers may miss it. A rule could flag a warning or condition placed directly after a long list.
- Bold needs a density limit. The studies support few marks, not zero marks; the typeset rule that bans bold in running text goes further than the evidence and stands on convention.
- One heading per 100 words or less is a reasonable upper warning on weak evidence.
- "Topic sentence first" is supported, but a linter can test only proxies, such as whether the first sentence shares terms with the rest of the paragraph.
- Preview sentences have better comprehension evidence than headings in technical prose. A ban on all signposting would remove something that works; target empty announcements ("here's the thing"), not previews that name the content.

### Gaps
- No controlled study found on paragraph length and comprehension. One news eye-tracking study reports twice the fixations for one- and two-sentence paragraphs ([Poynter](https://www.poynter.org/news/case-shorter-paragraphs)) `[S]`; fixations are attention, not understanding.
- Wright & Reid 1973 on prose, tables and flowcharts for complex conditions was found only as a citation. The often-repeated claim that tables beat prose for conditions is unverified here.
- No study found on bold run-in labels in list items.
- Effect sizes for seductive details and signalling by cue type were not visible.

## How well do readability formulas hold up against comprehension data?

### Takeaway
They rank texts roughly by school grade and fail at judging whether an edit helps. As targets for revision they have direct evidence against them. Word length and frequency do the useful work.

### Cited Findings
- As a target for editing: five experiments (1,169 readers) found almost no comprehension gain from revising to the rules behind the formulas. `[S]` — [Duffy & Kabance 1982](https://apps.dtic.mil/sti/pdfs/ADA114935.pdf). Reviews of adapted school texts report that writing to a formula can make text harder. `[S]` — [Armbruster et al. 1985](https://files.ascd.org/staticfiles/ascd/pdf/journals/ed_lead/el_198504_armbruster.pdf), [Anderson & Davison](https://www.ideals.illinois.edu/items/15551/bitstreams/54962/data.pdf)
- Against reading behaviour: traditional formulas, modern models, commercial systems (Lexile, TextEvaluator) and frontier language models were all poor predictors of how much an edit eased reading, with no improvement from 1948 to 2025. Nearly all failed to predict rereading. Formulas look better when topic is not controlled, so part of their apparent validity is topic. `[R]` — [Gruteke Klein et al. 2026](https://arxiv.org/pdf/2502.11150)
- Dale-Chall and Coleman-Liau did best among the formulas, probably because they track word length. `[R]` — [same](https://arxiv.org/pdf/2502.11150)
- Against human ratings in five data sets: Flesch and Flesch-Kincaid correlate moderately (Kendall's tau about 0.35–0.58 in four of the five, 0.15–0.32 on scientific summaries). Average sentence length was unstable: −0.25 on one set and +0.40 on another. Raters' stated reasons were mostly wording and terminology; examples and the school level of the topic also came up. `[R]` — [Belem et al. 2025](https://arxiv.org/pdf/2510.15345)
- Among articles for one adult audience, characters per word (r=−0.09) and words per sentence (r=0.16) did not predict quality. `[R]` — [Pitler & Nenkova 2008](https://aclanthology.org/D08-1020.pdf)
- A 2023 formula built on cloze scores from about 2,700 Dutch students uses word frequency, concreteness, clause length and dependency length instead of sentence and word length. `[S]` — [Pander Maat, Kleijn & Frissen 2023](https://research-portal.uu.nl/ws/files/250606646/Pander_Maat_Kleijn_Frissen_2023.pdf). An earlier model with similar features explained 23% of comprehension variance. `[S]` — [Kleijn 2018](https://www.lotpublications.nl/Documents/493_fulltext.pdf)
- Simplification itself works, modestly: 4,563 participants, 31 texts, rewriting by a language model with checks for lost content raised correct answers by 3.9 points overall. Gains were 14.6 points on biomedical papers, 5.5 finance, **3.8 aerospace and computer science**, 3.5 law. Perceived ease rose 0.33 on a five-point scale. `[R]` — [Guidroz et al. 2025](https://arxiv.org/pdf/2505.01980)
- Plain-language medical guidance: 19.8 points more correct answers for one recommendation, 3.9 (not significant) for another. `[S]` — [2023–24 trial](https://researchconnect.buffalo.edu/en/publications/a-multimethods-randomized-trial-found-that-plain-language-version/)

### Inferences
- Do not add a Flesch or grade-level rule. If a score is wanted, report word frequency and clause or dependency outliers.
- The realistic ceiling for good rewriting of technical text is a few points of comprehension for general readers. The larger, more reliable gains are in speed and perceived ease.

### Gaps
- Correlations between classic formulas and comprehension tests in their original validation could not be checked at the source.

## Is there evidence specific to software documentation?

### Takeaway
There is little, and most of it is about content: missing, ambiguous and wrong information matter more to developers than style. The controlled evidence on wording comes down to one line of requirements experiments, where ambiguous pronouns did damage and passive voice did not.

### Cited Findings
- 323 IBM developers and 179 documentation units: the most severe of ten problems were ambiguity, incompleteness and incorrectness. Six of the ten were often called "blockers" that pushed developers to another API. `[S]` — [Uddin & Robillard 2015](https://www.cs.mcgill.ca/~martin/papers/ieeesw2015.pdf)
- 146 practitioners in two surveys on 162 known documentation issues. A secondary source says completeness and being up to date come up often among content problems; percentages were not visible. `[S]` — [Aghajani et al. 2020](https://www.inf.usi.ch/faculty/lanza/PUBS/P/Agha2020a.pdf)
- 21 professional developers: 95.2% said presentation problems in API docs (bloated, tangled, fragmented, "lazy" and excess structural information) hurt their productivity. Small sample from personal contacts, opinion only. `[R]` — [Khan et al. 2021](https://arxiv.org/pdf/2102.08486)
- Controlled wording experiment: ambiguous pronouns led to wrong domain models far more often than passive voice did (44.6% against 11.5% of simulated cases; n=25). `[R]` — [Frattini et al. 2025](https://arxiv.org/pdf/2401.01154)
- Decision record templates: the short Nygard template beat the more detailed MADR on a combined score of comprehension, usability and adoption (33 undergraduates, Cliff's δ=0.64, 95% CI 0.28–0.70, p=0.002). Participants said MADR explained the reasoning better and left less ambiguity. `[R]` — [Nogueira et al. 2026](https://arxiv.org/pdf/2604.27333)
- Code comments: 51 students with well-written, poor or no comments scored about the same on comprehension, though those with good comments **felt** they understood more. `[S]` — [Gothenburg reproduction study](https://gupea.ub.gu.se/handle/2077/77958). In an eye-tracking study with 20 students the effect ran from −30% to +34% depending on the snippet. `[S]` — [Saarland study 2025](https://www.se.cs.uni-saarland.de/publications/docs/APB+25.pdf)
- Observation of developers with an unfamiliar API: some work through the docs in order and others jump between examples; barriers were navigation, structure and search. `[S]` — [Meng, Steinhardt & Schubert 2019](https://sigdoc.acm.org/cdq/how-developers-use-api-documentation-an-observation-study/)
- Minimal manuals: 64 first-year students learned a word processor faster and performed better with a cut-down manual than with a standard one, replicating Carroll et al. and independent of computer experience. `[S]` — [Lazonder & van der Meij](https://research.utwente.nl/en/publications/f811580e-953a-4312-a1ee-9916b3f98e05). The popular "40% less time" figure was not confirmed.
- Controlled language in aircraft maintenance (mixed): Simplified English helped comprehension and finding information in **complex** procedures, with equal task time `[S]` ([Shubert et al. 1995](https://katalog.adlr.link/Record/ai-49-aHR0cDovL2R4LmRvaS5vcmcvMTAuMjE5MC93ZzY5LWQ3NGItNGRsbC0yd2Jr?lng=en)), and most for difficult cards and non-native readers `[S]` ([1996 workcards study](https://researchconnect.buffalo.edu/en/publications/simplified-english-for-aircraft-workcards/)). Two theses found no significant gain for non-native readers `[S]` ([Stewart 1998](https://open.library.ubc.ca/collections/831/items/1.0078187), [Eckert 1997, n=148](https://researchrepository.wvu.edu/etd/8798)).
- Team surveys link documentation quality (clarity, findability, reliability) with 25% higher team performance. Self-reported and correlational. `[S]` — [Google Cloud on DORA 2023](https://cloud.google.com/blog/products/devops-sre/announcing-the-2023-state-of-devops-report?hl=en)

### Inferences
- For a linter on technical prose, ambiguity rules come first: pronouns without a clear referent, undefined terms, missing actors in requirements. Style rules come second.
- Perceived and actual understanding differ in this field, so developer preference surveys cannot stand in for task tests.
- Shorter, task-focused text has support from manuals and templates, at the price of lost reasoning.

### Gaps
- No eye-tracking study found on developers reading prose documentation. Existing work compares code with ordinary prose ([Busjahn et al.](https://ieeexplore.ieee.org/document/7181454/)) `[S]`.
- No controlled study found on README wording, sentence length or list use in developer documentation, or on task success with human against AI-written docs.

## Popular advice with no evidence or evidence against it

### Takeaway
Nine common rules, as usually stated, lack support or have evidence against them. Most have a narrower version that the evidence does support.

### Cited Findings

| Advice | Verdict | Narrower rule that holds | Key source |
|---|---|---|---|
| Avoid the passive | Evidence against | Name the actor when the reader needs it | [Paolazzi et al.](https://eprints.whiterose.ac.uk/id/eprint/145484/) `[S]`, [Frattini et al.](https://arxiv.org/pdf/2401.01154) `[R]` |
| Keep sentences short (8, 14 or 20 words) | No sound source for the numbers; revision to short sentences gave null results | Do not embed clauses between subject and verb | [Duffy & Kabance](https://apps.dtic.mil/sti/pdfs/ADA114935.pdf) `[S]`, [Martínez et al.](https://www.sciencedirect.com/science/article/pii/S0010027722000580) `[S]` |
| Hit a Flesch score | Evidence against as an editing target | Prefer common, short words | [Gruteke Klein et al.](https://arxiv.org/pdf/2502.11150) `[R]` |
| Add transitions | Wrong for additive ones | Mark cause and contrast | [Kleijn et al.](https://research-portal.uu.nl/en/publications/comprehension-effects-of-connectives-across-texts-readers-and-coh/) `[S]` |
| Vary your words | No reader evidence; raises essay grades only | Pronoun for one clear referent, same noun otherwise | [McNamara et al.](https://glotta.ntua.gr/NLP/NLP-PostGrad/2018/State-Of-The-Art-Creative_Writing/Linguistic_Features_of_Writing_Quality.pdf) `[S]` |
| Break text into bullets | Trade-off | Lists for like items; prose for reasoning | [Jansen](https://benjamins.com/catalog/idj.21.2.06jan) `[S]` |
| Cut hedges | No evidence that hedges as such hurt | Few, mild hedges placed where doubt is real | [Crismore & Vande Kopple](https://www.kuwi.europa-uni.de/de/lehrstuhl/ehemalige_professoren/sw2/forschung/hedging/hedging_and_discourse/crismore/index.html) `[S]` |
| Turn nominalizations into verbs | Mixed: faster reading, no reliable comprehension gain | Suggestion only | [Balling](https://journals.sagepub.com/doi/abs/10.1177/0047281617696983) `[S]` |
| Defining jargon makes it fine | Evidence against for lay readers | Replace it where a common word exists | [Bullock et al.](https://pubmed.ncbi.nlm.nih.gov/31354058/) `[S]` |

### Inferences

Ranking of features by how well they justify a lint rule. The grade column is my judgement from the findings above.

| Feature | Grade for a rule | Suggested trigger | Basis for the trigger |
|---|---|---|---|
| Clause between subject and verb | Strong | Any two-deep nesting; one-deep if long | Causal; the length is my choice |
| Ambiguous pronoun | Moderate to strong | Two or more matching antecedents | Causal, software text, n=25 |
| Needlessly rare or long word | Strong | Substitution table | Causal and correlational |
| Two or more negatives in a clause | Moderate | Two negative elements | Causal on constructed sentences |
| Additive connective openers | Moderate | Density | Causal; no threshold in the data |
| Heavy bold | Moderate | Density per paragraph | Causal; no threshold in the data |
| Unlike or argumentative list items | Moderate | Mixed item form; connectives inside items | Causal on items; the test is my choice |
| Irrelevant detail, long text | Strong effect, hard to lint | Repeated content, recaps | Causal |
| Heading density | Weak | Under about 100 words per heading | One study, second-hand |
| Noun stacks | Weak to mixed | Three nouns or more, with an exempt list | Novices only |
| Dropped "that" | Moderate | Clause after "show", "find", "assume" with a noun next | Causal on constructed sentences |
| Sentence length | Weak | Tail only, for example over 40 words | Convention |
| Nominalization | Weak to mixed | Suggestion | Reading time only |
| Passive voice | Against | Only when the actor is missing | Causal nulls |
| Sentence-to-sentence overlap | None for quality | Do not present as quality | Correlational nulls |

### Gaps
- None of the triggers has been tested as a lint rule against reader outcomes. The thresholds marked as my choice need calibration on the project's own corpora.
- Most papers on blocked hosts were seen only as abstracts or search summaries, so their effect sizes are missing. The ones worth reading in full first are Kleijn et al. 2019, Martínez et al. 2022, Jansen 2014, Lorch et al. 1995 and Uddin & Robillard 2015.
