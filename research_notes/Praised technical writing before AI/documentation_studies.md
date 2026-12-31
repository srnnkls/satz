# What empirical studies say about software and technical documentation

State of knowledge: December 2026. How to read the labels:

- **Access**: `[R]` = I read the paper or opened the data (arXiv, ACL Anthology, github.com, huggingface.co). `[S]` = I saw only an abstract, a bibliographic record or a search-result extract, because the host was blocked from this machine. Numbers marked `[S]` are second-hand and need a check against the paper before they are quoted as fact.
- **Evidence**: **strong** = several studies or one large study agree. **mixed** = studies disagree, or the effect depends on reader or task. **weak** = one small study, a correlation, or a secondary report.
- **later** = published after November 2022.
- "Causal" means the property was manipulated. "Correlational" means it was measured in existing documents.

General reading research is in [reader_evidence.md](../Lint%20rules%20for%20readable%20prose/reader_evidence.md). That note already covers headings, lists, readability formulas, Simplified English, code comments and the severity ratings of Uddin & Robillard, so they are only mentioned here.

## 1. What problems do developers report with documentation, with counts?

### Takeaway
Complaints are mostly about content: something is missing, wrong or out of date. Wording and presentation come second in every count found. Broken examples and commands are the largest group that a machine can check.

### Cited Findings

**Counts from artefacts and bug reports**
- 878 artefacts (mailing lists, Stack Overflow, issues, pull requests) gave a taxonomy of 162 issue types. `[S]` — [Aghajani et al. 2019, ICSE](https://2019.icse-conferences.org/event/icse-2019-technical-papers-software-documentation-issues-unveiled). By group: information content ("What") 485, presentation ("How") 255, tools 134, process 81. These counts come from a later paper that cites them. `[R]` — [Silva et al. 2024](https://arxiv.org/pdf/2402.11048). Another citing paper puts out-of-date content at 39% of the content issues. `[R]` — [Tan et al. 2023](https://arxiv.org/pdf/2212.01479)
- Ericsson, customer-facing documents (later): 318 bug reports were purely about documentation, and 101 were sampled. 86 of the 101 were about content and 15 about presentation, 4 of those about readability. Within content: completeness 37, correctness 30, up-to-dateness 19. Wrong code examples were the largest single type (23). 59% of the sample came from wrong command syntax, outdated commands or wrong execution steps, which the authors consider testable by machine. None of the 318 had the top severity, and 299 had the lowest. `[R]` — [Silva, Unterkalmsteiner & Wnuk 2024](https://arxiv.org/pdf/2402.11048) (its abstract gives 35 for missing documentation, its Table II 37)
- Stack Overflow questions that link to TensorFlow tutorials (later, roughly 400 questions): 64.3% arose from examples that were inadequate or did not generalise, 28.0% from ambiguity, 4.2% from incompleteness and mistakes. Coder agreement on question type was kappa 0.77. `[R]` — [Thirimanne et al. 2025](https://arxiv.org/pdf/2505.01939). In this set ambiguity outranks incompleteness, unlike the bug reports above.
- 24 observed installation sessions with novices (later): unclear instructions in 10 sessions and instructions that did not work in 10. A follow-up survey of 144 students supported this. `[R]` — [Salerno et al. 2024](https://arxiv.org/pdf/2404.14637)

**Surveys**
- GitHub Open Source Survey 2017: 93% had met incomplete or confusing documentation, and 60% of contributors rarely or never work on it. `[R]` — [survey site and data](https://github.com/github/open-source-survey). The raw count is 3,559 yes against 263 no (n=3,822). `[R]` — [2017 paper](https://arxiv.org/pdf/1706.02777). The option reads "incomplete or difficult to understand", so the figure cannot be split between the two. **My count** of the 2024 file in the same repository (later): 8,107 yes, 1,017 no, so 88.9% (n=9,124).
- 146 practitioners in two surveys. `[S]` — [Aghajani et al. 2020, ICSE](https://dl.acm.org/doi/10.1145/3377811.3380405). As cited later: practitioners considered 30% of the "What" issue types important and 17% of the "How" types. `[R]` — [Silva et al. 2024](https://arxiv.org/pdf/2402.11048)
- API obstacles: a survey and interviews with more than 440 Microsoft developers found the severest learning obstacles in documentation and learning resources. Five factors mattered: documentation of intent, code examples, matching APIs with scenarios, penetrability of the API, and format and presentation. `[S]` — [Robillard & DeLine 2011](https://www.cs.mcgill.ca/~martin/papers/ese2011.pdf). The earlier survey of 83 developers found that 78% read documentation to learn an API, 55% used code examples and 34% experimented. `[R]`, second-hand — [Wang et al. 2023](https://arxiv.org/pdf/2303.13828)
- 21 developers on five documentation "smells": too little documentation ("lazy") was met most often. 90% had met it at least once in three months, while half had not met bloated documentation at all. `[R]` — [Khan et al. 2021](https://arxiv.org/pdf/2102.08486)
- 104 developers rated 34 kinds of documentation content taken from 21 studies. Code snippets were both the most studied and the most valued. Troubleshooting hints, system requirements and licence information were valued but little studied. `[R]` — [Cummaudo et al. 2020](https://arxiv.org/pdf/2012.13728)
- 88 experts (of about 300 invited) named accuracy, clarity, readability, structuredness and understandability as the most influential attributes. `[S]` — [Plösch et al. 2014](https://research.jku.at/en/publications/the-value-of-software-documentation-quality/)
- One company, 25 staff, 55 documents and 1,630 revisions: the abstract names up-to-dateness, accuracy and preciseness as the attributes with most impact on usefulness. `[S]` — [Garousi et al. 2015](https://pure.qub.ac.uk/en/publications/evaluating-usage-and-quality-of-technical-software-documentation-/). A mapping study of 69 papers (1971–2011) found completeness, consistency and accessibility the attributes studied most. `[S]` — [Zhi et al. 2015](https://pure.qub.ac.uk/en/publications/cost-benefits-and-quality-of-software-development-documentation-a/)
- Lethbridge et al. 2003: more than two thirds of participants believed that system documentation is outdated. `[R]`, second-hand — [Tan et al. 2023](https://arxiv.org/pdf/2212.01479). Forward & Lethbridge 2002 surveyed 48 professionals. `[S]`, results not seen — [paper](https://www.eecs.uottawa.ca/~tcl/gradtheses/aforward/papers/aforwarddoceng2002sub.pdf)
- Stack Overflow survey 2022: of those who learn online, 88.13% use technical documentation, 86.14% Stack Overflow, 59.92% how-to videos. `[S]` — [Stack Overflow blog](https://stackoverflow.blog/2022/07/27/always-learning/)
- 31 technical writers (later) named these aspects of quality: language 20, structure 17, accuracy 16, completeness 16, consistency 14. `[R]` — [Bhat et al. 2026](https://arxiv.org/pdf/2608.26232)

### Inferences
- Writers name language first, while users report missing and wrong content first. A prose linter therefore addresses the smaller part of what users complain about.
- The counts depend on the source. Bug reports undercount unclear wording, because readers who are confused ask on Stack Overflow or give up.

### Gaps
- The papers by Aghajani et al., Lethbridge et al., Forward & Lethbridge and Garousi et al. were on blocked hosts. The number of complaints about clarity or conciseness within the 255 "How" issues is not verified.
- For Uddin & Robillard 2015 a search extract gave 20 of 61 reports for incompleteness and 16 for ambiguity. `[S]` — [paper](https://www.cs.mcgill.ca/~martin/papers/ieeesw2015.pdf)

## 2. What do experiments and observation show about reading and what helps?

### Takeaway
The best-supported helps are examples that match the task, short task-oriented manuals with error-recovery information, and warnings placed before the steps. Explanation of how the system works has mixed results. The common rule "condition before action" is contradicted by the one classic reading-time result found.

### Cited Findings

**Examples (strong that they help; most details `[S]`)**
- Learning a PC from a manual: added examples of command syntax improved performance, while added conceptual explanation gave no reliable gain. `[S]` — [Reder, Charney & Morgan 1986](https://apps.dtic.mil/sti/pdfs/ADA160195.pdf)
- 26 experienced engineers used the WordPress REST API with or without usage examples added to its reference. The examples helped. Effect sizes were not seen. `[S]` — [Sohan et al. 2017](https://www.cs.mcgill.ca/~martin/papers/vlhcc2017.pdf)
- When instructions contain an example, readers rely on it and process the written instruction only superficially. `[S]` — [LeFevre & Dixon 1986](https://scilit.com/publications/9768473c59fb048f3aa2cc1f0513ff97)
- A review of procedural instructions concludes that detailed steps and examples help first performance, while more general instructions help learning and transfer. `[S]` — [Eiriksdottir & Catrambone 2011](https://www.pubmed.gov/22235535/)
- Labels that name the subgoals of a worked programming example gave medium to large effects in some variants. `[S]` — [NSF repository copy](https://par.nsf.gov/servlets/purl/10171483)
- Supply is thin: in the JDK 5 reference about 500 of more than 27,000 methods (2%) were explained with a code example. `[S]` — [Kim et al. 2013](https://people.csail.mit.edu/hunkim/papers/kim-tois2013.pdf)

**Short, task-oriented ("minimal") manuals (strong in direction, sizes vary)**
- Two experiments found faster learning progress with a minimal manual than with a commercial one. `[S]` — [Carroll et al. 1987](https://pure.psu.edu/en/publications/the-minimal-manual/). Later summaries give savings in training time of 25–40% across several experiments. `[S]` — [IEEE article 1996](https://ris.utwente.nl/ws/files/249663536/Caroll1996ten.pdf), [Lazonder thesis](https://ris.utwente.nl/ws/files/6076161/thesis_Lazonder.pdf)
- A replication reports significant gains on several factors, all in favour of the minimal manual. One search extract puts the saving in training time at about 20%, another did not show the number. `[S]` — [van der Meij 1992](https://dl.acm.org/doi/pdf/10.1145/147001.147003)
- Minimal manuals change many things at once (length, real tasks, error information, exploration), so none of these studies isolates brevity. Among four versions of one manual, the one that left gaps for the reader to infer did best, most clearly on realistic tasks. `[S]` — [Black, Carroll & McGuigan 1987](https://pure.psu.edu/en/publications/what-kind-of-minimal-instruction-manual-is-the-most-effective/)

**Error-recovery information (moderate, causal)**
- A manual with ample error information beat one with almost none during and after practice. `[S]` — [Lazonder & van der Meij 1995](https://research.utwente.nl/en/publications/7e445104-88ad-481f-87cf-0539f55ae327). A review found training with errors slightly less efficient, followed by better regular performance and better handling of errors. `[S]` — [van der Meij & Flacke 2020](https://research.utwente.nl/en/publications/a-review-on-error-inclusive-approaches-to-software-documentation-/)

**Warnings (moderate to strong, causal, outside software)**
- In a chemistry task, 90% complied with a warning placed before the instructions and 50% with one placed after them. `[S]` — [Wogalter et al. 1987](https://journals.sagepub.com/doi/10.1177/001872088702900509). A later review notes that other studies favour a warning inside the instructions, next to the step. `[S]` — [warning design review](https://www.researchgate.net/publication/11221385_Research-Based_Guidelines_for_Warning_Design_and_Evaluation). The dispute is about before or within, not about after.

**Caveats buried in reference text (moderate)**
- Developers often missed directives (rules and caveats) inside API reference text and failed to fix bugs that depended on them. Showing the directive at the call site improved success. `[S]` — [Dekel & Herbsleb 2009](https://bibtex.github.io/ICSE-2009-DekelH.html)
- Readers of other developers' short notes on API documentation completed 67% more of the task on average than the baseline group. Long notes put readers off. `[R]` — [Horvath et al. 2022](https://arxiv.org/pdf/2111.08684)

**Background and "why" (mixed)**
- For: circuit instructions with an explanatory frame (structure or function) were read faster and recalled better than bare steps. `[S]` — [Smith & Goodman 1984](https://scilit.com/publications/28e56ca609daa3023ff7e64d8359434a). Programmers who lacked concepts, facts about execution or usage patterns asked for them, and the benefit depended on the task. `[S]` — [Thayer, Chasins & Ko 2021](https://dl.acm.org/doi/abs/10.1145/3444945)
- Against: added system information raised cognitive load, lowered readers' confidence and made the text seem harder. The gain was limited to speed on tasks solved correctly. `[S]` — [Karreman & Steehouder 2004](https://research.utwente.nl/en/publications/some-effects-of-system-information-in-instructions-for-use/)
- Most explanation goes unread by any one reader. With explanations hidden behind markers in code examples, readers opened about 9% of the markers, yet 178 of 204 (87.3%) used only that format when they had a choice (later). `[R]` — [Nassif & Robillard 2023](https://arxiv.org/pdf/2311.18057)

**Order inside an instruction (mixed, and weaker than style guides imply)**
- **Condition and action**: in multistep directions for an unfamiliar electronic device, sentences were read faster when the action came first and the condition second. `[S]` — [Dixon 1982](https://www.sciencedirect.com/science/article/abs/pii/S002253718290456X). A second search returned no abstract, so this needs checking against the paper. It measures reading time, not mistakes made when a reader acts before reaching the condition.
- **Goal and steps**: directions were read faster when the general organising information came first. `[S]` — [Dixon 1987](https://www.sciencedirect.com/science/article/abs/pii/0749596X8790060X)
- **Practice in manuals** (what writers do, not what helps): preconditions are usually fronted in a corpus of about 1,000 clauses. `[R]` — [Vander Linden 1994](https://aclanthology.org/P94-1007.pdf). Of 119 purpose phrases ("to do X"), 48% came first and 52% did not. Purposes that cover several steps nearly always came first. `[R]` — [Vander Linden & Martin 1995](https://aclanthology.org/J95-1002.pdf)

**How developers read**
- 11 developers under observation split into systematic and opportunistic readers. `[S]` — [Meng et al. 2019](https://sigdoc.acm.org/cdq/how-developers-use-api-documentation-an-observation-study/). In a follow-up, API documentation revised to published guidelines led to fewer errors and faster planning and execution than the unrevised version. `[S]`, sample size not seen — [Meng et al. 2020](https://dl.acm.org/doi/abs/10.1145/3380851.3416759). The revision was a bundle, so no single guideline is tested.
- Logs of more than 100,000 users of four Google cloud services (later): people who visited guide pages had 3.92 times the odds of a successful API call in the next three months. Correlational. `[R]` — [Nam et al. 2024](https://arxiv.org/pdf/2310.10817)
- 42 students, one tutorial as text or video: text was faster (d from 0.92 to above 3), and the authors found the two about equal overall. `[R]` — [Käfer, Kulesza & Wagner 2017](https://arxiv.org/pdf/1704.00074)
- 43 participants rated 76 sentences from Stack Overflow answers. Between 60% and 71% of the sentences picked by four methods were judged useful. Readers valued explanations and specific conditions, and did not value filler or speculation. `[R]` — [Nadi & Treude 2020](https://arxiv.org/pdf/1912.13455)
- 72 professional C# developers found defects about 19–20% faster with whole-word identifiers than with abbreviations or single letters. `[S]` — [Hofmeister, Siegmund & Holt 2017](https://www.se.cs.uni-saarland.de/publications/docs/HoSeHo17.pdf). This concerns identifiers, not prose.
- Expertise reversal: a meta-analysis (later; 60 studies, 5,924 participants) finds that novices gain more from guidance than experts gain from its absence. `[S]` — [Tetzlaff et al. 2025](https://d-nb.info/1398457086/34)

### Inferences
- Because readers follow the example over the prose, a wrong example probably costs more than a wrong sentence. No study found measures this directly.
- "Condition first" may still be right for steps that are dangerous if done too early. That argument rests on the warning studies, not on reading time.

### Gaps
- Sample sizes or effect sizes were not seen for Carroll 1987, Lazonder & van der Meij 1995, Dixon 1982 and 1987, Sohan 2017, Dekel & Herbsleb 2009, Meng 2020 and Thayer 2021.
- No experiment found on consistent terms in documentation, undefined abbreviations in documentation prose, or advance organisers in software manuals. Foss, Rosson & Smith 1982 tested learning aids for a text editor, but only the opening of the abstract was visible. `[S]` — [record](https://pure.psu.edu/en/publications/reducing-manual-labor-an-experimental-analysis-of-learning-aids-f/)

## 3. What has been measured automatically, and how well do raters agree?

### Takeaway
Machines measure facts about documentation well: broken code, stale names, dead links, missing sections. Raters agree closely on what a passage contains (kappa 0.77–0.92). On how good it is, crowd workers agree poorly (alpha 0.34 and 0.42), while five PhD students from AI fields did better (ICC 0.76). The one public set of labelled documentation smells mostly encodes length.

### Cited Findings

**Facts a program can check (strong)**
- 663 tutorials with nearly 15,000 code blocks: only 26% of the code ran when pasted as it stood, and 52.3% ran after human annotation. Causes were missing instructions, ambiguous steps and broken commands. `[S]` — [Mirhosseini & Parnin 2020](https://2020.esec-fse.org/details/fse-2020-papers/136/Docable-Evaluating-the-Executability-of-Software-Tutorials)
- More than 3,000 GitHub projects: 28.9% of the top 1,000 (265 of 918 analysed) had at least one README or wiki reference to a code element that no longer exists. Annotators agreed at kappa 0.92. Of 15 projects told about it, 4 agreed, 4 called it a false positive and 7 did not reply. `[R]` — [Tan, Wagner & Treude 2023](https://arxiv.org/pdf/2212.01479)
- 9.6 million links in code comments: almost 10% were dead. `[R]` — [Hata et al. 2019](https://arxiv.org/pdf/1901.07440)

**README content and popularity (correlational)**
- 4,226 sections from 393 READMEs: 97% of the files say what the project is and 88.5% how to use it. Only 2.7% of sections say why, and 4.3% give status or version. Kappa 0.858, classifier F1 0.746. `[R]` — [Prana et al. 2019](https://arxiv.org/pdf/1802.06997)
- 1,950 READMEs in 10 languages, popular against unpopular: links differ most, and images are large in most languages. Tables, videos and animated images are negligible. "Why" and "When" sections are not significant in any language. `[R]` — [Venigalla & Chimalakonda 2022](https://arxiv.org/pdf/2206.10772)
- 1,149 academic AI repositories, by Cliff's delta: lists 0.38, images 0.36, code blocks 0.35, GitHub links 0.31, licence 0.30, inline code 0.30, video 0.08, tables 0.02. `[R]` — [Fan et al. 2021](https://arxiv.org/pdf/2010.02472)
- 14,901 Java repositories: project name, usage, installation, licence, code snippets and image links go with more stars. `[S]` — [Liu, Noei & Lyons 2022](https://enoei.github.io/papers/liu2022readme.pdf)
- 1,168 README updates (later): 54.0% touched pre-installation information, 36.9% installation steps, 41.0% presentation. `[R]` — [Gao, Treude & Zahedi 2025](https://arxiv.org/pdf/2312.03250)

**Knowledge types and directives**
- 5,574 documentation units of the JDK 6 and .NET 4 references, 17 coders, 12 knowledge types. Functionality and structure are common, concepts and rationale rare. Text with no information was substantial in the documentation of methods and fields. `[S]` — [Maalej & Robillard 2013](https://www.cs.mcgill.ca/~martin/papers/tse2013a.pdf). Classifiers trained on this set exceed 80% (area under the precision-recall curve) for only four of the 12 types, and stay under 50% for directives, purpose and concepts. `[R]` — [Fucci et al. 2019](https://arxiv.org/pdf/1907.09807)
- Word patterns that find indispensable API facts reached about 90% precision and 69% recall on about 1,000 API elements. Ten assessors judged 57% of the recommendations useful and 30% potentially useful. `[S]` — [thesis behind Robillard & Chhetri](https://escholarship.mcgill.ca/downloads/n296x276z)

**Documentation smells**
- 1,000 Java API units labelled for five smells. 778 have at least one. Coders reached full agreement only after three rounds. One-metric rules score F1 0.90 for bloated and 0.95 for lazy, but only 0.41–0.47 for the other three. BERT reaches 0.75–0.97. `[R]` — [Khan et al. 2021](https://arxiv.org/pdf/2102.08486)
- **My measurement** on the [published file](https://github.com/disa-lab/SANER2021-DocSmell). The figure is the chance that a unit with the label scores higher than one without; 0.5 is chance:

| Label (units) | Word count | Flesch score | Mean sentence length | Longest sentence |
|---|---|---|---|---|
| Bloated (141) | 1.00 | 0.65 | 0.68 | 0.83 |
| Lazy (275) | 0.06 | 0.50 | 0.25 | 0.17 |
| Tangled (250) | 0.87 | 0.58 | 0.68 | 0.76 |
| Excess structure (246) | 0.81 | 0.56 | 0.66 | 0.73 |
| Fragmented (232) | 0.67 | 0.45 | 0.55 | 0.57 |
| Any smell (778) | 0.55 | 0.56 | 0.46 | 0.49 |

  The shortest bloated unit has 341 words, and the median lazy unit has 23. A higher Flesch score means easier text, so units labelled hard to understand ("tangled") score as slightly *easier*. Without lazy and bloated units (n=584), word count still gives 0.77 for tangled and mean sentence length 0.61.

**Ratings of quality**
- 20 READMEs were each rewritten to a template by ChatGPT, and both versions were rated by three IT workers on ten dimensions (later). The rewrite scored higher on structure (d=0.82), understandability (0.62) and conciseness (0.60). Clarity and consistency did not change significantly. Reported agreement is alpha 0.34. `[R]` — [Gao, Treude & Zahedi 2025](https://arxiv.org/pdf/2312.03250)
- Simplified READMEs (later), 100 questions with three answers each: alpha 0.42 overall, 0.53 for meaning, 0.37 for grammar, 0.32 for simplicity. `[R]` — [Gao et al. 2023](https://arxiv.org/pdf/2308.09940)
- 150 Hugging Face data set cards rated by five PhD students (later), ICC 0.76 on 30 cards. In a regression on overall quality, comprehensive content weighed most (0.39), against 0.11 for organisation. `[R]` — [Yang, Liang & Zou 2024](https://arxiv.org/pdf/2401.13822)
- 41 documents about R, 75 ratings by four technical editors on ten dimensions. Consistency scored 8.5–9.3 of 10 for every document type, so it hardly separates documents. No rater agreement is reported. `[R]` — [Treude, Middleton & Atapattu 2020](https://arxiv.org/pdf/2007.10744)
- 47 studies of code comment quality use 21 attributes, led by consistency with the code, completeness, accuracy and readability. Most checks are manual or heuristic. `[R]` — [Rani et al. 2022](https://arxiv.org/pdf/2209.08165)

**Linters for documentation**
- LintMe, a README linter that mixes rules and a language model (later), was tried with 11 users and reported 25.4 issues per run, against 9.6 for a free prompt. Neither precision nor any reader outcome was measured. `[R]` — [Mynampaty et al. 2026](https://arxiv.org/pdf/2603.00331)
- No peer-reviewed study was found that measures the precision of Vale or a similar style linter, or whether its use helps readers.

### Inferences
- Where rater agreement is near 0.3–0.4, no style rule can correlate strongly with a single rater's judgement. Tests need averaged ratings or paired versions of the same text.
- Stars measure the project, its age and its audience as much as its README.

### Gaps
- Automated documentation metrics were rated useful by developers (median 4 of 5) but not checked against outcomes (later). `[S]` — [Tang & Nadi 2023](https://era.library.ualberta.ca/items/37879d3c-7b91-4f1a-9308-260c4b81e998)
- The Docable percentages come from search extracts.

## 4. Is there a data set with human quality ratings that could test a lint rule?

### Takeaway
Two small sets on github.com hold the document text together with human judgements, and both were downloaded: SANER2021-DocSmell (1,000 units) and the README survey of Gao et al. (40 files). Neither is strong enough alone. For volume, votes on Stack Exchange answers are the best substitute.

### Cited Findings

| Data set | Size | Human signal | Download | Fit as a test |
|---|---|---|---|---|
| [SANER2021-DocSmell](https://github.com/disa-lab/SANER2021-DocSmell) | 1,000 Java API units, 4.9 MB | five smell labels per unit | github.com, worked; no licence file | Usable. Control for length first, see section 3 |
| [README_Empirical_Study](https://github.com/Haoyu-Gao/README_Empirical_Study) (later) | 40 README files (20 pairs), 26 MB | three raters, ten dimensions, 1–5 | github.com, worked; no licence file | Small smoke test. Half the files are ChatGPT rewrites |
| [stack-exchange-preferences](https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences) | 10.7 million questions with at least two answers, about 22 GB, split by site | votes and accepted answer | huggingface.co, listed; not downloaded here; CC BY-SA 4.0 | Best volume. Compare answers to the same question. Votes also reflect correctness and age |
| [readme_en](https://huggingface.co/datasets/UniversalCEFR/readme_en) | 2,822 English sentences, 1 MB | reading level A1–C2 | huggingface.co, worked; CC BY-NC-SA 4.0 | Sentence difficulty only. Despite the name these are not README files |
| [READMEClassifier](https://github.com/gprana/READMEClassifier) | 4,226 labelled README sections, 15 MB | content type, not quality | github.com, worked | Tests a missing-section rule |
| [Data set card analysis](https://github.com/YoungXinyu1802/HuggingFace-Dataset-Card-Analysis) (later) | 7,433 cards, 98 MB | downloads; the 150 human ratings are **not** in the repository | github.com, worked | Would be good if the authors shared the ratings |
| [README simplification pairs](https://zenodo.org/record/8265001) (later) | 14,588 before/after pairs | an author's own edit | zenodo.org, blocked here | Paired test: does the edit remove findings? |
| [NLBSE'23 issues](https://github.com/nlbse2023/issue-report-classification) | about 1.4 million issues, 4.4% labelled documentation | issue label | the CSV files sit on another host, not tested | Reports about documentation, not documentation |
| [Stack Overflow Documentation dump](https://github.com/jericson/so_docs) | not seen | votes on topics and examples, 2016–17 | archive.org, not tested | Closest to rated documentation if it can be fetched |

**My check of the 40 rated READMEs** `[R]`
- The sheets for surveys 4 and 6 hold identical values for two of the three raters (40 of 40 cells each). At least one of the two sheets probably contains copied values. Ask the authors or leave both out.
- I could not reproduce the reported agreement of 0.34. Krippendorff's alpha with interval distance came to 0.06 over all ratings, and 0.13 without surveys 4 and 6 (32 files). The authors may have used another variant.
- Rank correlations with the mean rating, 32 files, 95% bootstrap intervals: number of code blocks 0.38 (0.02 to 0.68), mean sentence length −0.42 (−0.74 to −0.07), headings 0.34 (−0.06 to 0.67), lists 0.24 (−0.16 to 0.58), word count −0.07 (−0.44 to 0.32), Flesch score 0.03 (−0.33 to 0.34).
- The rewrite and the original come from different writers (a model and people), so these correlations partly measure that difference.

### Inferences
- A reasonable test order: (1) DocSmell within bands of similar length, (2) the 32 clean READMEs as a check on direction only, (3) pairs of Stack Exchange answers for volume.
- Sentence length points the expected way on the READMEs, though weakly and with wide intervals. The Flesch score carries no signal on them.

### Gaps
- No public set of "was this page helpful?" votes was found. The [DevPortal Awards](https://devportalawards.org/categories/developer-experience/best-api-reference-documentation) publish winners and criteria, but no jury scores were found. `[S]`
- No download link was found for the 75 editor ratings of Treude et al. 2020.
- Arya, Guo & Robillard describe the styles of 2,551 tutorial pages (later). Their [appendix](https://zenodo.org/records/10048533) is on zenodo.org (blocked), and the abstract mentions no quality ratings. `[S]`

## 5. Which common advice has no support, or evidence against it?

### Takeaway
Readability scores as a gate have evidence against them on documentation. "Condition before action", "always explain why" and "shorter is better" are contradicted or only partly supported. Advice on consistent terms is plausible but untested here.

### Cited Findings
- **"Gate documentation on a readability score."** Near chance on labelled smells (0.45–0.65) and on rated READMEs (0.03), by my measurements above on [DocSmell](https://github.com/disa-lab/SANER2021-DocSmell) and [README_Empirical_Study](https://github.com/Haoyu-Gao/README_Empirical_Study).
- **"Put the condition before the action."** Manuals usually do it ([Vander Linden 1994](https://aclanthology.org/P94-1007.pdf)), but Dixon found faster reading with the action first ([Dixon 1982](https://www.sciencedirect.com/science/article/abs/pii/S002253718290456X), `[S]`).
- **"Start every step with its purpose."** Writers do so about half the time ([Vander Linden & Martin 1995](https://aclanthology.org/J95-1002.pdf)). Support exists only for an overview before a group of steps ([Dixon 1987](https://www.sciencedirect.com/science/article/abs/pii/0749596X8790060X), `[S]`).
- **"Always explain why."** Mixed results in experiments (section 2) and no link with stars in any of 10 languages ([Venigalla & Chimalakonda 2022](https://arxiv.org/pdf/2206.10772)).
- **"Shorter is better."** Too little text is reported more often than too much ([Khan et al. 2021](https://arxiv.org/pdf/2102.08486)), and missing content leads the bug reports ([Silva et al. 2024](https://arxiv.org/pdf/2402.11048)). Minimal manuals work, but they also add error information and real tasks.
- **"Add tables, videos or animated images to a README."** Negligible differences in two studies ([Venigalla & Chimalakonda 2022](https://arxiv.org/pdf/2206.10772), [Fan et al. 2021](https://arxiv.org/pdf/2010.02472)).
- **"A minimal manual saves 40% of the time."** This is the top of the range in later summaries, which runs from 20% to 40% (section 2). It should not be quoted as the result of the 1987 study.

### Inferences
- Absence of evidence is not evidence against a rule. Consistent terms, defined abbreviations and one action per step remain sensible conventions, and a linter should present them as such.

### Gaps
- No study was found that compares documentation before and after a style linter with any reader outcome.

## What the evidence supports as a rule

| Property | Evidence with numbers | What a linter could match | Strength |
|---|---|---|---|
| Code examples and commands run | 26% of tutorial code ran as pasted ([Docable](https://2020.esec-fse.org/details/fse-2020-papers/136/Docable-Evaluating-the-Executability-of-Software-Tutorials)); wrong examples were 23 of 101 documentation bugs, and 59% were testable ([Silva](https://arxiv.org/pdf/2402.11048)) | Code blocks that do not parse; undeclared placeholders; prompts mixed into copyable code. Running the code needs a test tool | Strong |
| No references to removed code | 28.9% of 918 top projects; kappa 0.92; 4 of 8 replies said false positive ([Tan](https://arxiv.org/pdf/2212.01479)) | Names in inline code that are absent from the source but present in its history | Strong for the problem, moderate for precision |
| Links work | Almost 10% dead among 9.6 million links in code comments ([Hata](https://arxiv.org/pdf/1901.07440)) | Dead links and anchors | Strong |
| A task or reference page has an example | Gains in two experiments ([Reder](https://apps.dtic.mil/sti/pdfs/ADA160195.pdf); [Sohan](https://www.cs.mcgill.ca/~martin/papers/vlhcc2017.pdf), n=26); most valued of 34 kinds of content ([Cummaudo](https://arxiv.org/pdf/2012.13728)) | A how-to or reference section with no code block | Strong |
| A description adds to the name | "Lazy" is the smell met most often; one-metric rule F1 0.95; median 23 words ([Khan](https://arxiv.org/pdf/2102.08486)) | A description that only repeats the words of the identifier | Moderate to strong |
| The warning stands before the step | 90% against 50% compliance ([Wogalter](https://journals.sagepub.com/doi/10.1177/001872088702900509), `[S]`) | A warning block, or "before you do this", after the last step it concerns | Moderate to strong; not tested in software |
| Caveats are visible | Buried directives were missed ([Dekel & Herbsleb](https://bibtex.github.io/ICSE-2009-DekelH.html), `[S]`) | "must", "never" or "do not call" deep in a long paragraph | Moderate; the rule itself is untested |
| Error recovery is covered | Better during and after practice ([Lazonder & van der Meij](https://research.utwente.nl/en/publications/7e445104-88ad-481f-87cf-0539f55ae327), `[S]`) | An installation or tutorial page with no troubleshooting text or error message | Moderate |
| Prerequisites and versions are stated | 54.0% of 1,168 README updates touch them ([Gao](https://arxiv.org/pdf/2312.03250)) | An installation section with no version, platform or dependency | Moderate for need; effect untested |
| Usage, installation and licence sections exist | Go with stars in 14,901 repositories ([Liu](https://enoei.github.io/papers/liu2022readme.pdf), `[S]`) | Missing headings in a README | Correlational |
| Overview before a group of steps | Faster reading ([Dixon 1987](https://www.sciencedirect.com/science/article/abs/pii/0749596X8790060X), `[S]`) | A numbered list with no sentence before it | Moderate; one line of work |
| No filler sentences | Readers did not value filler or speculation; 43 raters, 76 sentences ([Nadi & Treude](https://arxiv.org/pdf/1912.13455)) | Stock phrases such as "Hope this helps" | Weak to moderate |
| Long unit covering several topics | Word count separates "tangled" at 0.87 ([my measurement](https://github.com/disa-lab/SANER2021-DocSmell)) | A method description above about 340 words | Weak; the label may itself follow length |
| Mean sentence length | −0.42 on 32 rated READMEs, 0.68 for "tangled" (my measurements, sections 3 and 4) | Mean over the document, not a limit per sentence | Weak; hint only |
| Consistent terms, defined abbreviations | No experiment found on documentation prose; whole-word identifiers 19–20% faster ([Hofmeister](https://www.se.cs.uni-saarland.de/publications/docs/HoSeHo17.pdf), `[S]`) | An acronym with no expansion; two names for one thing | Convention |
| Condition before action | Reading time favours the reverse ([Dixon 1982](https://www.sciencedirect.com/science/article/abs/pii/S002253718290456X), `[S]`) | "Do X if Y" | **Do not add as a general rule** |
| Flesch or a similar score | 0.45–0.65 on smells; 0.03 on rated READMEs (my measurements, sections 3 and 4) | Score threshold | **Evidence against** |
| Counts of tables, videos, "why" sections | Cliff's delta 0.02 for tables, 0.08 for video ([Fan](https://arxiv.org/pdf/2010.02472)); "why" not significant in 10 languages ([Venigalla](https://arxiv.org/pdf/2206.10772)) | Presence or count | **No support** |
