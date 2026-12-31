# What the classics teach about technical writing, and what admired passages do

State: December 2026. Advice and passages are from before November 2022 unless marked.

Marks used below:

- **[SR]** = known only through a search result. The page or PDF itself was not opened, because this session's network allows few hosts. Treat the wording as a paraphrase and check it before quoting.
- **own count** = counted for these notes with regular expressions on Markdown. The groups are described under "How the counts were made". The counts are rough.
- Earlier notes ([reader evidence](../Lint%20rules%20for%20readable%20prose/reader_evidence.md), [style guides and linters](../Lint%20rules%20for%20readable%20prose/style_guides_and_linters.md)) cover sentence length, passive voice, wordy phrases, headings and word lists. They are not repeated here.

**How the counts were made.** Four groups of documents with 300 or more prose words:

| Group | Documents | Words | What it is |
|---|---|---|---|
| Admired | 443 | 1.13 million | up to 12 random pages from each of 45 well-regarded projects, as of 31 December 2021 (Django, PostgreSQL, Rust, Go, Redis, Pro Git, Beej, SICP, Crafting Interpreters, Perl, FreeBSD and others) |
| Ordinary | 232 | 177,000 | one Markdown file per public repository, as of November 2022 |
| Claude | 267 | 261,000 | one file per repository whose commit credits Claude Opus 5 or later |
| Pairs | 33 + 33 | 30,000 + 25,000 | RFCs, PEPs, Go proposals and manual pages, and an Opus version written from a brief with the same title, headings and terms |

The first three groups differ in topic and purpose. Only the pairs hold these equal, so a gap counts as a trait of the writer only if the pairs show it too. Twelve of the 33 Opus documents repeat text of the published original. The human side of the pairs lost most of its code blocks in conversion, so counts of code blocks cannot be compared there.

## What do the classics teach beyond "omit needless words"?

### Takeaway

They mostly teach order: the problem before the solution, the example before the general case, the known before the new, the condition before the instruction, the plain description before the name. They also give a second group of small, local rules about symbols, names and pronouns, and that group is the one a program can check.

### Cited Findings

#### Order of ideas

- **Problem first.** Lamport proposes four steps: informal problem, precise conditions a solution must meet, solution, proof. The common order states the conditions after the solution and in its terms, so readers cannot tell which problem was solved or compare two solutions. — [Lamport 1978](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/State-the-Problem-Before-Describing-the-Solution.pdf)
- He later called the note as relevant as when it was written, and said it also applies to writing programs. — [Lamport, My Writings](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/LamportCV.pdf)
- **Example first.** Peyton Jones tells authors to introduce problem and idea with examples and give the general case only then. His test question is whether an example appears right away. — [Peyton Jones, slides](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/How-to-write-a-great-research-paper.pdf)
- **Shortest path.** The author's own route to the result is not what the reader needs. Related work comes late, because a compressed comparison means nothing before the idea is known. — [Peyton Jones](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/How-to-write-a-great-research-paper.pdf)
- **No list of sections.** "The rest of this paper is structured as follows" should go. Forward references from the claims in the introduction do the same work. — [Peyton Jones](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/How-to-write-a-great-research-paper.pdf)
- **One needed fact first.** Zinsser compares science writing to an upside-down pyramid: start with the one fact the reader must know before learning any more, and let each sentence widen the one before. **[SR]** — [LitCharts on ch. 15](https://www.litcharts.com/lit/on-writing-well/chapter-15-science-and-technology)
- **Prerequisites first.** Content should be ordered so that a reader who starts at the top is never confused ("cumulative"). A partial treatment must say up front that it is partial. — [Write the Docs, principles](https://github.com/writethedocs/www/blob/2efe4c04efb62e28bc2d6761aad2a144ab80ee31/docs/guide/writing/docs-principles.rst)
- **Old before new.** Begin with what the reader knows and end with the new, stressed information. Subject and verb stay close, and the action stands in the verb. **[SR]** — [Gopen and Swan 1990](https://www.usenix.org/sites/default/files/gopen_and_swan_science_of_scientific_writing.pdf)
- The authors call these principles and not rules, and say that "old first, new last" oversimplifies them. **[SR]** — [Gopen and Swan 1990](https://www.usenix.org/sites/default/files/gopen_and_swan_science_of_scientific_writing.pdf)
- **Cohesion is not coherence.** Williams adds that a passage can link sentence to sentence and still fall apart, if its topics keep shifting. **[SR]** — [Duke handout](https://wrp.duke.edu/sites/wrp.duke.edu/files/documents/updated-Cohesion-and-Coherence-Handout-Feb2023.pdf)
- **README first.** Preston-Werner writes the README before the code, because a perfect program for the wrong purpose is worthless and motivation is highest at the start. — [Preston-Werner 2010](https://github.com/mojombo/mojombo.github.io/blob/master/_posts/2010-08-23-readme-driven-development.md). Raymond gives the same reason and calls documentation an advertisement for the code. — [Software Release Practice HOWTO](https://github.com/tLDP/LDP/blob/master/LDP/howto/docbook/Software-Release-Practice-HOWTO.xml)

#### Local rules for symbols, names and pronouns

- **Knuth, on symbols.** Put words between two formulas ("Consider S_q, where q < p"). Do not start a sentence with a symbol. Do not use ∀ or ⇒ as shorthand for words outside logic. Display important formulas on their own line. **[SR]** — [Knuth, Larrabee and Roberts 1989](https://www-cs-faculty.stanford.edu/~knuth/papers/cs1193.pdf)
- **Knuth, on prose around formulas.** Sentences should still read smoothly when every formula is replaced by "blah". A run of formulas without words between them is the style of homework. **[SR]** — [Knuth et al.](https://www-cs-faculty.stanford.edu/~knuth/papers/cs1193.pdf)
- **Knuth, on the reader.** Say things twice in complementary ways, above all definitions. Keep "that" where it helps parsing. Do not use a noticeable word such as "this" or "also" in two sentences running. A theorem should be readable without the text before it. "The opening paragraph should be your best paragraph, and its first sentence should be your best sentence." **[SR]** — [Knuth et al.](https://www-cs-faculty.stanford.edu/~knuth/papers/cs1193.pdf)
- **Halmos.** The best notation is no notation. Avoid "any", which can mean "each" or "some". Always write "then" after "if". Put the noun in front of a symbol that would open a sentence. Write in spirals: revise chapter 1 after drafting chapter 2. **[SR]** — [Halmos, PDF copy](https://entropiesschool.sciencesconf.org/data/How_to_Write_Mathematics.pdf); [outline by Chechina](https://www.dcs.gla.ac.uk/~natalia/how-to-write-mathematics.html); [MAA summary](https://mathcomm.org/paul-halmos-on-writing-mathematics/)
- **Lamport, on proofs.** In prose it is unclear whether a sentence asserts something new or justifies the last claim, and which earlier facts it uses. Structure and names for facts solve both. — [How to Write a 21st Century Proof](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/How-to-Write-a-21st-Century-Proof.pdf)
- **Dijkstra.** Think very hard about identifiers. Show the logical status of each paragraph. Hiding a difficulty in vague words is cheating. Texts should be self-contained. **[SR]** — [EWD 976](https://www.cs.utexas.edu/~EWD/transcriptions/EWD09xx/EWD976.html), [EWD 1068](https://www.cs.utexas.edu/users/EWD/transcriptions/EWD10xx/EWD1068.html)
- **Tellman, on names.** A good name is narrow (it excludes what it does not mean) and consistent (it fits the surrounding code and field). A name with an everyday sense helps newcomers guess, and an invented one can be defined exactly. **[SR]** — [Elements of Clojure](https://elementsofclojure.com/manuscript/elements_of_clojure.pdf)
- **Widom.** Avoid "this", "that" and "it" without a clear referent. Widom credits Ullman for it. Use one running example through the paper. **[SR]** — [Tips for Writing Technical Papers](https://cs.stanford.edu/people/widom/paper-writing.html)
- **Ernst.** Define terms at first use and then use them the same way. A caption says what to take from the figure. Do not tell the work in the order it was done. **[SR]** — [How to write a technical paper](https://homes.cs.washington.edu/~mernst/advice/write-technical-paper.html)

#### Claims and evidence

- **Claims must be refutable.** Peyton Jones contrasts "we describe a system, it is really cool" with a claim that names what was built, where the evidence is, and a figure (half the length of the Java version). Each claim in the introduction needs evidence in the body and a reference to it. — [Peyton Jones](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/How-to-write-a-great-research-paper.pdf)
- **State the weaknesses.** Peyton Jones asks authors to acknowledge them. Raymond says never to leave out a warning because it looks bad, and to aim for a middle density: "Too low is as bad as too high." **[SR]** for Raymond — [The Art of Unix Programming, ch. 18](http://www.catb.org/~esr/writings/taoup/html/ch18s06.html)
- **Lists hide relations.** Tufte, citing Shaw, Brown and Bromiley (1998): a bullet list can show sequence, priority or membership, only one at a time, and leaves the critical relation between the points unsaid. **[SR]** — [review on SlideShare](https://www.slideshare.net/slideshow/lowenthal-tufte-reviewlibre/40411283); [The Cognitive Style of PowerPoint, copy](https://www.fceia.unr.edu.ar/~mcristia/tufte-powerpoint.pdf)

#### Manuals and software documentation

- **Man pages.** The Unix manual (Seventh Edition, 1979) says entries follow one format of about a page: name with a very short purpose, synopsis, description, files, see also, diagnostics, bugs. Self-explanatory messages are left out. — [intro to volume 1](https://github.com/dspinellis/unix-history-repo/blob/Research-V7/usr/man/man0/intro)
- Its introduction sets a priority: "Where the latter two objectives conflict, the obvious is often left unsaid in favor of brevity." Programs are described as they are, so sections go out of date. — [intro to volume 1](https://github.com/dspinellis/unix-history-repo/blob/Research-V7/usr/man/man0/intro)
- McIlroy credits the terse but informal style, and says the BUGS notes were a constant reminder of what to improve. **[SR]** — [A Research UNIX Reader](https://pic.plover.com/UnixReader/reader.pdf)
- **Linux man-pages.** Describe the usual case and leave out internals unless they matter for use. Note the version that introduced a flag. Give each cause of an error its own entry. Example programs should show something the text cannot, in fewer than 100 lines. — [man-pages(7), 5.13](https://github.com/mkerrisk/man-pages/blob/man-pages-5.13/man7/man-pages.7)
- **Effective Go.** The first sentence of a doc comment is a one-sentence summary "that starts with the name being declared". — [Effective Go, go1.15](https://github.com/golang/go/blob/go1.15/doc/effective_go.html)
- **Kernighan.** The 1974 C tutorial starts from a tiny complete program and adds one idea at a time (arithmetic, then input and output, then `if`, then `while`). **[SR]** — [copy at Bell Labs](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/ctut.pdf). No essay by Kernighan on writing manuals was found.
- **Pilgrim.** Each chapter of Dive Into Python opens with a complete working program and then takes it apart line by line. **[SR]** — [publisher's description](https://link.springer.com/book/10.1007/978-1-4302-0700-9), [review](http://www.awaretek.com/diveintopython.html)
- **Kaplan-Moss.** Tutorials, topic guides and reference are three formats with separate jobs: guides explain why, reference explains how. Keep paragraphs short, cut fluff, use emphasis so that readers can skim, and edit in two or three passes. **[SR]** — [What to write](https://jacobian.org/2009/nov/10/what-to-write/), [Technical style](https://jacobian.org/2009/nov/11/technical-style/), [You need an editor](https://jacobian.org/2009/nov/12/editors/)
- **Losh.** Documentation takes a newcomer to an expert user. "Read the source", tests, docstrings and wikis do not teach, because they have no order. A short first guide gets the reader from download to a running example, and the reference covers every part users can touch. **[SR]** — [Teach, Don't Tell](https://stevelosh.com/blog/2013/09/teach-dont-tell/)
- **Procida.** Do not mix the four kinds. How-to guides use conditional commands ("If you want x, do y."), contain no explanation, and have titles that start with "How to". Reference mirrors the structure of the product and keeps terms and form constant. Explanation answers a *why* question. — [Diátaxis, how-to guides](https://github.com/evildmp/diataxis-documentation-framework/blob/1e4b9f04f4c8eabb56cb9d55a6a508ee840b0b7e/how-to-guides.rst), [reference](https://github.com/evildmp/diataxis-documentation-framework/blob/1e4b9f04f4c8eabb56cb9d55a6a508ee840b0b7e/reference.rst), [explanation](https://github.com/evildmp/diataxis-documentation-framework/blob/1d364965f4dd7a0352199330724d96698f03aeb3/explanation.rst)
- **Write the Docs.** Accept some repetition. Start paragraphs and list items with an identifiable concept. Wrong documentation is worse than none. A partial list is worse than no list: cover all items of a kind or point elsewhere. — [principles](https://github.com/writethedocs/www/blob/2efe4c04efb62e28bc2d6761aad2a144ab80ee31/docs/guide/writing/docs-principles.rst)
- **Kamp.** Writing documentation must not be a break from programming, so the source stays plain text next to the code. Lists of hyperlinked functions are not documentation. — [Varnish, Why Sphinx](https://github.com/varnishcache/varnish-cache/blob/varnish-7.2.0/doc/sphinx/phk/sphinx.rst)
- **Nystrom.** Outline, draft, one pass for large problems, then a pass reading the chapter aloud. All code was finished and tested before any prose was written, and the build checked that readers saw exactly that code. — [Crafting Crafting Interpreters](https://github.com/munificent/journal/blob/main/asset/post/2020-04-05-crafting-crafting-interpreters.md)
- **Graham.** Write as you speak. Complex ideas do not need complex sentences. **[SR]** — [Write Like You Talk](https://paulgraham.com/talk.html)
- **Butterick.** Use bold or italic as little as possible and never both. Too many heading levels tire the reader. **[SR]** — [headings](https://practicaltypography.com/headings.html)
- **Gabriel** objects that "be clear and simple" is empty advice, because nobody tries to be muddy. **[SR]** — [Patterns of Software](https://dreamsongs.com/Files/PatternsOfSoftware.pdf)

#### Evans, "Patterns in confusing explanations" (2021)

The post was not open to this session. The list has 13 patterns today; the announcement said 12. All names below come from search results **[SR]**, and the last column says how much of each entry they confirmed. — [post](https://jvns.ca/blog/confusing-explanations/), [announcement](https://x.com/b0rk/status/1428434424564051968), [secondary summary](https://jzhao.xyz/thoughts/knowledge-distillation)

| # | Fault | Detail or fix | Confirmed |
|---|---|---|---|
| 1 | Making outdated assumptions about what the audience knows | | name and number |
| 2 | Inconsistent expectations of the reader | explains a for loop, then assumes `malloc` | name and example |
| 3 | Strained analogies | an event system told as a river; use one or two sentences for one point, then drop it | name, example, fix |
| 4 | Fun illustrations on dry explanations | | name and number |
| 5 | Unrealistic examples | squaring numbers with `map`; bicycles and cars for classes. Start from real code and cut it down ([separate post](https://jvns.ca/blog/2021/07/08/writing-great-examples/)) | name, example, fix |
| 6 | Jargon without context | | gist only; number by elimination |
| 7 | Missing key information | | name and number |
| 8 | Too many concepts at a time | Evans lists the concepts of one paragraph to show that it is too many | name and method; number by elimination |
| 9 | Starting out abstract | | name and number |
| 10 | Unsupported statements | a claim without backing | name and number |
| 11 | No examples | | name and number |
| 12 | Explaining the wrong way without saying it is wrong | | name; number by elimination |
| 13 | "What" without the "why" | | name; number by elimination |

### Inferences

- The order rules need a reader's judgement. Two leave traces a program can see: the place of the first example, and the place of a condition relative to its command.
- Knuth, Halmos, Widom and Evans were written for formulas or code. They carry over to Markdown if a code span is treated as a symbol.
- Gabriel's objection is a good test for a lint message. It should name one change in one place, as Knuth's rules do.

### Gaps

- "Pointless questions" was not found among Evans' 13 patterns.
- Orwell's six rules are in the earlier notes. His passages on worn phrases and "not un-" were not re-read.
- Nothing by Regehr on sentence style was found, only a recommendation of Cook's *Line by Line*. **[SR]** — [post](https://blog.regehr.org/archives/1471)
- No writing advice by Hickey was found. Gabriel's writing advice was not reached beyond one remark.
- To read the originals, these hosts would have to be allowed: jvns.ca, stevelosh.com, jacobian.org, paulgraham.com, cs.stanford.edu, homes.cs.washington.edu, www.cs.utexas.edu, catb.org.

## What do admired passages do, sentence by sentence?

### Takeaway

The passages say what a thing does before they say why it matters, describe a thing before naming it, attach the exception to the rule, and give figures as ranges with units. They are not uniformly short, and several break rules that modern guides treat as basic.

### Cited Findings

#### Measurements of 17 excerpts (own count)

"First example" is the number of words before the first "for example", "such as", "thus" or code block. Tables and diagrams were not counted as examples; the SQLite text has a diagram after about 55 words.

| Passage | Words | Sentences | Mean length | Longest | Share ≤ 8 words | First sentence | First example | "you" / "we" per 100 words |
|---|---|---|---|---|---|---|---|---|
| Unix V7 cat(1), 1979 | 90 | 9 | 10 | 20 | 44% | 13 | 13 | 0 / 0 |
| Unix V7 fork(2), 1979 | 150 | 10 | 15 | 33 | 30% | 9 | none | 0 / 0 |
| Kernighan, UNIX for Beginners | 568 | 28 | 20 | 53 | 7% | 28 | 347 | 4.2 / 0.2 |
| Lamport, State the Problem, 1978 | 272 | 16 | 17 | 30 | 19% | 22 | none | 0 / 1.5 |
| SQLite, header of `btreeInt.h` | 343 | 25 | 14 | 23 | 20% | 9 | 238 | 0 / 0 |
| OpenBSD kill(2) | 396 | 19 | 21 | 53 | 16% | 18 | 97 | 0 / 0 |
| PostgreSQL 14, MVCC introduction | 233 | 10 | 23 | 44 | 0% | 15 | none | 0 / 0 |
| Go memory model (2014 text) | 499 | 25 | 20 | 34 | 12% | 33 | 60 | 0.6 / 0.6 |
| Effective Go, defer | 174 | 8 | 22 | 30 | 0% | 21 | 31 | 1.1 / 0 |
| Python Descriptor HowTo, primer | 363 | 28 | 13 | 40 | 25% | 9 | 156 | 0.8 / 0.8 |
| Pro Git, Snapshots, Not Differences | 293 | 14 | 21 | 38 | 0% | 21 | 43 | 1.7 / 0.7 |
| Redis EXPIRE | 246 | 10 | 25 | 49 | 10% | 5 | 84 | 0 / 0 |
| Rust Book, What Is Ownership? | 899 | 41 | 22 | 44 | 5% | 14 | 323 | 3.3 / 0 |
| Crafting Interpreters, garbage collection | 514 | 35 | 15 | 35 | 20% | 21 | 340 | 0 / 1.0 |
| Varnish, Notes from the Architect | 761 | 30 | 25 | 76 | 10% | 16 | 113 | 0.7 / 0.4 |
| Django, Design philosophies | 280 | 19 | 15 | 35 | 26% | 16 | 49 | 0 / 0 |
| RFC 9000 (QUIC), streams | 332 | 21 | 16 | 34 | 19% | 12 | 44 | 0 / 0 |

Together: 348 sentences, mean 18 words, 5 em dashes in 6,413 words.

#### 1. cat(1), Unix Seventh Edition

- Sentence 1 gives operation, input and output: reads each file in sequence and writes it to the standard output. — [cat.1](https://github.com/dspinellis/unix-history-repo/blob/Research-V7/usr/man/man1/cat.1)
- Sentences 2 and 3 show two commands inside the grammar of one sentence ("Thus … prints the file and … concatenates the first two"). The second explains the program's name.
- The missing argument comes with its condition first: "If no file is given, or if the argument '-' is encountered, cat reads from the standard input."
- The last sentence gives a default with a figure (512-byte blocks) and both exceptions after "unless".
- BUGS shows the two literal commands that destroy their input.
- Left out: history, benefit, any reason. The `-u` option is never defined by itself, only named in the exception.

#### 2. fork(2), Unix Seventh Edition

- "Fork is the only way new processes are created." The first sentence states the call's role in the system and not only its effect. — [fork.2](https://github.com/dspinellis/unix-history-repo/blob/Research-V7/usr/man/man2/fork.2)
- Then sameness, then the one difference: the new process is a copy, and "the only distinction" is the return value.
- The process ID gets a range (1 to 30,000) and a user (`wait`).
- Paragraph 2 states a fact (open files are shared) and then what it is for (standard input, output and pipes).
- Failure is a list of three conditions under "Returns −1 … if". No example and no advice.

#### 3. Kernighan, UNIX for Beginners

- It opens with praise ("easy to learn and use") and turns to the reader's trouble in sentence 2: a beginner does not know where to start. The purpose follows. — [beginners](https://github.com/dspinellis/unix-history-repo/blob/Research-V7/usr/doc/beginners/u1)
- A warning says that systems differ, and then commits: in doubt, the paper describes Version 7.
- The login steps are a chain of symptom and action: "If it types garbage, you may be at the wrong speed; check the switches." If that fails, press break; if that fails, ask a guru.
- Categories come with real product names (Terminet 300, HP2640, Tektronix 4014).
- It lists its five sections and says for three of them what they will not cover.

#### 4. Lamport, State the Problem Before Describing the Solution

- Sentence 1 gives the rule and its origin. Sentences 2 and 3 say where it is broken and name one field. — [PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/State-the-Problem-Before-Describing-the-Solution.pdf)
- Two numbered lists with nearly identical wording follow, three items against four, so the added step shows without comment.
- The gain is stated as a consequence for the reader (two solutions can be compared) and then as experience: the step has more than once shown Lamport that an algorithm did not do what was wanted.
- Two sentences start with "This" and no noun, against Widom's rule. Both are clear.
- Left out: a sample paper, a citation. The limit (papers that state no problem at all) is one bracketed sentence at the end.

#### 5. SQLite, header comment of `btreeInt.h`

- Sentence 1 says what the file implements, and sentence 2 sends readers who need the theory to pages 473–480 of Knuth. — [btreeInt.h, 3.39.4](https://github.com/sqlite/sqlite/blob/version-3.39.4/src/btreeInt.h)
- "The basic idea" is one sentence with two quantities (N entries, N+1 pointers). A diagram follows at once.
- Three parallel sentences state the ordering of the keys. The cost is a formula whose variable is defined in the same sentence.
- Terms get names after their description: key and data are combined to form the "payload"; payload and pointer form a "Cell". The next sentence uses the new name as its subject.
- Special values and limits come with the rule: "A page number of zero indicates 'no such page'. The page size can be any power of 2 between 512 and 65536."
- No adjective of praise and no "you". A sentence announces each table.

#### 6. kill(2), OpenBSD

- Sentence 1 repeats the signature in words and gives each argument its role. — [kill.2, February 2020](https://github.com/openbsd/src/blob/master/lib/libc/sys/kill.2)
- The special value 0 for the signal is explained where it appears, with its use (checking whether a process ID is valid).
- The permission rule is 53 words long. The next sentence is its one exception: "A single exception is the signal SIGCONT, which may always be sent …"
- Four entries start with "If *pid* is" (above zero, zero, −1, other negative). They cover every value.
- Left out: what a signal is, any example, any history before the HISTORY section.

#### 7. PostgreSQL, introduction to MVCC

- Sentence 1 is weak: the system has "a rich set of tools". Sentence 2 names the model and gives its acronym next to the full name. — [mvcc.sgml, 14.0](https://github.com/postgres/postgres/blob/REL_14_0/doc/src/sgml/mvcc.sgml)
- "This means that" and "This prevents" carry the next two sentences from mechanism to effect.
- The core is one memorable symmetry: "reading never blocks writing and writing never blocks reading".
- Paragraph 3 says when the older method is still right (applications that manage particular points of conflict themselves).
- Left out: example and figures. The text says "better performance" and "innovative" without support. It is the passage of the 17 that a word list would flag most.

#### 8. The Go memory model (2014 text)

- Sentence 1 is the scope as one condition: when a read in one goroutine is guaranteed to see a write in another. — [go_mem.html, go1.15](https://github.com/golang/go/blob/go1.15/doc/go_mem.html)
- Advice comes before the theory, for readers who should leave: "If you must read the rest of this document to understand the behavior of your program, you are being too clever." Three words follow: "Don't be clever."
- The definition of "happens before" comes after the fact that makes it necessary (reordering), with a two-statement example between them.
- Each rule is given as a list of conditions that must all hold, then compared with the previous rule (this pair is stronger).
- "That is," restates a formal sentence in plain words, as Knuth's "say it twice" asks.

#### 9. Effective Go, defer

- Sentence 1 says what the statement does and exactly when: "Go's defer statement schedules a function call (the deferred function) to be run immediately before the function executing the defer returns." The new term sits in brackets inside it. — [effective_go.html, go1.15](https://github.com/golang/go/blob/go1.15/doc/effective_go.html)
- Sentence 2 names the class of problem, sentence 3 the two standard cases (a mutex, a file).
- The code is a realistic function. Its comments mark the two places where the deferred call would run.
- The reasons follow the code: "two advantages. First … Second …", each tied to a mistake someone could make later.
- The surprising rule (arguments are evaluated early) comes last.

#### 10. Descriptor HowTo, Python 3.10

- "Descriptors let objects customize attribute lookup, storage, and deletion." The first sentence names three abilities in nine words. — [descriptor.rst, 3.10.0](https://github.com/python/cpython/blob/v3.10.0/Doc/howto/descriptor.rst)
- The list of sections tells each reader where to start and says that most people do not need part three.
- The first example returns the constant 10. A sentence ending in a colon introduces every code block.
- After each block the prose points at names in it (`a.x`, `a.y`, `__get__`) and says what each did.
- The text admits what the toy lacks: "This example shows how a simple descriptor works, but it isn't very useful." The next section makes it useful with directories called `songs` and `games`.

#### 11. Pro Git, Snapshots, Not Differences

- Sentence 1 says there is one major difference and what it concerns. Sentences 2 and 3 describe how other systems work, name four of them, and give the term (delta-based) in brackets after the description. — [what-is-git.asc, 2.1.300](https://github.com/progit/progit2/blob/2.1.300/book/01-introduction/sections/what-is-git.asc)
- "Git doesn't think of or store its data this way." A denial, then "Instead". The passage has said who holds the other view.
- One sentence tells what happens at a commit, and the next answers the obvious objection (unchanged files are stored as links).
- The thesis appears twice, the second time with a name ("stream of snapshots"). Its use is left to a later chapter, with a link.

#### 12. Redis, EXPIRE

- Sentence 1 is a five-word command. Sentence 2 is what happens in time. Sentence 3 gives the term: "A key with an associated timeout is often said to be volatile in Redis terminology." — [expire.md, December 2021](https://github.com/redis/redis-doc/blob/a395fc70a6d0fc1744070289efd6c92a44befe28/commands/expire.md)
- It then says which commands clear the timeout and which do not, and names three or four commands for each.
- Edge cases start with "If a key is …". One of them needs 49 words and is hard to follow.
- Changed behaviour has its own section with the version number and the reason.
- Left out: when to use it, until a pattern further down.

#### 13. The Rust Book, What Is Ownership?

- Sentence 1 puts the term in a class and gives its job (a set of rules for managing memory). Sentence 2 is the problem every program has. — [ch04-01, October 2022](https://github.com/rust-lang/book/blob/3d51f70c78162faaebcab0da0de2ddd333e7a8ed/src/ch04-01-what-is-ownership.md)
- Two known solutions come before the third: "Rust uses a third approach: memory is managed through a system of ownership with a set of rules that the compiler checks."
- The cost for the reader follows: violations do not compile, and nothing slows the running program.
- A side box explains stack and heap. Each operation is described and then named ("This is called …").
- Two analogies (plates, a restaurant) run over several sentences, longer than Evans advises. The first code comes after the box.

#### 14. Crafting Interpreters, garbage collection

- The need comes first (memory work is necessary, tedious and error-prone), then the term "managed language" with its meaning in the same sentence. — [garbage-collection.md, July 2021](https://github.com/munificent/craftinginterpreters/blob/fec1751e63cf0dc00b42b2606865f052e2864272/book/garbage-collection.md)
- The mechanism is described before the name: "The component that does this is called a garbage collector."
- A section opens with a question the reader now has (how can a machine tell which memory is not needed?) and answers it in the same paragraph.
- "Reachable" is defined after a four-line program in which one string becomes unreachable. The prose walks through that program and points at a line.
- Side remarks and jokes stand in asides, outside the argument.

#### 15. Varnish, Notes from the Architect

- "The really short answer is that computers do not have two kinds of storage any more." The conclusion comes before the history. — [notes.rst](https://github.com/varnishcache/varnish-cache/blob/varnish-7.2.0/doc/sphinx/phk/notes.rst)
- One named program (Squid) stands for the class. The text then follows one object through time with actors as subjects: Squid creates, the kernel notices, the kernel decides, Squid still thinks.
- A question asks the reader for the verdict before the alternative ("Here is how Varnish does it") is described in the same steps.
- Sentences average 25 words, one has 76, and there are spelling mistakes. The passage is liked for its argument and voice, not its polish.

#### 16. Django, Design philosophies

- Each entry states a principle with "should" and its bound: "unless absolutely necessary", "within reason". — [design-philosophies.txt, 4.1](https://github.com/django/django/blob/4.1/docs/misc/design-philosophies.txt)
- The general rule is followed by named parts: what the template system, the database layer and the view system do not know about each other.
- Judgements are flat: "Redundancy is bad. Normalization is good." A quarter of the sentences have eight words or fewer.
- The exception has a test: magic is acceptable only for a large gain that cannot be had otherwise.

#### 17. RFC 9000, streams

- Sentence 1 defines a stream by what it offers an application. The next sentences list what can happen to one. — [rfc9000.md, 2022](https://github.com/quicwg/base-drafts/blob/ca047e5ef9401d4da4670526cad0f98f5aa10c58/rfc9000.md)
- Five of the first seven sentences have "Streams" as subject. "Streams can be created by sending data." The repetition keeps the topic fixed.
- Capability and cost sit together: many streams at once, subject to flow control limits.
- The stream ID gets a size, a range and an encoding. Bits are explained one by one, then summed up in a table announced by "therefore".

#### Compared with current AI text (own count)

Rates per 1,000 words in the 33 pairs. The interval is a 95% bootstrap over pairs of the difference, Opus minus human.

| Feature | Human | Opus | Difference | Same direction in repository documents? |
|---|---|---|---|---|
| Sentence starts with a code name | 1.05 | 2.83 | +0.82 to +2.93 | yes: 0.64 ordinary, 2.06 Claude |
| List directly under a heading | 0.34 | 0.85 | +0.14 to +0.92 | slightly: 2.01 against 2.35 |
| Reason words (because, since, so, otherwise, in order to) | 4.29 | 6.55 | +1.22 to +3.30 | yes: 3.00 against 5.37 |
| Sentences of 8 words or fewer in paragraphs | 7.60 | 9.90 | +0.73 to +4.08 | no: 12.28 against 8.32 |
| "This" or "these" with a noun | 2.74 | 1.50 | −2.08 to −0.42 | yes: 2.03 against 0.91 |
| Sentences with "we" or "our" | 4.59 | 2.51 | −3.42 to −0.92 | yes: 4.05 against 0.51 |
| Sentences with a contraction | 3.95 | 2.02 | −3.17 to −0.63 | yes: 3.63 against 1.43 |
| Simply, easily, just, clearly, of course | 2.03 | 0.81 | −1.87 to −0.66 | yes: 1.58 against 0.40 |
| Example words (for example, such as, consider) | 4.43 | 3.72 | −1.92 to +0.43 | gap much larger there: 2.77 against 0.58 |
| Limits (cannot, drawback, trade-off) | 1.05 | 1.62 | −0.05 to +1.15 | no clear difference |

- Admired pages use example words at 3.76 per 1,000 words, and 88% of them have at least one. In the Claude repository documents it is 0.58 and 28%.
- Claude's repository documents hold more code names (50 per 1,000 words against 35 in admired pages). Paragraphs that introduce six or more new code names are four times as frequent (0.78 against 0.20).
- "Called *X*", with the name marked after its description, occurs in 29% of admired pages, 4% of ordinary documents and in none of the 300 Claude documents (repositories and pairs).

### Inferences

- An AI version of these pages would probably give more reasons and more code names per sentence. It would use fewer "we" and hardly any term introduced after its description. It would also put bold labels in front of paragraphs and list items (13 of the 33 Opus documents against 1 human one, [earlier measurement](../Prose%20tells%20of%20recent%20Opus%20models/doc_pairs.md)). This is read off the rates; no AI version of the 17 passages was written.
- The lack of examples is a trait of the document type more than of the model. With a brief for a public proposal or manual, Opus uses about as many as people do.
- "What without the why" describes human documents better than Claude's by this count. The words "because" and "so" do not show whether the reason is a good one.

### Gaps

- The SQLite pages "Appropriate Uses For SQLite" and "How SQLite Is Tested" and RFC 793 were not reachable at an official source. The SQLite source header and RFC 9000 stand in for them.
- *The TeXbook* and Beej's Guide were not close-read. SICP, Beej's Guide and the Django manual are in the counts.
- Excerpts were chosen by hand, so the table shows what admired texts can do and not how often.

## Which habits recur, and which advice do admired texts break?

### Takeaway

Seven habits recur across unrelated projects. Several popular rules are broken by admired texts so often that a linter should not enforce them.

### Cited Findings

#### Habits that recur (own reading of the 17 passages)

| Habit | Where |
|---|---|
| The first sentence says what the thing is or does | 10 of 17: cat, fork, SQLite, kill, Go memory model, defer, Descriptor, Redis, Rust, RFC 9000 |
| A thing is described, then named | 7: SQLite, Go memory model, Pro Git, Redis, Rust, Crafting Interpreters, RFC 9000 |
| An exception or bound sits in the same or the next sentence | cat, fork, kill, Go memory model, Django, RFC 9000 |
| Conditions come before the action | cat, kill, Redis, SQLite, UNIX for Beginners |
| Special values are explained where they appear | kill (0, −1), SQLite (page 0), fork (return 0) |
| Figures are a range or carry a unit | cat, fork, SQLite, RFC 9000 |
| The first example comes within about 100 words | 8: cat, defer, Pro Git, RFC 9000, Django, Go memory model, Redis, kill |

- In admired pages, 87% of commands that carry a condition put the condition first; in ordinary documents 75%, in Claude's 60%. The pairs show no difference (88% and 86%). The count is small: 189 late conditions in all three groups. (own count)
- Admired pages place 15% of their lists directly under a heading, ordinary documents 39% and Claude's 52%. Without reference headings such as function names or "See also", it is 5%, 33% and 39%. (own count)
- Admired pages put 3% of code blocks directly under a heading, ordinary documents 9%, Claude's 23%. (own count)

#### Advice that admired texts openly break (own count)

| Advice | What admired texts do |
|---|---|
| Never "this" without a noun (Widom, Ullman) | 81% of admired pages do it. Half of all sentences that open with "this" or "these" lack a noun, in every group |
| Do not start a sentence with a symbol (Knuth, Halmos) | 44% of admired pages start a paragraph sentence with a code name; kill(2) starts with an argument name |
| No list of sections (Peyton Jones) | 21% of admired pages have a "this section describes" sentence; Descriptor HowTo, UNIX for Beginners and RFC 9000 list their parts |
| No forward references | 40% of admired pages have one |
| Never "simply", "just", "of course" | 71% of admired pages use such a word; 17% use "obviously", "of course" or "trivially" |
| No "note that" | 49% of admired pages |
| No `foo` and `bar` (Evans) | 16% of admired pages use them in code |
| Drop an analogy after two sentences (Evans) | the Rust Book carries two of them across a side box |
| Avoid the passive at all costs (Peyton Jones), keep sentences short | kill(2) and RFC 9000 are largely passive; Varnish, Redis and PostgreSQL average 23 to 25 words |
| Vary the sentence openings | RFC 9000 repeats its subject on purpose |

### Inferences

- "Broken by admired texts" and "harmless" are different things. The earlier notes report that ambiguous pronouns do harm. The count shows only that a pattern for "this" plus a verb finds clear cases nearly always.
- A list of sections is useful when it tells readers which part to skip, as Descriptor HowTo does. A lint message could ask for that and leave the list alone.
- A denial ("not this way, instead …") is justified when the text has just said who holds the other view, as Pro Git does.
- Register decides about "you" and "we": 10 of the 17 passages use no "you" at all, the tutorials use a lot. A linter should not push either way.

### Gaps

- "Admired" means that projects are often recommended. Nobody has rated these pages one by one, and liking a project may have little to do with its sentences.
- The reading was done by one reader, who is a language model.

## Which advice names something a program can see in the text?

### Takeaway

Four checks separate admired pages from other documents and leave few false alarms: a long document without an example, a list or code block straight under a heading, and paragraphs crowded with new code names. Most of the pronoun, symbol and "simply" rules do not pass that test.

### Cited Findings

All figures are own counts.

- **No example.** Of documents with 800 or more words, 4% of admired pages have no example word, 21% of ordinary ones and 64% of Claude's. With "and no code block" added: 2%, 13% and 30%. In the pairs: 1 of 21 human documents and 0 of 14 by Opus.
- **Crowded paragraphs.** More than one paragraph with six or more new code names per 1,000 words: 5% of admired pages, 3% of ordinary documents, 32% of Claude's; in the pairs 15% of the human documents and 30% of Opus'. Above two per 1,000 words: 1%, 1%, 13%.
- **What the hits look like.** In a sample of 14 hits per group, most admired hits list variants of one thing (`modp1`, `modp2`) or walk through one example. Most Claude hits pack files, fields and commands of different kinds into one sentence.
- **Late condition.** Many hits are correct prose ("Use X if Y" as a guide to choosing). In a sample of 14 from admired pages, about 4 would read better the other way round.
- **Acronym expanded too late.** 23 cases in 443 admired pages. About half of a sample of 14 are real: the short form is used, and the long form follows only later. The others are common abbreviations or expansions inside another name.
- **Acronym never expanded.** 73% of the acronyms in admired pages and 90% in Claude's have no expansion in the file. This is too noisy without a list per project.
- **A term used before the sentence that defines it.** 44% of marked definitions in admired pages have an earlier use of the word, mostly in its everyday sense. Too noisy.
- **"This" in two sentences running** (Knuth): 8% of admired pages, none of the others. No use as a sign of poor text.
- **Two questions in one paragraph:** 9% of admired pages, 2% of ordinary, 1% of Claude's. Questions belong to good tutorials.
- **Code explained afterwards.** The text after a code block names something from it in 51% of admired, 36% of ordinary and 58% of Claude's blocks. No use as a sign.
- **Longest stretch without an anchor** (no code, digit or example word): median 103 words in admired pages and 52 in Claude's. The 90th percentile of admired pages is 358 words. "An example within N paragraphs" would therefore need a limit above 350 words, and it would find people more often than Claude.

### Inferences

- The strongest candidates concern the document and the block. The earlier notes came to the same result from a different side.
- "No example" should be a question to the author, and only for documents that explain. Status reports, runbooks and decision records often need none, and most Claude documents in the sample are of that kind.
- Absence rules cannot point at a line. The message can point at the longest paragraph without an example.
- Moves that admired texts make cannot be demanded, since most good pages lack any one of them. They fit into the hint of another rule: "describe it first, then name it", or "say in one sentence what the list holds".

### Gaps

- Precision was judged on samples of up to 14 hits per rule and group, by one reader. No second rater.
- The scripts were run in a scratch directory and are not kept.
- The rows marked "not counted" below were not run.
- No reader test exists for any of these candidates. The figures show where good and ordinary documents differ, not what readers gain.

### Moves a linter could check

"Alarms" gives the share of documents, or the rate per 1,000 words, in admired / ordinary / Claude documents.

| Move or fault | Source | What to match | Expected false alarms | Example from an admired text | Verdict |
|---|---|---|---|---|---|
| Long document without an example | Evans 11, Peyton Jones | 800 or more prose words, no "for example", "such as", "e.g.", "consider", "suppose"; optionally no code block | 4% / 21% / 64%; with "no code block" 2% / 13% / 30%. Status reports and decision records | cat(1) shows a command after 13 words | build, as a question |
| List without a sentence that says what it holds | Tufte | list of 2 or more items directly after a heading; skip headings with code, brackets, versions, "See also", "References" | share of lists 5% / 33% / 39%. Checklists, agendas, link lists | RFC 9000: a sentence says that two bits give four stream types, then the table lists them | build |
| Paragraph crowded with new code names | Evans 8, Halmos, Knuth | 6 or more code spans not seen before in one paragraph of 25 or more words; report above 1 per 1,000 words | 5% / 3% / 32% of documents. Lists of variants, instruction names | SQLite introduces "payload", then "Cell", one per sentence | build, as density |
| Code block without a lead-in | Knuth (homework style), Descriptor HowTo | code directly after a heading; skip "Example", "Synopsis", "Usage" and code headings | share of blocks 1% / 7% / 16%. "Run the tests" with one command | Descriptor HowTo: every block follows a sentence with a colon | build, as a hint |
| Run of code blocks without words between | Knuth | code directly after code, both 3 lines or more | share of blocks 6% / 1% / 4%. Command and output, one example in several languages | defer: code, then two reasons | hint only |
| Acronym expanded after its first use | Ernst, Knuth | first use of ABC earlier than "Long Form (ABC)" in the same file | 23 cases in 443 / 3 / 1; about half real. Expansion inside another name | PostgreSQL gives "Multiversion Concurrency Control, MVCC" at first use | build, rare but clear |
| Command before its condition | Procida, V7 manual | in an ordered list: line starts with an imperative and has "if", "unless" or "when" after 6 or more words | 0.10 / 0.29 / 0.11 per 1,000 words; many are fine ("Use X if Y") | "If no file is given … cat reads from the standard input" | hint, steps only |
| Warning after the dangerous step | kill(2), cat(1) BUGS | "before you", "make sure", "first" in the step after a command with `rm`, `drop`, `delete`, `--force` | not counted; steps in a deliberate order | cat(1) names the two commands that destroy input | try |
| Wrong way not marked as wrong | Evans 12 | code after "naive", "tempting", "might try", "could write" with no "wrong", "fails", "don't", "instead" within one paragraph | not counted; irony, history | Descriptor HowTo says its toy "isn't very useful" | try |
| Command without a reason | Evans 13, Procida | "must", "never", "do not" in guides, with no "because", "so", "otherwise", "to" in that or the next sentence | not counted; reference pages and RFCs state rules without reasons by design | defer: both reasons name a mistake it prevents | try in guides only |
| Limit without its exception, default without its value | V7 manual, kill(2) | "by default" in a sentence without a number or code span | not counted; a default can be behaviour | cat(1): 512-byte blocks "unless the standard output is a terminal" | try |
| Heading restated by "This" or "It" | Knuth (self-contained statements) | first sentence under a heading starts with "This is", "These are" | 13% / 13% / 6% of documents. "It is possible to …" and answers under question headings | fork(2) starts with its own name | hint; leave out "It is" |
| First sentence that does not say what the thing is | Effective Go, man-pages(7) | in pages headed by a code name: first sentence has neither that name as subject nor a verb at the start | not counted; pages that begin with a warning or a version note | "Descriptors let objects customize attribute lookup, storage, and deletion." | try for reference pages |
| Several analogies, or one that runs on | Evans 3 | "continuing the analogy", or two sentences running with "think of", "imagine", "like a" | analogy words in 50% / 15% / 5% of documents | Rust Book: plates and a restaurant | reject as a fault |
| Partial list presented as complete | Write the Docs | "etc.", "and so on" at the end of a list | 36% / 28% / 6% of documents; harmless in descriptions | kill(2) covers every value of `pid` | reject, or hint in reference pages |
| Two code names side by side with no word between | Knuth 1 | code span, space, code span | 0.12 / 0.03 / 0.10 per 1,000 words; mostly commands with arguments | SQLite defines M in the sentence that uses it | reject |
| Sentence starts with a symbol or code name | Knuth 2, Halmos | sentence starts with a code span | 44% / 16% / 59% of documents | kill(2) starts with `sig` | reject alone; density could join the crowding rule |
| "This" without a noun | Widom, Ullman | "This is", "This means", "That makes" at the start | 81% / 59% / 46% of documents | Lamport, twice in 16 sentences | reject |
| "Obviously", "of course", "trivially" | Kubernetes and others (earlier notes) | word list | 17% / 4% / 2% of documents | Crafting Interpreters uses "of course" | reject as an AI sign; a house rule at most |
| "This section describes" | Peyton Jones | self-reference and a verb of telling | 21% / 10% / 3% of documents | Descriptor HowTo says who should read which part | reject, or ask for reading advice |
| Forward reference | cumulative order, Write the Docs | "described below", "in the next section", "we'll see" | 40% / 23% / 25% of documents | Pro Git points to its chapter on branching | reject |
| Question in prose | often advised, source not found | sentence ends in "?" | 32% / 12% / 5% of documents | Crafting Interpreters answers in the same paragraph | reject; only a question at the end of a section is a candidate |
| `foo`, `bar` in code | Evans 5 | word list in code blocks | 16% / 4% / 1% of documents | Descriptor HowTo uses `songs` and `games` | hint at most |
| Acronym never expanded | Ernst, Evans 6 | capitals without an expansion in the file | 73% / 86% / 90% of acronyms | – | reject without a list per project |
| Term used before its definition | Knuth, Write the Docs | marked term in "called *X*" with an earlier plain use | 44% / 42% / 33% of definitions | Rust Book describes, then names | reject; everyday senses |
