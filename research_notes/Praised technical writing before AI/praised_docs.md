# Praised software documentation before November 2022

Companion file: `praised_docs.csv` in this folder. It has 72 rows with the columns name, kind, sources, mentions, first_year, last_year, git_url, docs_path, format and reasons, sorted by `sources`.

**How to read the evidence.** news.ycombinator.com, hn.algolia.com, two HN mirrors, dev.to, zapier.com, nordicapis.com, web.archive.org and writethedocs.org could not be reached from this session. The search tool refuses reddit.com and stackoverflow.com. So most of the Hacker News evidence comes from a search engine's extract of each thread, not from the full page. Quotes marked [S] are the fragments that extract presented as the commenter's words, so they may be condensed. Two sources were read in full: the beautiful-docs list and the Write the Docs newsletters. Both were read from their GitHub repositories, and both are marked [R]. Commenters are not named.

## Which documentation do developers name when asked for the best they have read?

### Takeaway
Before November 2022, the documentation most often named as the best by independent sources was **Stripe** (10 sources) and **Django** (9). After them came **SQLite**, the **FreeBSD Handbook** and **Laravel** (6 each), then **PostgreSQL** and **MDN** (5), and **K&R**, the **PHP manual** and **DigitalOcean's tutorials** (4). The next group has 3 sources each: Qt, the ZeroMQ Guide, OpenBSD man pages, Python, Elixir, the Rust Book and the Arch Wiki. Below that the evidence is thin, with one or two sources per item. Most "best-of" sources are Hacker News threads, so HN taste dominates the ranking.

### Cited Findings

#### Counting rule
- One source is one independent venue: one thread, one list, one forum topic, one blog post, or one newsletter series. Each comment or entry inside a source is one mention.
- "Best-of" sources count in full. These are threads or lists that ask for the best or great documentation.
- Praise found in other HN threads that are about the project itself (topic threads) counts as one source per thread, capped at 2 per item. The cap keeps my uneven search effort from driving the ranking.
- A name counts for a thread only when a search extract tied it to that thread. Names whose thread attribution stayed unclear are listed as "unverified" and are not counted.
- Praise from November 2022 onwards is listed separately as "later" and is not counted.
- `mentions` in the CSV is a lower bound. I seldom saw the full threads.

#### Source ledger (before Nov 2022)
| id | source | date | names it supports (confirmed) |
|---|---|---|---|
| B2 | [Ask HN: best documentation you've ever read (or written)?](https://news.ycombinator.com/item?id=11048858) | Feb 2016 | Mathematica, FreeBSD Handbook, git docs, ZeroMQ Guide, Stripe |
| B3 | [Ask HN: good examples of technical docs? Bad examples?](https://news.ycombinator.com/item?id=12226082) | Aug 2016 | Django (confirmed); PostgreSQL, SQLite, OpenBSD/FreeBSD/Perl man pages, Redis, Matlab, Elixir, Vim, Emacs, Stripe (unverified) |
| B4 | [Ask HN: Software project with best documentation?](https://news.ycombinator.com/item?id=16676107) | Mar 2018 | Java API docs, Qt |
| B5 | [Ask HN: What's the best documentation you've ever read?](https://news.ycombinator.com/item?id=17399340) | Jun 2018 | scikit-learn, MDN, node-postgres, Gentoo Handbook, K&R |
| B6 | [Ask HN: best API documentation you have ever seen?](https://news.ycombinator.com/item?id=17905919) | Sep 2018 | Stripe (most named), Twilio, PostgreSQL, SQLite, Django, Auth0, Lua manual, Tandem/DEC VMS manuals |
| B7 | [Ask HN: Examples of good technical writing?](https://news.ycombinator.com/item?id=31630915) | Jun 2022 | K&R, PHP docs, Django, SQLite briefing, AWS Builders' Library, Old New Thing, TCP/IP Illustrated, Petzold's *Code*, *Pragmatic Programmer*, CLtL2, Turbo Pascal 3.0 manual, AWK book |
| B8 | [Ask HN: Which are your favorite developer docs?](https://news.ycombinator.com/item?id=31642439) | Jun 2022 | PostgreSQL, Flask, Django, Stripe, MDN, Lua, Linux kernel docs, SQLite, Elixir |
| B9 | [Ask HN: What open source projects have great documentation?](https://news.ycombinator.com/item?id=32131918) | Jul 2022 | Gentoo, FreeBSD, ZeroMQ, Vue, Laravel, GitLab, Svelte, SQLite, Fossil, Emacs, Python, PostgreSQL, Polars, Streamlit, spaCy, BearSSL, OpenBSD |
| B10 | [Ask HN: best config file documentation?](https://news.ycombinator.com/item?id=32697684) | Sep 2022 | nginx docs, php.ini, sendmail config, FreeBSD default configs |
| B12 | [Ask HN: best SDK documentation you've ever read?](https://news.ycombinator.com/item?id=32794330) | Sep 2022 | Stripe, Qt + MSDN ([comment](https://news.ycombinator.com/item?id=32795290)), Inside Macintosh, Win32, cppreference, FreeBSD/NetBSD man pages + Handbook, TeXbook, K&R |
| B13 | [Ask HN: Well-written Technical Books?](https://news.ycombinator.com/item?id=13250155) | Dec 2016 | SICP, K&R, Petzold's *Code*, GEB, *Real-Time Rendering*, AIMA (the original poster's examples); Hamming, *I Am Error* (from commenters) |
| B15 | beautiful-docs, a GitHub list started 2012 by PharkMillups and now at [matheusfelipeog/beautiful-docs](https://github.com/matheusfelipeog/beautiful-docs). I read it at commit 5d60285 (2022-06-14) [R] | 2012–2022 | 50 entries before the cutoff, including Redis, Django, FreeBSD Handbook, Rails Guides, Stripe, Qt, Underscore, Go by Example (2012), Laravel, Rust guides, SQLAlchemy, Wolfram, MongoDB (2014) and DigitalOcean API (2016). Vue, the Go docs and FastAPI were added in Nov 2022, and PostgreSQL in 2024: those are later |
| B16 | [dev.to: What are some examples of great documentation?](https://dev.to/ben/what-are-some-examples-of-great-documentation/comments) | ~2017 | Django, Stripe |
| B17 | [dev.to: Favorite examples of clear, understandable documentation?](https://dev.to/rachel_cheuk/favorite-examples-of-clear-understandable-documentation-1dmi) | Jul 2020 | scikit-learn, Laravel, Vue, early PHP docs, DigitalOcean API, tidyverse, Spring, Gatherer |
| B19 | [SitePoint: What's the best documentation you have ever read?](https://www.sitepoint.com/community/t/whats-the-best-documentation-you-have-ever-read/347549) | Feb 2020 | Laravel, RxJS, Angular, Intel SDM, Oasis/THEOS manuals |
| B20 | [Product Hunt: best dev docs you've read, and why?](https://producthunt.com/discussions/what-are-the-best-dev-docs-you-ve-read-and-why) | ~2021 | Material UI, Stripe, Algolia |
| B21 | Write the Docs newsletters [R]: [Feb 2017](https://github.com/writethedocs/www/blob/main/docs/blog/newsletter-february-2017.rst), [Sep 2017](https://github.com/writethedocs/www/blob/main/docs/blog/newsletter-september-2017.rst), [Oct 2018](https://github.com/writethedocs/www/blob/main/docs/blog/newsletter-october-2018.rst), [May 2019](https://github.com/writethedocs/www/blob/main/docs/blog/newsletter-may-2019.rst) | 2017–2019 | Stripe (3 mentions), Django (2) |
| B24 | [Ask HN: How to document your *project*](https://news.ycombinator.com/item?id=16768349) | Apr 2018 | ZeroMQ Guide |
| B25 | [Ask HN: best maintained how-to sites for Linux?](https://news.ycombinator.com/item?id=26997498) | Apr 2021 | Arch Wiki ([comment](https://news.ycombinator.com/item?id=26997749)) |
| F09 | [David Fischer's blog](https://davidfischer.name/2009/11/) | Nov 2009 | Django |

Not counted:
- [Ask HN: How do I write good documentation?](https://news.ycombinator.com/item?id=8414714) (2014). One extract named Django, Symfony, Rails and the TeXbook in it, and a second search could not confirm them.
- [Ask HN: What's the best technical eBook?](https://news.ycombinator.com/item?id=7998382) (2014) and [Ask HN: best written programming books?](https://news.ycombinator.com/item?id=9757609) (2015). Their names were not tied to the thread.
- Lobsters, where one commenter called Vim's help "the best documentation of any tool I've ever used" [S] ([search hit](https://lobste.rs/s/rwvh6g/examples_are_best_documentation)). That thread is from 2025 or its date is unknown.

#### Ranked list, top 30 (full list in the CSV)
| # | documentation | kind | sources | mentions ≥ | years | praise in readers' words |
|---|---|---|---|---|---|---|
| 1 | Stripe API docs | API reference + guides | 10 (B2, B6, B8, B12, B15, B16, B20, B21, 2 topic threads) | 18 | 2012–2022 | "the gold standard on API documentation" [S]; code samples "copy-paste ready using your own pre-populated credentials" [S] ([B6](https://news.ycombinator.com/item?id=17905919)); "Multiple languages, example code, good detail on the API" [R] (B15) |
| 2 | Django docs | tutorial + topic guides + reference | 9 (B3, B6, B7, B8, B15, B16, B21, F09, 1 topic thread) | 13 | 2009–2022 | "Clearly noting what versions things changed. Ability to switch versions at the click of a button." [S] ([B3](https://news.ycombinator.com/item?id=12226082)); "the most complete documentation i've seen" [S] (B16); "the best documented project I've worked with" [S] (F09) |
| 3 | SQLite docs | reference + design notes | 6 (B6, B7, B8, B9, 2 topic threads) | 9 | 2018–2022 | "frequently better than blog posts or SO questions about my issues" [S] (B6); railroad diagrams are "such a perfect unambiguous explanation of sqlite's grammar" [S] ([topic thread](https://news.ycombinator.com/item?id=17041591)); SQLite briefing "a model of simple bullet-point presentation of complex material" [S] (B7) |
| 4 | FreeBSD Handbook | OS handbook | 6 (B2, B9, B12, B15, 2 topic threads) | 8 | 2012–2022 | "comprehensive, yet not too dense" [S] (B2); "there is no Linux distro today with a handbook like the FreeBSD handbook" [S] ([2020–21 threads](https://news.ycombinator.com/item?id=29566806)); "Clean and direct documentation of an OS" [R] (B15) |
| 5 | Laravel docs | framework guide | 6 (B9, B15, B17, B19, 2 topic threads) | 8 | 2014–2022 | "Easily-readable and well-organized docs" [R] (B15); "documentation is amazing" [S] ([2019 comment](https://news.ycombinator.com/item?id=18929657)); "an almost perfect mix of examples and detailed reference" [S] |
| 6 | PostgreSQL manual | manual | 5 (B6, B8, B9, 2 topic threads) | 9 | 2016–2022 | "they have a human feel to them and I usually get the answer I want pretty quickly" [S] (B6); "almost every explanation comes with several clear examples" [S] ([topic threads 2016–20](https://news.ycombinator.com/item?id=21040625)) |
| 7 | MDN Web Docs | web reference + guides | 5 (B5, B8, B12, 2 topic threads) | 7 | 2018–2022 | "the gold standard for comprehensive API reference" [S] ([2020](https://news.ycombinator.com/item?id=24139198)); "the best browser frontend reference" [S] ([2020](https://news.ycombinator.com/item?id=22758987)) |
| 8 | K&R, *The C Programming Language* | book | 4 (B5, B7, B12, B13) | 5 | 2016–2022 | praised for clarity and conciseness: no other language manual matches it [S] (B7) |
| 9 | PHP manual | language reference | 4 (B7, B17, 2 topic threads) | 6 | 2017–2022 | "PHP.net documentation was always better than the rest" [S] ([2017](https://news.ycombinator.com/item?id=14885527)); early PHP docs "gave clear examples for each function" [S] (B17) |
| 10 | DigitalOcean tutorials + API docs | tutorials, API reference | 4 (B15, B17, 2 topic threads) | 6 | 2016–2020 | "These docs are stellar. Examples are abundant" [R] (B15); "updated, well written and very complete" [S] ([2018](https://news.ycombinator.com/item?id=18658709)) |
| 11 | Qt docs | C++ reference + examples | 3 (B4, B12, B15) | 4 | 2012–2022 | "Very comprehensive documentation with tutorials and guides and great examples" [R] (B15); "Qt and MSDN are the best" [S] ([B12](https://news.ycombinator.com/item?id=32795290)) |
| 12 | ZeroMQ Guide | library guide | 3 (B2, B9, B24) | 3 | 2016–2022 | useful "about learning about distributed systems in general" [S] (B2); "the documentation alone is almost worth using the library for" [S] (B9) |
| 13 | OpenBSD man pages | man pages | 3 (B9, 2 topic threads) | 5 | 2009–2022 | "OpenBSD has the best-written man pages in all of Unix" [S] ([2014](https://news.ycombinator.com/item?id=7072295)); OpenBSD's chmod page "has several examples with explanations" [S] ([2019](https://news.ycombinator.com/item?id=20028763)) |
| 14 | Python docs | tutorial + library reference | 3 (B9, 2 topic threads) | 5 | 2011–2022 | "miles ahead of PHP or C++" [S]; the tutorial is "one of the most concise introductions to Python I've read" [S] ([2016](https://news.ycombinator.com/item?id=12450905)) |
| 15 | Elixir docs / HexDocs | language reference | 3 (B8, 2 topic threads) | 4 | 2017–2022 | "documentation is considered a 'first-class citizen'" [S] ([2017](https://news.ycombinator.com/item?id=14789221)); HexDocs "integrated and standardized from the start" [S] ([2019](https://news.ycombinator.com/item?id=19975617)) |
| 16 | The Rust Programming Language (Book) | language book | 3 (B15, 2 topic threads) | 5 | 2014–2020 | "conversational, accessible style" [R] (B15); "I never learn well from programming books, but I did from the Rust book" [S] ([2020](https://news.ycombinator.com/item?id=23160975)) |
| 17 | Arch Wiki | community wiki | 3 (B25, 2 topic threads) | 4 | 2021–2022 | "very useful (surprisingly even for other distros)" [S] (B25); "much of the content from the ArchWiki is applicable across distros" [S] (2022) |
| 18 | Beej's Guide to Network Programming | tutorial | 2 (4 topic threads, capped) | 7 | 2012–2021 | "The writing is so clear and concise that it's a pleasure to read" [S]; "hands down the best resource" [S] ([2021](https://news.ycombinator.com/item?id=27653238)) |
| 19 | Crafting Interpreters | web book | 2 (topic threads 2019–22, capped) | 5 | 2019–2022 | "super well-written and informative on a previously opaque topic" [S] ([2021](https://news.ycombinator.com/item?id=28445174)) |
| 20 | Lua reference manual | single-page reference | 2 (B6, B8) | 3 | 2018–2022 | "complete syntax/semantic of the language on a single page" [S] (B6) |
| 21 | Mathematica / Wolfram reference | language reference | 2 (B2, B15) | 2 | 2014–2016 | thorough, and "examples can be evaluated in place" [S] (B2) |
| 22 | Vue.js guide | framework guide | 2 (B9, B17) | 3 | 2020–2022 | docs written so a reader "could build an app over a weekend" [S] (B9) |
| 23 | Gentoo Handbook | OS handbook | 2 (B5, B9) | 2 | 2018–2022 | "comprehensive yet clear" [S] |
| 24 | FreeBSD / NetBSD man pages | man pages | 2 (B12, 1 topic thread) | 3 | 2020–2022 | a commenter "wrote a toy device driver using only the man pages" [S] (B12) |
| 25 | Twilio docs | API docs + tutorials | 2 (B6, 1 topic thread) | 4 | 2018–2019 | "Stripe is probably the best but I think Twilio is a close second" [S] (B6) |
| 26 | scikit-learn docs | user guide + examples | 2 (B5, B17) | 2 | 2018–2020 | many examples plus "the theory behind each algorithm" [S] (B5) |
| 27 | Petzold, *Code* | book | 2 (B7, B13) | 2 | 2016–2022 | "Each step is explained with no logical leaps" [S] (B7) |
| 28 | Pro Git | book | 2 (2 topic threads, 2014, 2022) | 2 | 2014–2022 | its internals chapter is "a gem" [S] ([2022](https://news.ycombinator.com/item?id=32091955)) |
| 29 | Rails Guides | framework guides | 2 (B15, 1 topic thread) | 2 | 2012–2021 | "the best developer docs in the industry" [S] ([2021](https://news.ycombinator.com/item?id=29458038)) |
| 30 | Go spec / Effective Go | spec + guide | 2 (2 topic threads) | 2 | 2020–2022 | "An actually readable spec" [S] ([2020](https://news.ycombinator.com/item?id=24887521)); "very short and readable" [S] ([2022](https://news.ycombinator.com/item?id=31556382)) |

Rows 31–72 in the CSV have one source each. They are SICP, Win32/MSDN, Inside Macintosh, cppreference, the TeXbook, TCP/IP Illustrated, Tandem/DEC manuals, the Java API docs, the Linux kernel Documentation/, Flask, the git docs, Auth0, node-postgres, Redis, the Emacs manuals, GitLab, Svelte, Polars, spaCy, nginx, php.ini, Go by Example, SQLAlchemy, Symfony, Underscore, *Learn You Some Erlang*, *Why's (Poignant) Guide*, Linode, MongoDB, Moment.js, Bootstrap, the Riak Pipe README, Material UI, the Intel SDM, the AWS Builders' Library, *The Old New Thing*, the Elm guide, the jq manual, ripgrep, Angular, tidyverse and *Thinking Forth*.

#### Checked and found weak or absent before Nov 2022
- **Redis** has only the beautiful-docs entry, which says "Pretty close to perfect" [R]. The HN praise for trying commands on the page appears in a [2023 thread](https://news.ycombinator.com/item?id=34820382).
- **Vim** and **Matlab**: the HN mentions could not be tied to a pre-2022 thread.
- **Requests** and **Flask**: one mention each.
- **The TeXbook**: one mention (B12).
- **SICP**: one counted source (B13).
- **Twilio**: two sources.
- **Varnish, D3, curl and React**: no pre-2022 praise found in my searches. A search for Varnish documentation turned up only praise for Poul-Henning Kamp's essays ([2021](https://news.ycombinator.com/item?id=26819709)). React's docs got mixed remarks.

#### Praise from November 2022 onwards, not counted
- [Ask HN: example of good documentation](https://news.ycombinator.com/item?id=33682599), Nov 2022: Django, Racket, Gentoo, Ansible, Tandem.
- [Ask HN: best examples of software documentation](https://news.ycombinator.com/item?id=34820382), Feb 2023: Matlab, Emacs/texinfo, Redis, Pro Git, Rust Book, Kubernetes, pandas/NumPy, FastAPI, HAProxy.
- [Ask HN: best product documentation](https://news.ycombinator.com/item?id=35839402), May 2023: C64/VIC-20 manuals, Elixir, Mathematica, PostgreSQL, Go, Django, Vue, Laravel, Flutter, Win32, DigitalOcean API, ZeroMQ.
- [Ask HN: best documentation site](https://news.ycombinator.com/item?id=41538743), 2024.
- beautiful-docs additions: Vue (2022-11-17), Go docs (2022-11-16), FastAPI (2022-11-23), PostgreSQL (2024-05-09) [R].

#### Juried awards, which are not reader praise
- [DevPortal Awards](https://pronovix.com/blog/interviews-devportal-awards-winners-2019) winners: Adyen, TomTom, Visa, Nexmo (2019); Plaid and platformOS (2021); platformOS and Fiserv (2022) [S]. Corporate API portals judged by a jury barely overlap with what developers name.
- A Django co-creator called Django "among the best documented open source projects" in a [2011 PyCon talk](https://pyvideo.org/pycon-us-2011/pycon-2011--writing-great-documentation.html). This is self-assessment and is not counted.

### Inferences
- Two clusters lead. The first is commercial API references with live, personalised examples: Stripe, Twilio and Auth0. The second is long-lived open-source manuals kept in the same repository as the code: Django, PostgreSQL, SQLite, FreeBSD, OpenBSD and Python. For a corpus, the second cluster matters more, because its source and pre-2022 history are public.
- Hacker News dominates the evidence: 13 of the 20 counted venues are HN threads. Reddit and Stack Overflow could not be searched. The ranking therefore reflects HN readers, who lean towards backend and systems work and towards BSD. Front-end docs (Vue, React, Tailwind) and corporate portals are probably under-ranked.
- Books form a separate track: K&R, Petzold's *Code*, SICP and *TCP/IP Illustrated*. They come up when people ask for "good technical writing", not "good documentation", and almost none has public source.

### Gaps
- I could not read whole threads, so the mention counts are lower bounds and per-thread attribution relies on search extracts. Opening news.ycombinator.com or hn.algolia.com would allow exact counts per thread. So would the public HN dataset on BigQuery, which this session's permission policy did not allow.
- No Reddit (r/programming, r/technicalwriting, r/ExperiencedDevs), Stack Exchange or Quora threads could be searched, so those venues are missing entirely.
- I found no Stack Overflow Developer Survey question that names specific documentation sets, and no academic study that ranks named projects. The closest study surveyed the API docs of 33 popular open-source projects and 104 developers ([ACM 2013](https://dl.acm.org/doi/10.1145/2507065.2507076)). I could not open the paper, so its per-project findings are unknown. A search extract credited it to Treude et al. I believe the authors are Watson et al. (SIGDOC 2013), but that attribution is unverified.
- The dev.to thread by madza ("What's the best documentation you have ever read?") names Laravel, Django, Go, Vue, React/Redux, Flutter, javascript.info and "Linux wikis" [S]. Its date could not be confirmed, so it is not counted.

## Which are criticized as well as praised (polarized), and for what?

### Takeaway
Most top-ranked sets also draw specific complaints. The pattern is consistent: reference-heavy docs are faulted for weak introductions or poor search (PostgreSQL, Python, jq), and friendly tutorials are faulted for being dated or shallow (Beej, K&R, Crafting Interpreters). Corporate docs are faulted for inconsistency (Stripe, Twilio, AWS, Apple).

### Cited Findings
- **Stripe**:
  - A 2018 Ask HN was titled ["Why is Stripe API documentation lacking so badly?"](https://news.ycombinator.com/item?id=16175470).
  - One commenter said the three-column example pane "wastes a lot of space" [S] ([2017](https://news.ycombinator.com/item?id=14867913)). Another reported "multiple pieces of documentation describing the same thing but the different documentation is not consistent" [S].
  - On dev.to, the docs "can be a bit lacking when it comes to documenting references" [S] (B16).
- **PostgreSQL**: "It *is* pretty dry, though" [S] (attribution unverified). One commenter called them "the absolute worst docs" because searches land on loosely related pages [S]. Another said "pretty good reference documentation… but horrible introductory material" [S] ([topic threads](https://news.ycombinator.com/item?id=21040625)).
- **Python**: the `re` page opens with verbose paragraphs and then a long list of special characters. The docs explain "exactly how and why a library works in detail" when a reader wants a quick lookup [S] ([2016–21 threads](https://news.ycombinator.com/item?id=12450905)).
- **PHP manual**: "a lot of the time a large chunk of the comments are misleading or flat out /wrong/" [S]. Commenters also pointed to dangerous code examples in the user notes ([threads 2011–22](https://news.ycombinator.com/item?id=14885527)).
- **K&R**: "a terrible C book in 2022, and should not be recommended as an introduction" [S] ([Oct 2022](https://news.ycombinator.com/item?id=33130533)).
- **Beej's Guide**: "more than 50% of the content is filled with the author's anecdotes" [S], and "it focuses entirely on blocking I/O and select()" [S] ([threads](https://news.ycombinator.com/item?id=26100075)).
- **Crafting Interpreters**: "doesn't really cover any advanced topic" [S]; the Java-first half was called a distraction ([2022 review](https://news.ycombinator.com/item?id=31835818)).
- **Rust Book**: "not user friendly for new learners" [S]; readers wanted exercises ([2020](https://news.ycombinator.com/item?id=23161255)).
- **FreeBSD Handbook**: "a bit intimidating and dense for beginners" [S]. Commenters alleged errors in the ZFS and ports chapters ([2020](https://news.ycombinator.com/item?id=23819777)).
- **Arch Wiki**: "doesn't give you any deep understanding of any tool" [S]; "mostly for desktop or casual server usecase" [S] (2021–22).
- **Twilio**: "SDK references vary from practically non-existent to completely unusable" [S].
- **jq**: "the docs are awful at providing a decent tutorial for new users" [S] against "very very good" [S] ([2020–21](https://news.ycombinator.com/item?id=25007745)).
- **Elm**: the guide was called excellent, but "the docs / language manual is emberassingly sparse" [S] ([2016](https://news.ycombinator.com/item?id=11846707)). The compiler error messages are praised almost universally.
- **Angular**: SitePoint praised it (B19). HN critics said it "starts out talking about things like dependency injection… instead of simply displaying how to use the framework" [S] ([2017](https://news.ycombinator.com/item?id=13946368)).
- **Java API docs**: praised as the best in B4 and for covering "side effects, runtime and memory usage" [S] (B12). Also attacked for "auto-generated API descriptors that have exactly zero usage information" [S].
- **Win32/MSDN and Gentoo**: both are praised for their past state and said to have declined ("MSDN… declined after the Visual Studio 6 era"; Gentoo "has since fallen behind") [S].
- **Elixir HexDocs**: "very lacking in terms of guide/tutorial content" [S] ([2019](https://news.ycombinator.com/item?id=19975617)).
- **Kubernetes**: "more English and less jargon" wanted, and the API reference links to moved pages [S] ([2019](https://news.ycombinator.com/item?id=21011767)).
- **Mostly criticized**:
  - Apple developer docs: "basically just the function name with added spaces" [S] ([2020](https://news.ycombinator.com/item?id=25046691), [2019](https://news.ycombinator.com/item?id=21376744)).
  - AWS: "plentiful, mostly out of date, wrong, incomplete" [S] ([2016](https://news.ycombinator.com/item?id=11092329)).
  - Haskell library docs: "0 examples" [S].
  - Azure, a "weird mix of marketing and semi-technical walkthroughs" [S], and OCaml, "essentially no examples" [S]. Both from B3, attribution unverified.

### Inferences
- The criticism is about mismatched genre more than about prose quality. Reference manuals fail newcomers (PostgreSQL, Python, jq, HexDocs), and tutorials fail as references or age (Beej, K&R). This is the split the Divio/Diátaxis framework names. HN commenters raised that framework themselves as the remedy for docs that mix tutorial, how-to and reference.
- Corpus implication: sets that are praised and also polarized (Stripe, PostgreSQL, Python, PHP, K&R) are still safe to include. The complaints are about structure, scope and age, not about unclear sentences.

### Gaps
- None of the criticism comes from Reddit or Stack Overflow, which could not be searched.
- For Stripe, I could not tell whether the criticism dates from before or after its 2022 Markdoc rewrite.

## What reasons recur across the praise, with counts?

### Takeaway
The commonest reason is examples, in about 19 of the documentation sets: plentiful, runnable, copy-paste-ready, or personalised. Next are completeness and accuracy (about 14 sets), then clear, concise or plain writing and good tone (about 11). Findability (navigation, linking, cross-reference) comes up for about 10, and version notes and up-to-dateness for about 8. Explaining concepts or the "why" comes up for about 7, interactivity for about 6, offline use for about 5, a single page for about 5, and diagrams for 3. Honesty about limits is rarely named outright; the nearest reasons are "documents all behaviours" (OpenBSD) and "covers edge cases" (Twilio).

### Cited Findings
I counted documentation sets, not comments. A set counts once for a reason when at least one source gives that reason for it in praise. Each set is followed by the source of the reason.

- **Examples, about 19 sets.**
  - Stripe: copy-paste samples with the reader's keys.
  - Django: example code on every topic.
  - PostgreSQL: "almost every explanation comes with several clear examples".
  - Redis: try commands on the page.
  - Mathematica: examples evaluate in place.
  - PHP: per-function examples.
  - scikit-learn: "many examples".
  - OpenBSD: EXAMPLES sections.
  - Laravel: "mix of examples and detailed reference".
  - DigitalOcean API: "Examples are abundant".
  - Qt: "great examples".
  - Twilio: "So many examples".
  - Auth0: inline samples with credentials.
  - node-postgres: "examples right off the bat".
  - Material UI: demos.
  - jq: "straightforward examples".
  - Elixir: doctests.
  - Go: executable examples.
  - Matlab: lots of examples, though this one is unverified.
- **Complete, thorough or accurate, about 14 sets.**
  - Django: "no missing parts".
  - PostgreSQL: "rarely a need to go outside the documentation", from beautiful-docs in 2024, so later.
  - MDN: "exhaustive".
  - SQLite: thorough.
  - FreeBSD Handbook: comprehensive.
  - OpenBSD: "documenting all possible behaviors".
  - Win32: comprehensive.
  - Twilio: covers edge cases.
  - Qt: very comprehensive.
  - SQLAlchemy: "most comprehensive".
  - Gentoo: comprehensive.
  - Arch: "accurate where other search results often aren't".
  - DigitalOcean tutorials: "very complete".
  - Perl: extensive (unverified).
- **Clear, concise, plain, well written, or a good tone, about 11 sets.**
  - Beej: plain language, funny.
  - Crafting Interpreters: conversational, funny.
  - Rust Book: conversational.
  - K&R: concise.
  - Go spec: short and readable.
  - Lua: terse.
  - Petzold: "no logical leaps".
  - PostgreSQL: "human feel".
  - Laravel: easily readable.
  - OpenBSD: "clean, short and to-the-point, as well as consistent".
  - Stripe: "well written, well structured".
- **Findable, navigable or interlinked, about 10 sets.**
  - PostgreSQL: easy to find what you need.
  - Django: interlinking.
  - Elixir: interlinking, jump to source.
  - cppreference: cross-referenced.
  - Emacs: from a key to the function to the source.
  - SQLAlchemy: "excellent linking and layout".
  - Stripe: layout.
  - Material UI: navigation.
  - Moment.js: top navigation.
  - Redis: "design and usability".
- **Version-aware and up to date, about 8 sets.**
  - Django: changes noted per version, plus a version switcher.
  - Redis: availability by version and time complexity per command.
  - nginx: per-directive version notes and defaults.
  - PostgreSQL: docs for old versions kept back to 7.2.
  - Elixir: generated from code, "so up to date".
  - FreeBSD: maintained.
  - DigitalOcean: updated.
  - Riak: "excellent use of versioning".
- **Explains concepts and the why, about 7 sets.**
  - scikit-learn: theory behind each algorithm.
  - ZeroMQ: teaches distributed systems.
  - Inside Macintosh: how the pieces fit together.
  - SQLite: insight into the engine.
  - Linux kernel: design docs.
  - Pro Git: internals.
  - Python: "exactly how and why a library works".
- **Interactive or personalised, about 6 sets.** Redis, Mathematica, the Svelte REPL, spaCy (runnable in the browser), Stripe and Auth0 (the reader's keys), and Airtable (the reader's own data).
- **Offline or local, about 5 sets.** Perl ("a lifesaver with no internet access"), Emacs, Racket (local copy), man pages in general, and Vim.
- **One page or one place, about 5 sets.** Lua (one page), Underscore ("single page"), FullCalendar, Go (learn it "without ever leaving the site"), and the SQLite briefing (bullet points).
- **Diagrams and visuals, 3 sets.** SQLite (railroad diagrams), Tailwind ("often accompanied with illustrations"), and Crafting Interpreters (hand-drawn illustrations).
- **A documentation culture or process, 3 sets.** Django ("requires that patches include updates to the relevant documentation" [S], F09), OpenBSD (man-page changes are said to be required with code changes; a commenter's claim [S]), and Stripe (a custom site with "dedicated engineers as well as writers" [R], B21).
- **Honest about limits, rarely named.** OpenBSD documents "all possible behaviors", which is "disturbingly rare" for Python libraries [S]. Twilio covers edge cases, and Javadoc covers "side effects, runtime and memory usage". Nobody praised a set specifically for stating what it does not do.

### Inferences
- For prose rules, the reasons point to a few things: show code before or beside explanation, document every behaviour and default, mark the version a behaviour changed, link heavily, and keep one register. Tutorials get a pass to be funny and conversational. References get praise for terse completeness.
- "Explains why" is valued, but mostly in long-form texts (ZeroMQ Guide, Pro Git, Inside Macintosh) rather than in references.

### Gaps
- These counts come from search extracts of the praise, not from coding every comment. They show rank order, not frequencies.

## Where can each praised set be read at a pre-November-2022 commit?

### Takeaway
Of the top 30, 21 have their source in a public git repository with history before November 2022. I checked these myself by fetching a pre-November-2022 tag or commit and confirming the docs path exists. Stripe, Twilio, Mathematica, DigitalOcean, K&R, Petzold, the Arch Wiki and the Gentoo Handbook have no public git source. The Arch and Gentoo wikis are MediaWiki only. SQLite's documentation lives in a Fossil repository, not git.

### Cited Findings
Each row was checked by fetching the named tag, or the last commit before 2022-11-01, from the repository, then confirming the docs path exists at that commit. The licence comes from the licence file at that commit; "(stated)" means it comes from the README or site instead.

| documentation | repository | docs path | format | licence | pre-cutoff commit (date) |
|---|---|---|---|---|---|
| Django | github.com/django/django | docs | reST (Sphinx) | BSD-3-Clause | 4.1.2 = 6e9c6a05f17c (2022-10-04) |
| PostgreSQL | github.com/postgres/postgres (mirror of git.postgresql.org) | doc/src/sgml | DocBook XML | PostgreSQL licence | REL_15_0 = 2a7ce2e2ce47 (2022-10-10) |
| MDN | github.com/mdn/content | files/en-us | Markdown (HTML before 2021–22) | CC BY-SA 2.5 prose, CC0 code | f63905d6d971 (2022-11-01, last before cutoff) |
| FreeBSD Handbook | github.com/freebsd/freebsd-doc (mirror of git.freebsd.org/doc) | documentation/content/en/books/handbook | AsciiDoc (DocBook before 2021) | FreeBSD Documentation Licence (BSD-2 style) | fe51c7012f7c (2022-11-01) |
| FreeBSD man pages | github.com/freebsd/freebsd-src | share/man + per-utility | mdoc | BSD-2 | release/13.1.0 = fc952ac2212b (2022-05-11) |
| OpenBSD man pages | github.com/openbsd/src (CVS mirror) | share/man + per-utility | mdoc | ISC/BSD per file (no root licence file) | 67dbf7d27d1a (2022-11-01) |
| Laravel | github.com/laravel/docs | *.md | Markdown | MIT | 2d7e76bc26fd (2022-11-01) |
| PHP manual | github.com/php/doc-en | language, reference | DocBook XML | CC BY 3.0 (stated on php.net; no licence file) | 1ae151672a7c (2022-11-01) |
| Python | github.com/python/cpython | Doc | reST | PSF | v3.11.0 = deaf509e8fc6 (2022-10-24) |
| Qt | github.com/qt/qtbase (mirror of code.qt.io) | src/*/doc, qdoc comments | QDoc | LICENSES/ dir (docs under GFDL-1.3) | v6.4.0 = bc7e63385522 (2022-09-22) |
| ZeroMQ Guide | github.com/booksbyus/zguide | chapter*.txt | text (gitdown) | CC BY-SA 3.0 | 255682498368 (2022-09-15) |
| Elixir | github.com/elixir-lang/elixir | lib/elixir/pages; @moduledoc | Markdown in source | Apache-2.0 | v1.14.1 = a285e5876b6f (2022-10-10) |
| Rust Book | github.com/rust-lang/book | src | Markdown (mdBook) | MIT / Apache-2.0 | c72f969ffd21 (2022-10-28) |
| Beej's Guide | github.com/beejjorgensen/bgnet | src | Markdown (pandoc) | no licence file; CC BY-NC-ND (stated in guide, not checked) | 46c40df1cc0a (2022-10-28) |
| Crafting Interpreters | github.com/munificent/craftinginterpreters | book | Markdown | CC BY-NC-ND 4.0 for .md text; MIT for code (LICENSE) | 01e6f5b8f3e5 (2022-02-17) |
| Lua manual | github.com/lua/lua (mirror) | manual/manual.of | custom macro text | MIT (stated; no file) | v5.4.4 = 5d708c3f9cae (2022-01-13) |
| Vue (v2 / v3) | github.com/vuejs/v2.vuejs.org; github.com/vuejs/docs | src/v2; src | Markdown | MIT | b827b10dac11 (2022-10-14); 30c3ea62a013 (2022-10-29) |
| scikit-learn | github.com/scikit-learn/scikit-learn | doc | reST | BSD-3 | 1.1.3 = ffc0f66676b4 (2022-10-26) |
| Pro Git | github.com/progit/progit2 | book | AsciiDoc | CC BY-NC-SA 3.0 | 7275372ebdb4 (2022-10-31) |
| Rails Guides | github.com/rails/rails | guides/source | Markdown | MIT code; guides CC BY-SA 4.0 (stated) | v7.0.4 = 8015c2c2cf5c (2022-09-09) |
| Go spec / Effective Go | github.com/golang/go; github.com/golang/website | doc/go_spec.html; _content/doc/effective_go.html | HTML | BSD-3 | go1.19.2 = 895664482c0e (2022-10-04); website 3c8a10182fd7 (2022-11-01) |
| git docs | github.com/git/git | Documentation | AsciiDoc | GPL-2.0 | v2.38.1 = d5b41391a472 (2022-10-06) |
| Redis commands | github.com/redis/redis-doc (archived) | commands | Markdown | CC BY-SA 4.0 | df33ee82cb8d (2022-11-01) |
| Emacs manuals | github.com/emacs-mirror/emacs | doc/emacs, doc/lispref, doc/lispintro | Texinfo | GPL-3 code, GFDL docs | emacs-28.2 = 739b5d0e52d8 (2022-09-12) |
| Vim help | github.com/vim/vim | runtime/doc | Vim help text | Vim licence | v9.0.0800 = d505c8220ddb (2022-10-19) |
| Perl docs | github.com/Perl/perl5 | pod | POD | Artistic / GPL | v5.36.0 = b3c502b60719 (2022-05-26) |
| Requests | github.com/psf/requests | docs | reST | Apache-2.0 | v2.28.1 = 4d394574f555 (2022-06-29) |
| Flask | github.com/pallets/flask | docs | reST | BSD-3 | 2.2.2 = a1c478bc93d3 (2022-08-08) |
| Linux kernel | github.com/torvalds/linux | Documentation | reST | GPL-2.0 | v6.0 = 4fe89d07dcc2 (2022-10-02) |
| Win32 (2018 conversion) | github.com/MicrosoftDocs/win32 | desktop-src | Markdown | CC BY 4.0 + MIT | 15c880247b32 (2022-11-01) |
| SICP (HTML5 edition) | github.com/sarabander/sicp | html | HTML + Texinfo | CC BY-SA 4.0 (LICENSE) | bda03f79d6e2 (2018-07-18) |
| Go by Example | github.com/mmcgrana/gobyexample | examples | Go + comments | CC BY 3.0 (README) | 0650d746783e (2022-10-25) |
| Others checked | sqlalchemy (doc/build, rel_1_4_42), symfony-docs (CC BY-SA 3.0), underscore (index.html), moment/momentjs.com (docs), twbs/bootstrap (site/content/docs), mongodb/docs (source), linode/docs (docs), auth0/docs (articles, MIT), explosion/spaCy (website/docs), pola-rs/polars-book (user_guide), sveltejs/svelte (site/content), jqlang/jq (jq-1.6, docs/), BurntSushi/ripgrep (13.0.0, GUIDE.md), evancz/guide.elm-lang.org (CC BY-NC-ND 4.0), basho/riak_pipe (README.md), racket/racket (pkgs/racket-doc, Scribble), curl/curl (docs, curl-7_86_0), curl/everything-curl (CC BY 4.0), varnishcache/varnish-cache (doc/sphinx, varnish-7.2.0), kubernetes/website (content/en/docs, CC BY 4.0), github/docs (content, CC BY 4.0), dotnet/docs (docs, CC BY 4.0) | | | | all have commits before 2022-11-01 |

- Not checked or failed:
  - gitlab.com/gitlab-org/gitlab: the fetch failed.
  - NetBSD/src: the tag fetch failed.
  - tailwindlabs/tailwindcss.com: no pre-2022 commit was found within 3,000 commits of depth.
  - nginx.org site source: not tried.
  - node-postgres, Material UI, Angular, tidyverse: not tried.
- No public source, or not git:
  - Proprietary: Stripe, Twilio, Wolfram/Mathematica, Matlab, DigitalOcean tutorials (the text is CC BY-NC-SA but no repository exists), Intel SDM, Inside Macintosh, the MSDN Library as it was in the 1990s and 2000s, the Tandem/DEC manuals, AWS Builders' Library.
  - Print books: K&R, Petzold's *Code*, *TCP/IP Illustrated*.
  - Book source published outside a project repository: the TeXbook (texbook.tex on CTAN, licence forbids typesetting copies).
  - Wikis on MediaWiki with no git history: Arch Wiki, Gentoo Handbook, cppreference.
  - Fossil, not git: SQLite (sqlite.org/docsrc, not checked from here).
  - No official public text source: *Learn You Some Erlang* and *Why's (Poignant) Guide*.

### Inferences
- A corpus can be built from git for every set in the top 20 except Stripe, SQLite, Arch Wiki, K&R and DigitalOcean.
- The formats are mixed: reST/Sphinx (Django, Python, Flask, scikit-learn, Linux), Markdown (Laravel, Rust, MDN, Vue, Beej, Crafting Interpreters), DocBook XML (PostgreSQL, PHP), AsciiDoc (FreeBSD, Pro Git, git), mdoc (OpenBSD, FreeBSD man pages), Texinfo (Emacs) and POD (Perl). All of these need converting to plain text before prose analysis.
- MDN was converted from HTML to Markdown in 2021–22. Its pre-2022 Markdown therefore holds text written in HTML years earlier.
- The Win32 repository is a 2018 conversion, not the MSDN text of the era people praise.

### Gaps
- Licences marked "(stated)" were not read from a licence file.
- I did not check how far back each repository's history goes beyond the single commit verified. Mirrors of CVS and SVN projects such as OpenBSD and PHP carry imported history, but I did not check where it starts.
