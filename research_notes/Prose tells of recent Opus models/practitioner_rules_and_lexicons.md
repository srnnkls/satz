# Practitioner rule sets, linters and lexicons for the prose of recent Claude models

Read on 2026-12-30. Evidence grades used below:

- **H** measured against human text
- **M** measured between models or versions
- **R** several independent reports, no measurement
- **A** one author or one anecdote
- **[own]** computed for these notes from the [load-bearing PR corpus](https://github.com/louisabraham/load-bearing) (MIT). Not published anywhere. Method in the box below.

**Method of the [own] figures.** GitHub PR descriptions, bots removed, code, links and attribution lines stripped, English only, at least 100 prose words, at most 5 PRs per author and group. Human side: 11,560 PRs from January to March 2025 (2.23M words; a few are probably AI-written). Model side: PRs with a Claude trailer that names exactly one version: Opus 4.6 (41 PRs), 4.7 (75), 4.8 (132), 5 (159), 5.5 (351, 140,698 words, 281 authors), 5.6 (41, 17,787 words, 40 authors). Second human side, "design docs": PEPs up to 680, Rust RFCs below 3000, Go proposals below 50000 (1.86M words). Limits: topics are not paired, people may have edited the PR text, project instructions differ, and I chose the verb and word lists after looking at this same corpus. Opus 5.6 rests on few PRs. Scripts: `scripts/practitioner_*.py` next to this file.

Graphite's term-by-term data is in `opus_versions_measured.md`, section 5, and is not repeated here.

## What does Wikipedia's "Signs of AI writing" say now, and what changed in H2 2026?

### Takeaway

The page has moved em dashes, promotional tone, section summaries and elegant variation to "Historical indicators". Its word list for GPT-6-era models, which is the source of our entries `dependable, multifaceted, prioritize, quietly`, was commented out on 23 December 2026 as unsupported. The page documents mostly ChatGPT. It has no Claude section yet, but its editors describe two Claude habits on the talk page, and one of them is measurable.

### Cited Findings

**Current state** ([page source, revision of 30 Dec 2026](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1393990439); text is CC BY-SA 4.0, so copy no wording into an MIT file)

- "As of December 2026, the most common signs of newly AI-generated text on Wikipedia … are Markdown, AI edit summaries, hedging disclaimers about source availability and usage, vague expression of connection or association, undue emphasis on identification in primary/tertiary sources, and chatbot communication in HTML comments."
- Vocabulary by era: GPT-4 (2023 to mid-2024) "Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant"; GPT-4o (to mid-2025) "align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant"; GPT-5 (to mid-2026) only "emphasizing, enhance, highlighting, showcasing".
- For mid-2026 onward there is no list. A notice says "There are no examples given for 2026 AI vocabulary."
- "Y rather than X" is now a subsection of its own: "a construction particularly common in recent LLM output."
- New hedging patterns from mid-2026: a claim "should be treated as" something partial "rather than" something definite; the information "does not establish" a conclusion; a topic "should not be confused" with another. The page calls the pattern "extremely uncommon, verging on unheard-of, in AI output prior to mid-2026" and ties it to GPT-5.6.
- "Historical indicators" now holds promotional language (2023–2025), knowledge-cutoff statements, section summaries ("In summary", "In conclusion", "Overall"), prompt refusals, em dashes (2022–September 2026), abrupt cut-offs, outdated access dates and lexical diversity.
- "Ineffective indicators" include perfect grammar, bland or formal prose, and transition words in isolation.
- Human signs: "there is a", "it has a", plain verbs (wrote, moved, used), superlatives, "very", "perhaps", "tends to", "as a result of", "in order to", "the fact that".
- The sections on significance, vague attribution and copula avoidance carry an "outdated examples" tag. The copula section says the pattern "has been observed in GPT and Gemini models"; it does not name Claude.

**Changes in H2 2026** ([page history](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&action=history))

| Date | Change |
|---|---|
| 19 Aug | ["Vague expression of connection or association" added](https://en.wikipedia.org/wiki/Special:Diff/1370142599); [elegant variation moved to Historical](https://en.wikipedia.org/wiki/Special:Diff/1370086238) |
| 28 Sep | ["Y rather than X: not just grok"](https://en.wikipedia.org/wiki/Special:Diff/1377249651) |
| 7 Oct | [Em dash moved to Historical](https://en.wikipedia.org/wiki/Special:Diff/1379098040): "newer models (GPT-6 Astra, 6.1 Sol, 6.2 Luna, Claude 5.1, &c.) do not use any emdashi at all" |
| 21 Oct | [Disclaimers split by period](https://en.wikipedia.org/wiki/Special:Diff/1381317143): the sign "does not leak between 'eras' nearly as much" |
| 23–31 Oct | Markup and Style moved to subpages |
| 3 Nov | [Promotional tone moved to Historical](https://en.wikipedia.org/wiki/Special:Diff/1383597744): "no longer in step with what we're seeing" |
| 23 Dec | [GPT-6 word list commented out](https://en.wikipedia.org/wiki/Special:Diff/1392986660): the words "do not match anything I'm seeing anecdotally or that is turning up in data crunching" |

- The hidden list was: "challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally".

**Claude on the talk pages** ([Archive 9](https://en.wikipedia.org/wiki/Wikipedia_talk:Signs_of_AI_writing/Archive_9), November 2026) — grade R, several editors, no counts

- "Agentification of inanimate nouns": "'A trigger holds only when its condition truly holds... File count, task size, or a model price ratio never decide the route on their own.'" Editors name the verbs "hold", "carry" and "remember". Another example: "Most of the biography now rests on the NDB entry".
- "Brief, formulaic explanations of processes/intentions", which often also say what is avoided: "Nothing is saved unless the editor approves that specific edit." / "nothing retracted."
- "extreme compressedness and a general disregard for human readability", for example "The skill registry catalogs project and installed skills".
- Editors say these are rare in article text and common in descriptions of Claude-written software. One notes that "The tool reads articles" is ordinary human usage.
- [Archive 8](https://en.wikipedia.org/wiki/Wikipedia_talk:Signs_of_AI_writing/Archive_8): a vague abstract noun phrase in place of the plain description ("a disputed authorship claim"). Grade A.

**Entries in our lexicons that these sources or the counts call outdated**

Rates per million words. "Docs" = human design docs, "PR 25" = human PRs, [own].

| Our entry | Verdict | Basis |
|---|---|---|
| `stock-words` as a whole | Drop for Claude 5.x, or keep for old text only | Whole list: 265 PEPs, 298 RFCs, 202 PR 25, 71 Opus 5, **7 Opus 5.5, 0 Opus 5.6** [own]. AUC .49. The list fires about 30 times more often on people. In PR text of October to December 2026 (6.4M words) most entries occur 0 to 4 times per million |
| additionally | Outdated | 131 PR 25 → 6 Opus 5.5 → 0 Opus 5.6 [own]; Graphite .068 human against .001 Opus 5.5 per 1,000 |
| delve(s), boasts, bolstered, garner, tapestry, testament, vibrant, intricate, intricacies, meticulously, pivotal, enduring, fostering | Outdated for Claude | GPT-4/4o words by Wikipedia's own dating; 0 in Opus 5, 5.5 and 5.6 PRs [own]. Generic LLM words fell from .17 to .00 per 1,000 between Opus 5 and 5.5 in [claude-compare](https://github.com/jimbobbennett/claude-compare) |
| emphasizing, highlighting, showcasing | GPT-5-era; not a Claude sign | Wikipedia dates them to mid-2026; highlighting 22 PR 25, 6 Opus 5.5 [own] |
| multifaceted, prioritize | Drop | From the list Wikipedia withdrew. 0 in Opus 5, 5.5 and 5.6 PRs; prioritize 16 in PR 25 [own] |
| dependable | Keep for articles, not for technical text | 23x human in Opus 5.5 articles ([Graphite](https://graphite.io/research/ai-tells-opus-5-5-update)); 0 in Opus 5.5 PRs [own] |
| quietly | Keep, but it is an Opus 5 word | 154 Opus 5 → 12 Opus 5.5; one use in 18,000 words of Opus 5.6 [own] |
| `significance` list | GPT-4-era wording | Wikipedia tags the section's examples as outdated. The living form is the short claim: "this matters", "matters because" |
| `overrep` baseline (camaraderie, tapestry-type words) | Fiction words of 2024 models | [unbot](https://github.com/aijacob/unbot) on its September 2026 set: "Newer models have dropped most of them" |
| `em-dash` max 8.23 | Silent on 5.5 and later | Per 1,000: Opus 4.6–4.8 12–15, Opus 5 9.1, Opus 5.5 .86, Opus 5.6 .23 [own] |
| `copula-avoidance` | Weak for Claude | Wikipedia names only GPT and Gemini |

### Inferences

- Our last four stock words entered Wikipedia's list and left it again. A lexicon copied from that page needs a revision number and an expiry check.
- "Agentification" is the same thing as the inanimate-subject feature that earlier work here dropped after HAP-E. See "The plain-verb register" below.

### Gaps

- Wikipedia's Style and Markup subpages were not read.
- The talk page reports carry no counts, and article text differs from technical prose.

## Which linters and skills exist, and what did they measure?

### Takeaway

[tbhb/vale-ai-tells](https://github.com/tbhb/vale-ai-tells) is the best source for our case: MIT, aimed at agent-written docs, and every rule states what it costs on seven pre-LLM technical corpora. Four other projects publish real measurements (claude-compare, AntiSlop, unbot, claude-terse). Most others are opinion lists derived from Wikipedia. slop-score has not been updated since November 2025 and says nothing about any Opus 4.5 or later.

### Cited Findings

| Project | Last update | Models targeted | How rules were derived | Licence |
|---|---|---|---|---|
| [tbhb/vale-ai-tells](https://github.com/tbhb/vale-ai-tells) | 2026-10-11 (v1.37.0, Sep) | Agent-written docs, current Claude | Counted on 7 human corpora (Go and Python stdlib, PEPs, Go proposals, Go blog, Rust RFCs, Pro Git); audit of 171 agent docs. 137 rules + 15 for commits | MIT |
| [claude-compare](https://github.com/jimbobbennett/claude-compare), [article](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/) | 2026-09-25 | Opus 5 vs 5.5 | 153 hand marks in 40 posts, then a GPT-6 judge; 80 posts, 110,000 words | No licence file found |
| [load-bearing](https://github.com/louisabraham/load-bearing) | 2026-12-30, daily | All, through PR trailers | Clusters PR descriptions by word use | MIT |
| [claudeisms](https://github.com/archiewood/claudeisms) | 2026-07-16 | Opus 4.7/4.8 in Claude Code chat | Word rates against 1.72B words of Stack Overflow comments, 2008–2020 | No licence file |
| [claude-terse](https://github.com/lowenbjer/claude-terse) | 2026-11-14 | Fable 5.1, 5.2, Opus 5.5 | 12 prompts, Opus 5 as judge | MIT |
| [unbot](https://github.com/aijacob/unbot) | 2026-12-30 | GPT-6, Opus 5.5, Gemini 3.8 and others | 389 human and 705 AI texts of Sept 2026, plus HAP-E | Apache-2.0 |
| [AntiSlop](https://github.com/highbeampub/AntiSlop) | 2026-11-24 | General | False-positive rate and lift per rule; its AI corpora are from 2022–2023 | MIT |
| [etincel](https://github.com/AIStoryHub/etincel) | 2026-12-16 | "2026 pack" | AUC per register; generator of its AI texts "is still unrecorded" | MIT |
| [claudisms-skill / slopcheck](https://github.com/apchat-agent/claudisms-skill) | 2026-12-08 | Claude agents | One agent's own drafts over four months; 63 regexes | Apache-2.0 |
| [humanizer-lint](https://github.com/yanstd888/humanizer-lint) | 2026-12-21 | General | False positives on 763 READMEs | MIT |
| [snifftest](https://github.com/DanRWilloughby/snifftest) | 2026-10-23 | General | Countable rules plus a judge model; 80 seeded faults, 54 clean paragraphs | MIT |
| [slop-guard](https://github.com/eric-tramel/slop-guard) | 2026-07-09 | General, some Claude rules | Density score | MIT |
| [writinglint](https://github.com/NikhilVerma/writinglint) | 2026-12-24 | General | Dependency-parse rules. Marks "load-bearing" and "the real bottleneck" as low confidence in isolation | MIT |
| [slop-score](https://github.com/sam-paech/slop-score) / [slop-forensics](https://github.com/sam-paech/slop-forensics) | 2025-11-23 / 2025-11-01 | Newest Claude is Sonnet 4.5 | 60% word list, 25% not-X-but-Y, 15% trigrams | MIT (one file differs) |
| [humanizer](https://github.com/blader/humanizer) | 2026-12-30, 86k stars | General | Wikipedia plus real edits; 26 patterns ordered by strength | MIT |
| [stop-slop](https://github.com/hardikpandya/stop-slop) | 2026-03-18 | General | Opinion | MIT |
| [varied-voice](https://github.com/classicgoldbug/varied-voice) | 2026-09-07 | Opus 4.8 and 5 | Opinion; has a "Leftover vocabulary from earlier models" section | MIT |
| [claudisms.ai](https://github.com/wespomeroyny/claudisms) | 2026-11-17 | Claude | Opinion, mostly essay register | CC0 |
| [vale-agent-prose](https://github.com/dteirney/vale-agent-prose) | 2026-12-19 | Coding agents | Combines other packages | **Commons Clause: do not port** |
| [deslop](https://github.com/mathoory/deslop) | 2026-10-20 | Claude | Combines ai-tells, proselint, claudisms | No licence file |
| [krishnasunkam/vale-ai-tells](https://github.com/krishnasunkam/vale-ai-tells) | 2026-08-24 | General | Small synthetic test | MIT |

**Measurements worth keeping**

- **Word lists miss most of it.** A list of famous phrases ("load-bearing", "delve", "crucially", "genuinely") matched 9 of 153 hand marks in Opus 5 posts. "Load-bearing" occurred 3 times in 53,000 words. The largest group, about 48 of 153, told the reader that something is important. — [Arize](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/)
- **Opus 5 → 5.5 per 1,000 words** (same source and repo): importance flags 1.67 → .93, verdict phrases 1.10 → .38, signposts .79 → .53, contrast .63 → .27, stock metaphor .43 → .13, "the trap is" .16 → .13. Rising: bold lead-in bullets 2.02 → 4.96, triads 2.71 → 3.66.
- **Vanilla chat replies per 1,000 words**, Opus as judge, single runs: Fable 5.2 metaphor 5.85, "X, not Y" 1.59; Opus 5.5 metaphor 3.75, "X, not Y" .98, closers 1.72, with 104 bold lead-ins in 10 replies. Opus 5.5 "ends 7 of 10 chat replies with an 'In short:' paragraph or an offer." — [claude-terse](https://github.com/lowenbjer/claude-terse/blob/main/docs/models/opus-5-5.md)
- **AntiSlop lift, machine over human:** banned phrases 6.9x, em dash 1.6x, contrast 1.5x, ", not X" **.7x** (more frequent in human text), on 2022–2023 models. — [AntiSlop](https://github.com/highbeampub/AntiSlop)
- **unbot, share of texts, AI against human:** "rather than" 15% to 2%, "remains" 13% to 2%, "ultimately" 8% to 1%. Words of 8 letters or more: 25% of AI words, 13% of human words. — [unbot](https://github.com/aijacob/unbot/blob/main/skills/unbot/references/human-writing.md)
- **etincel's density gate:** "rather than" scores only from 2 uses and 2 per 1,000 words; human pieces "almost always sit at 1 per 1,000 words, model pieces at 2-8". — [SOURCES.md](https://github.com/AIStoryHub/etincel/blob/main/src/data/SOURCES.md)

### Inferences

- Port from tbhb first. It shares our calibration idea and licence, and its corpora are fixed by commit in `tools/corpus-build.sh`.
- slop-score's lists are tuned to fiction of 2025 (names such as "aethelgard"). They do not help with technical prose.

### Gaps

- slop-guard, snifftest, writinglint and krishnasunkam's rules were read only in part.
- [gvzdv/claudish-to-english](https://github.com/gvzdv/claudish-to-english) (MIT, rewriter) and [programasweights/claudish](https://github.com/programasweights/claudish) (MIT, dictionary) were not read in detail. [chinese-claudish](https://github.com/PAKIKNOWLEDGE/chinese-claudish) has an "MIT + NO CLAUDE" licence.

## What tics do users report for Opus 4.5 to 5.6, and which have measured rates?

### Takeaway

The tics everyone names belong to Opus 4.7, 4.8 and 5, and to Fable 5 and Sonnet 5. "Load-bearing", "honest", "genuinely", "seam", "silently" and the em dash almost vanish in Opus 5.5 and 5.6. What stays, and grows, is a plainer habit that few lists name: inanimate subjects with short verbs (stays, keeps, holds, carries, reads, refuses), absolutes (nothing, every, never, only, still), and ", so the …" clauses.

### Cited Findings

**The named tics by version** — PR descriptions, per 1,000 words [own]; grade H and M

| Pattern | Docs | PR 25 | 4.6 | 4.7 | 4.8 | 5 | 5.5 | 5.6 | Fable 5 | Sonnet 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| load-bearing | – | .000 | 0 | .05 | .09 | .13 | .007 | 0 | .05 | 0 |
| genuine(ly) | – | .001 | .09 | .05 | .22 | .16 | .007 | 0 | .36 | .76 |
| honest(ly) | – | .009 | .09 | .05 | .19 | .09 | .014 | 0 | .31 | .13 |
| seam(s) | – | .001 | .28 | .05 | .22 | .16 | 0 | 0 | .36 | .10 |
| shape(s) | – | .030 | .09 | .80 | .82 | .63 | .24 | .11 | .41 | .68 |
| silent(ly) | – | .017 | .47 | .90 | .57 | .73 | .12 | .06 | 1.02 | 1.34 |
| land(s/ed) | – | .052 | .28 | .55 | .31 | .64 | .24 | 0 | .46 | .73 |
| on purpose, deliberate, by design | – | .064 | .65 | .70 | .47 | .93 | .12 | .17 | .81 | .71 |
| rather than | .43–.58 | .144 | .28 | .55 | .47 | 3.21 | .23 | .06 | .91 | 1.41 |
| , not X | .16–.23 | .100 | .65 | .95 | 1.26 | 1.87 | .84 | .79 | 1.22 | 2.47 |
| em dash | .27–.45 | .072 | 12.3 | 14.5 | 15.1 | 9.1 | .86 | .23 | 12.6 | 14.7 |
| → or -> | – | .38 | 3.3 | 4.4 | 6.6 | 1.2 | 1.5 | .06 | 4.1 | 3.3 |
| "worth noting/flagging/…" | – | .012 | 0 | 0 | 0 | .06 | .013 | 0 | 0 | .06 |

- "Load-bearing" depends on the user and the context length. In Claude Code sessions it went from .5 per 10,000 words on Opus 4.6 to 12.0 on 4.7, and rose to 11.6 past 500,000 tokens of context. Another user found 19.5 per 100,000 on Opus 5, 6.4 on 4.8 and 2.3 on Sonnet 5. A Claude Code maintainer traced part of it to the tool's own prompt text. — [issue #53454](https://github.com/anthropics/claude-code/issues/53454)
- [Issue #77136](https://github.com/anthropics/claude-code/issues/77136) (592 reactions) lists "load bearing", "hand-waving", "honest framing", "It is not Y. It is X.", invented aphorisms ("instrumentation is the unlock") and density mistaken for concision. The reporter calls Opus 4.5 the best baseline. Several commenters say Opus 5.5 fixed it; one still sees "honest", "push back" and "load-bearing" on Sonnet 5.5. Grade R.
- Opus 4.7/4.8 chat against Stack Overflow comments: gating 762x, decisive 639x, verdict 633x, settles 435x, genuinely 224x, pre-existing 184x, drift 184x, lands 181x, stale 136x, survives 122x, seam 62x, honest 22x, surface 21x. — [claudeisms](https://github.com/archiewood/claudeisms). One user, "I did not check the code".

**The plain-verb register** — grade H and M [own], R (Wikipedia editors), H for essays ([Clark et al.](https://arxiv.org/abs/2610.29162), read in `interpretable_features_literature.md`, not here)

| Per 1,000 words | Docs | PR 25 | 4.7 | 4.8 | 5 | 5.5 [95% CI] | 5.6 |
|---|---|---|---|---|---|---|---|
| stays | .04–.05 | .03 | .50 | .82 | .89 | 1.17 [1.01–1.39] | 1.01 |
| keep(s) | .25–.34 | .20 | .65 | .69 | .70 | 1.59 [1.34–1.86] | 1.29 |
| hold(s) | .12–.24 | .04 | .45 | .44 | .61 | .65 [.50–.83] | .90 |
| carries, carry | .00–.02 | .01 | .45 | .66 | .91 | .59 [.39–.83] | .34 |
| refuse(s/d), refusal | .00–.01 | .01 | 0 | .09 | .55 | 1.19 [.95–1.49] | 1.18 |
| reads | .04–.10 | .03 | .85 | .57 | 1.36 | 1.09 [.86–1.36] | .56 |
| names the/a/every … | .01 | .000 | .05 | .09 | .20 | .26 [.17–.34] | .34 |
| unchanged, untouched | .03–.11 | .04 | 1.25 | 1.10 | .96 | 1.17 [.94–1.44] | 1.24 |
| nothing | .10–.18 | .10 | .15 | .28 | 2.59 | 1.39 [1.19–1.63] | 1.63 |
| every | .37–.67 | .30 | 2.69 | 2.54 | 3.77 | 3.48 [3.07–3.92] | 3.71 |
| never | .24–.35 | .11 | 1.35 | 2.35 | 2.20 | 1.30 [1.07–1.55] | .51 |
| only | 2.2–2.5 | 1.41 | 3.49 | 5.11 | 3.73 | 5.38 [4.93–5.86] | 4.16 |
| still | .66–.81 | .45 | 2.24 | 1.57 | 1.93 | 2.09 [1.84–2.37] | 2.36 |
| ", so the/a/it …" | – | .23 | 1.00 | 2.51 | 4.50 | 2.91 [2.57–3.19] | 2.42 |
| "so nothing/every/no …" | .02–.03 | .01 | .30 | .41 | .59 | .35 [.26–.46] | .28 |
| "beside" | .000–.003 | .004 | 0 | 0 | .34 | .25 [.16–.35] | .28 |
| "a real X" | .01–.03 | .02 | .35 | .47 | .54 | .41 [.30–.51] | .51 |

- **As one density score** (15 verbs + 7 absolutes + ", so" clauses), against 6,413 chunks of about 250 words from human design docs: AUC .60 on Opus 4.6, .81 on 4.7, .84 on 4.8, **.96 on Opus 5, .93 on 5.5, .94 on 5.6**. At the human 99th percentile (26.6 per 1,000) it catches 57%, 46% and 37% of single PR descriptions from the last three. At the 95th (17.7) it catches 84%, 73% and 72%. [own]
- The verbs alone reach AUC .83, .84 and .89 on Opus 5, 5.5 and 5.6 against the same docs. [own]
- For comparison, on the PR baseline the em dash falls from AUC .83 on Opus 4.8 to .57 on 5.5 and .51 on 5.6. Our stock words sit at .49 to .52. [own]
- Graphite's articles point the same way for single verbs: "keeps" 7.9x and "carries" 7.5x the human rate in Opus 5.5 (see `opus_versions_measured.md`, 5c).
- tbhb counted the consequence clause independently: 58 hits in seven human corpora, at most .3 per 10,000 words, against "about 6 per 10,000 words in agent-written documentation". — [ConsequenceClause.yml](https://github.com/tbhb/vale-ai-tells/blob/main/styles/ai-tells/ConsequenceClause.yml)

Real sentences from PRs credited to Opus 5.5: "A server that wanted the boolean refuses the object in the same terms, and so teaches nothing." / "The session asks for nothing more once the native level reaches max." / "the marker names the Stable version, and Stable erases the data when it first starts, before anything reads it." / "Pages are white, so a near-white Ink pen … switches to red when pages land, and the toast says so."

**Candidate patterns we lack**

| # | Pattern and regex | Example | Models | Evidence | Human cost | Source, licence |
|---|---|---|---|---|---|---|
| 1 | Plain-verb density: `\b(stays?\|holds?\|carries\|keeps?\|reads\|says\|names\|refuses\|refused\|asks\|leaves\|gains\|sees\|sits\|lands\|survives)\b` | "the gate holds" | 4.7 → 5.6, strongest in 5.x | H, M [own]; R | 1.3–1.4 per 1,000 in design docs | [own] |
| 2 | Absolute density: `\b(nothing\|every\|never\|only\|still\|already\|whole)\b` | "so nothing else changes" | 4.7 → 5.6 | H, M [own] | 4.6–5.1 per 1,000 | [own] |
| 3 | Consequence clause: `, so (the\|a\|an\|every\|each\|its\|their\|any\|these\|those) (\w+ ){0,3}\w+s\b` | "commits every move, so the deny applies to a staged change too" | 4.8 → 5.6, peak in 5 | H twice: tbhb 20x; [own] .02–.09 per 1,000 docs, 1.08 / .83 / .60 for 5 / 5.5 / 5.6 | Low | tbhb, MIT (full regex with exclusions) |
| 4 | Stacked absence: `with no \w+ (and\|or) no`, `no X and no Y`, `doesn't … and doesn't`, `, nor does it` | "with no database and no network" | 4.7 → 5.6 | H: tbhb about 30 hits, "the construction reviewers push back on most"; [own] .003–.006 docs, .20 Opus 5.5 | Low | tbhb NegatedPair, MIT |
| 5 | Totality tail: `, and nothing (else\|but\|more)\b`, `, and only (the\|a\|one)\b`, `, and (the\|its) \w+ (never\|always) \w+` | "reverses, and every caller sees it" | Agent docs | H: 9 hits in 7 corpora | Low | tbhb CoordinatedReveal, MIT |
| 6 | Summing-up appositive: `, an? (cost\|fact\|distinction\|constraint\|trade-off\|detail\|choice\|…) (that\|which\|the\|no\|every)`; `, which is (exactly )?(what\|why\|the point)` | ", a distinction the parser ignores" | Agent docs; ", which is what/why" .39 in Opus 5, .06 in 5.5, .01 human PR [own] | H: 2 hits | Very low | tbhb SummativeAppositive, MIT |
| 7 | Point verdict: `\b(is\|was) (exactly \|the whole )?the point\b`, `the whole point of` | "That asymmetry is the point." | Opus 5 | H: 2 and 11 hits; M: verdicts 1.10 → .38 | Low | tbhb PointVerdict, MIT |
| 8 | Abstract subject: `\b(That\|This) (asymmetry\|separation\|distinction\|…) (is\|matters)` | "This separation is deliberate." | Agent docs | H: 3 hits | Very low | tbhb AbstractionSubject, MIT |
| 9 | "worth" + verb of attention: `\bworth (knowing\|understanding\|remembering\|naming\|stating\|internali[sz]ing\|taking seriously)\b`, `deserves a (moment\|closer look)` | "a fact worth internalising" | Opus 5 | H: 0 hits in 7 corpora; M | None found | tbhb FigurativeWorth, MIT |
| 10 | Strawman contrast, only after a comma: `, (rather than\|instead of) \w+ing\b`, `, (rather than\|instead of) (a\|an\|the)`, `, not the (whole\|entire) \w+` | ", rather than leaving the caller to guess" | Opus 5, Sonnet 5 | H: about 30 hits against 1,750 for bare "rather than" | Low, unlike the bare form | tbhb StrawmanContrast, MIT |
| 11 | Scope label in front: `\bOn the \w+ side,`, `\bAt \w+ time,` | "On the read side, …" | Agent docs | H: 8 hits | Low | tbhb ScopePartition, MIT |
| 12 | Figurative "surface" as verb, with literal uses excluded | "surfaces the error" | .23–.48 in 4.7–5, .06 in 5.5, 0 in 5.6 [own, broader regex] | H: 13 hits | Low | tbhb FigurativeSurfaces, MIT |
| 13 | Coined compounds: `\b[a-z]{4,}-(shaped\|adjacent)\b` with a list of literal shapes | "retry-shaped problem" | Opus 4.7 and 5; .009 per 1,000 in late 2026 [own] | H weak, R | Low | tbhb FigurativeShape, MIT |
| 14 | Verdict label or trap: `the (trap\|catch\|gotcha) is`, `^(Verdict\|Net\|Upshot\|Takeaway):` | "The trap is defaults" | 5 and 5.5 alike (.16 → .13) | M | Not counted | claude-compare (no licence: write our own) ; varied-voice, MIT |
| 15 | Closing summary: last paragraph starting "In short", "Bottom line" | "In short: …" | **Opus 5.5** | M: "in short" 9 → 100 uses in 1,000 answers ([Pangram](https://www.pangram.com/blog/can-pangram-detect-opus-5-5)); 7 of 10 replies ([claude-terse](https://github.com/lowenbjer/claude-terse/blob/main/docs/models/opus-5-5.md)) | Not counted | [own wording] |
| 16 | Trailing offer: last sentence `^(If you (share\|want\|like)\|Want me to\|Happy to\|Let me know if)` | "If you share the script, I can point to the exact lines." | Opus 5.5 chat | M small; Anthropic names it | Chat only | varied-voice, MIT |
| 17 | Interpretive hedge: `should be (read\|treated\|understood\|seen) as`, `does not (by itself\|on its own)`, `does not establish` | "should be treated as tradition rather than …" | Mostly GPT-5.6/6: "does not establish" 275x more in Astra than in Opus 5.5 ([Graphite](https://graphite.io/research/ai-tells-opus-5-5-update)) | M; R | Not counted | etincel, MIT |
| 18 | "a real X", "the real/actual X" | "a real regression" | Sonnet 5 1.44; Opus 5.5 .41 | H [own] .01–.03 docs | Low | [own] |

Density gates suit 1, 2, 10 and 18. The rest can be presence rules with a small allowance.

### Inferences

- The plain-verb result is the retest that `interpretable_features_literature.md` asked for: a short verb list, Opus 5.x text and adult technical prose. It supports bringing back the dropped inanimate-subject rule as a **density** rule. It does not support flagging single uses, which people write too.
- Our `abstract-verb` list [keeps, leaves, matters, belongs] covers two of the 15 verbs. Extending that rule is the cheapest change with the largest expected gain.
- The same habits are strong in Fable 5.2 (AUC .95, 22 PRs) and weaker in Opus 4.6. They look like a trait of the 5.x family, not of one version.
- ", not X" conflicts between sources: more common in people than in 2022–2023 models (AntiSlop), but 8 to 19 times the human rate in Opus 5 PRs and 3 to 8 times in 5.5 and 5.6 PRs [own]. The rule is worth keeping for Claude. Our limit of 5.17 per 1,000 is far above all of these rates.
- "Rather than" depends on genre. In PRs of Opus 5.5 it is below the design-doc rate; in Graphite's articles it is about 8 times the human rate.

### Gaps

- No source gives a rate for tricolon, colon reveals or dropped articles on Opus 5.6.
- For Opus 4.5 only 33 attributed PRs exist, too few for rates.
- My comparison is not paired by topic. "Refuse", "gate" and "unchanged" partly reflect what agents are asked to do. A paired test on our own corpus should come before any threshold ships.

## Which tics are specific to agentic and coding output?

### Takeaway

Coding output differs from essays in structure and in what it reports: long descriptions, bold lead-ins, "What changed / Why" headings, test counts, lists of what was left alone, and semicolons. The em dash and "comprehensive, robust, ensures" are gone from recent Claude PRs. Published studies measure length, merge rate and accuracy; none measures wording by Claude version.

### Cited Findings

- Claude Code PRs had a median description of 355 words against 56 for human PRs (567 each, 2025). — [arXiv 2509.14745](https://arxiv.org/html/2509.14745v3)
- Among five agents, Claude Code wrote "a significantly high volume of text" with few headers and lists, and used emoji. — [arXiv 2602.17084](https://arxiv.org/html/2602.17084). These are 2025 PRs. By late 2026 emoji fell to .35 per 1,000 words [own].
- In 23,247 agent PRs, 1.7% had descriptions that clearly disagreed with the code. The most common fault was claiming changes that were not made (45.4%). — [arXiv 2601.04886](https://arxiv.org/html/2601.04886)
- One cluster of PR descriptions grew from .7% to 39% of all descriptions between early 2025 and mid-2026. "Load-bearing" was its top word at 39x. — [load-bearing](https://github.com/louisabraham/load-bearing)

**PR descriptions, early 2025 human against Claude-credited in October to December 2026** [own], grade H

| Feature | Human | Claude, late 2026 |
|---|---|---|
| Test counts ("47 tests pass"), share of PRs | .1% | 20.9% |
| Bold lead-in, share of PRs | 10.5% | 45.4% |
| Semicolon, per 1,000 words | 1.1 (docs 1.1–1.4) | 9.9; Opus 5.5 8.6, Opus 5.6 4.3 |
| "not verified / tested / run / checked" | .04 | .67; Opus 5.6 1.35 |
| "byte for byte", "byte-identical" | 0 | .15 |
| "as before" | .02 | .35 |
| Sentence starting No / Nothing / Not | .05 | .74 |
| "out of scope", "left out", "not in this PR" | .01 | .29 |
| "What changed" type heading | .61 | 1.21 |
| "This PR adds/fixes/…" | .94 | .07 |
| comprehensive, robust, ensure, enhance, leverage … | 2.62 | .03 |

- The last two rows are reversed: today they mark older or human text. (Row "This PR adds" and the first two rows include PRs from 20 words up.)
- tbhb's audit of 171 agent docs found "the table holds…" (BareHolds) the most frequent violation, 133 hits, but it also has about 160 human hits. — [vale-ai-tells](https://github.com/tbhb/vale-ai-tells)
- tbhb's commit rules, MIT: self-reference ("This commit adds"), trailing justification ("…ensuring consistency"), test enumeration ("All 47 tests passing"), overexplanation ("As part of this change"), figurative verbs ("arrived", "carries", "survives", "lives in"), file listing, unquantified claims. No counts given.
- An agent's own tally: bold label plus colon in 125 of its last 273 replies; ", not Y" is "our most persistent tic". — [claudisms-skill](https://github.com/apchat-agent/claudisms-skill). Grade A.
- Code comments: "[MODEL] Claude verbose code comments by default" has 263 reactions. — [issue #65961](https://github.com/anthropics/claude-code/issues/65961) (title and counts only). An early tester says Opus 5.5's comments were "short and useful instead of long and prose-heavy". — [Anthropic](https://www.anthropic.com/claude-opus-5-5) (vendor)
- vale-agent-prose also flags a source file named inside a comment, and "no state, so there's no race". Commons Clause, so take the idea and not the code.

### Inferences

- Test counts, "not verified" and "out of scope" are useful to a reviewer. They identify the writer but are not faults, so a prose linter should leave them alone.
- Semicolon density is a candidate for technical text. It contradicts essay data, where Opus 5.5 uses fewer semicolons than Opus 5.

### Gaps

- No study of Claude READMEs, commit messages or code comments by model version was found.
- The PR corpus labels only the PRs whose trailer names a version, about 4–8% of Claude PRs per month in 2026.

## What does Anthropic's own guidance say about steering prose style?

### Takeaway

Anthropic names three things: "mannered prose" (Fable 5.1), private shorthand such as arrow chains and made-up labels (Fable 5, Fable 5.2), and length plus narration (Opus 5). For 5.6 the advice turns around: remove old style rules, because the models follow them too literally.

### Cited Findings

- **Mannered prose:** it "substitutes metaphor and flourish for direct statement. Instead of 'a parameter worth varying,' the mannered writer produces 'a dial worth turning.' Instead of 'this point still matters,' they write 'this point earns its keep.' … When a literal phrase is available, use it." Fable 5.1 has "few stock phrases and little unexplained jargon", but sentences "run longer and there are fewer paragraph breaks". — [Fable 5.1 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1)
- **Fable 5:** "dense arrow-chain shorthand"; "Don't use arrow chains, hyphen-stacked compounds, or labels you made up earlier." Also "heavily structured PR descriptions" and comments "that narrate what the next line does". — [Fable 5 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
- **Fable 5.2:** suggested text asks for "plain words", "full sentences", no "term or abbreviation that you made up during the work", and "mostly in the style of ASD-STE100". In tests it "made final reports less dense and reduced the number of semicolons". A hard rule such as "20 words or fewer" "can make its prose choppy". — [Fable 5.2 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- **Opus 5:** longer replies and files than earlier models, and more narration. Positive examples work better than negative ones. — [Opus 5 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)
- **Opus 5.5:** "less likely to use jargon or idiosyncratic phrases, and follows the writing rules you give it". — [announcement](https://www.anthropic.com/claude-opus-5-5) (vendor claim). Its guide has no writing-style section, but describes turns that end with a long summary and an offer to carry on.
- **Opus 5.6:** "If Claude Opus 5.6's writing is hard to follow, remove outdated style rules from your system prompt, such as rules that tell the model to drop grammar for brevity." — [Opus 5.6 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
- **Sonnet 5.6** follows formatting rules "very closely, so a rule you wrote for an earlier model can do more than you intend". — [Sonnet 5.6 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)
- The published [Opus 5.5 system prompt](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5) limits bold, headers and lists. I found no banned phrase in the 5.5 and 5.6 prompts (keyword search, not a full read).

### Inferences

- None of this guidance names "load-bearing", "honest" or "genuinely".
- If agents read our linter's messages as instructions, the choppiness warning applies to us. Messages should say what to write instead, not only what to remove.

### Gaps

- Anthropic publishes no rates for any of these habits.

## What false-positive problems do users of such linters report?

### Takeaway

Rhythm and repetition thresholds cause most false alarms on READMEs, and common function phrases cause most on technical prose. Older word lists now flag people more than Claude. Fixing every flag can also make a text worse.

### Cited Findings

- Default thresholds of humanizer-lint flag 32.6% of 586 English READMEs written before 2021. The loudest rules are repetition (215 files), monotonous rhythm (168), missing sentence range (140) and repeated starters (126). — [humanizer-lint](https://github.com/yanstd888/humanizer-lint)
- etincel flags 14% of human docs, 28% of blog posts, 40% of memos and 54% of essays at its shipped threshold. — [SOURCES.md](https://github.com/AIStoryHub/etincel/blob/main/src/data/SOURCES.md)
- ", not X" "fires on roughly half of typical technical articles, and most hits are content-bearing". — [AntiSlop](https://github.com/highbeampub/AntiSlop)
- Costs in tbhb's human corpora: bare "rather than / instead of" about 1,750 hits; "the named file" 230; "holds" 160; participle tails 100; "The problem is that" 80; "shape" 65; "nothing" about 50. — [vale-ai-tells](https://github.com/tbhb/vale-ai-tells)
- A weak judge model is worse than none: Haiku 4.5 flagged 37 of 54 clean paragraphs, Sonnet 5 2, Opus 5 0. — [snifftest](https://github.com/DanRWilloughby/snifftest). Early judges in claude-compare had about 40% precision on Opus 5.5.
- The heaviest rewrite in the claudisms-skill tests removed most tics, but a blind reader preferred the original as less choppy, and the rewrite added a false claim. — [claudisms-skill](https://github.com/apchat-agent/claudisms-skill). Grade A.
- etincel ignored curly quotes until December 2026, so typographic human text passed too easily. Folding quotes lowered its blog AUC slightly. — [SOURCES.md](https://github.com/AIStoryHub/etincel/blob/main/src/data/SOURCES.md)
- Wikipedia warns that false accusations "drive away new editors", and that fixing the surface signs "could just make detection harder". — [Signs of AI writing](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1393990439)

### Inferences

- Gate function words by density and after a comma, as tbhb and etincel do. Use presence rules only where human hits are near zero (rows 4 to 9 and 11 of the candidate table).
- Do not add rhythm rules on the strength of these projects. Ours already has a minimum sentence count, which humanizer-lint's false alarms suggest is needed.

### Gaps

**Could not open** (host blocked or not reachable; anything known about them comes from search extracts and is left out above): hyperdev.matsuoka.com, alphasignal.ai, explainx.ai, humansounding.com, thezvi.substack.com, mareksuppa.com, news.ycombinator.com, x.com, anup.io, paddo.dev, promptplay.io, dhung.dev, slhck.info, dl.acm.org, archiewood.github.io, drive.google.com (Graphite's downloads). [arXiv 2606.04177](https://arxiv.org/abs/2606.04177) has no HTML version (404). The two GitHub issues were read through a summarising fetch tool, so their quotes may be condensed.
