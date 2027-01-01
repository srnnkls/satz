---
description: Sentences a reader has to unpack, and words that say nothing. Off until enabled.
default: off
params:
  min-words: 300
  packed-item: {max: 80}
  packed-cell: {max: 40}
  long-sentence: {max: 40}
  long-paragraph: {max: 150}
  joined-colon: {max: 4.5}
  joined-dash: {max: 2}
  stacked-negation: {max: 3.5}
  denied-alternative: {max: 1.5}
  joined-semicolon: {max: 5}
  bracketed-remark: {max: 11.5}
  absolute-word: {max: 4.5}
  stock-image: {max: 0.5, min-places: 2}
data:
  # Phrases, and the slots they fill.
  remarks: ["to be {candid},", "to be {candid}:", "to be {candid} about", "honestly,", "the honest", "an honest", "the {grade} {matter}", "worth {telling}", "not pretend", "{negated} pretend", "without pretending", "{must} be {told} that", "I {concede}", "I {must} {concede}"]
  candid: [clear, honest, fair, precise, blunt, candid, frank]
  grade: [real, hard, harder, hardest, deeper, genuine, interesting, central, decisive]
  matter: [question, questions, point, problem, answer, issue, cost, risk, reason, difference, distinction, worry, objection, challenge, conclusion, lesson, tension, trade-off, test, catch]
  telling: [saying, stating, naming, knowing, pausing, recording, surfacing, spelling out, dwelling on]
  negated: [don't, doesn't, didn't, won't, wouldn't, can't, cannot, shouldn't]
  must: [must, should, has to, have to, will, would]
  told: [said, stated, admitted, conceded, granted]
  concede: [admit, concede, grant, confess]
  absolutes: [every, everything, never, nothing, exactly, exact, whole]
  openers: ["^additionally,", "^furthermore,", "^moreover,", "^in addition,", "^what's more,", "^on top of that,"]
  comparisons: ["{greatly} {greater}", "far {greater}", "way {greater}", "{improve} ... {greatly}"]
  greatly: [significantly, dramatically, substantially, greatly, vastly, considerably, noticeably, drastically, massively]
  greater: [faster, better, slower, more, less, fewer, higher, lower, larger, smaller, easier, simpler, cheaper, cleaner, improve, improves, improved, reduce, reduces, reduced, increase, increases, increased]
  improve: [improve, improves, improved, reduce, reduces, reduced, increase, increases, increased, cut, cuts, boost, boosts, boosted]
  hedges: ["{may} {possibly}", "{possibly} {may}", "{usually} tend to", "{usually} tends to", "tend to {usually}", "tends to {usually}"]
  may: [may, might, could, can]
  possibly: [potentially, possibly, perhaps, conceivably]
  usually: [generally, usually, typically, often]
  ease: ["you {easily}", "you {able} {easily}", "you just need to", "you just have to", "you {able} just need to", "^{simply} {step}", "and {simply} {step}", "then {simply} {step}"]
  easily: [simply, easily, trivially, effortlessly]
  able: [can, could, may, will, should, need to, just]
  simply: [simply, just]
  step: [run, add, use, set, call, create, open, install, copy, put, type, click, pass, write, change, replace, follow]
  unnamed: ["^{experts} {assert}", "^{some} {experts} {assert}", "{lead} {experts} {assert}", "{lead} {some} {experts} {assert}", "best practice {advise}", "best practices {advise}"]
  lead: [that, but, and, ",", ";", ":"]
  some: [many, some, most, recent, several, numerous, the]
  experts: [studies, research, experts, critics, observers, analysts, researchers]
  assert: [show, shows, have shown, has shown, suggest, suggests, have suggested, has suggested, agree, say, indicate, indicates, believe, argue, prove, proves, have proven, has proven, found, have found, has found, find, finds]
  advise: [suggest, suggests, recommend, recommends, dictate, dictates]
  # "the minutes ledger": nouns that models make terms with and people rarely do.
  # A sentence with an entry of `settled` explains the term or uses plain words.
  abstract: [ceiling, ceilings, contract, contracts, envelope, envelopes, floor, floors, gate, gates, guard, guards, harness, harnesses, invariant, invariants, lane, lanes, ledger, ledgers, oracle, oracles, probe, probes, rail, rails, receipt, receipts, rung, rungs, seam, seams, sweep, sweeps, tier, tiers, trap, traps, verdict, verdicts]
  settled: ["{be} the ... {abstract}", "the {plain} {abstract}", "{abstract}, {article}", "{abstract} {be} {article}", "{abstract} means"]
  be: [is, are, was, were, as, be, called, named]
  article: [a, an, the, which, where, meaning, "i.e."]
  plain: [own, same, other, first, last, second, third, next, whole, only, new, old, current, existing, following, previous, entire, main, single, right, left, given, actual, original, final, full, lower, upper, top, bottom, real, correct, wrong, default, usual, latest, newest, oldest, highest, lowest, resulting, remaining, relevant]
  # Terms people used before 2022, each in two projects or more.
  established: [abstract contract, api contract, api surface, attack surface, auth guard, boarding gate, decentralized oracle, design contract, escrow contract, evm contract, external oracle, feature gate, free tier, function contract, helper contract, import guard, install contract, interface contract, management contract, message envelope, mutex guard, paid tier, parameter sweep, price oracle, provider contract, proxy contract, public contract, quality gate, registration contract, rental contract, security posture, service contract, smart contract, stack guard, storage contract, test harness, test oracle, token contract, type guard, upgradeable contract, verification contract]
  # Nouns that add little to the word before them: "the endpoint surface".
  padding: [surface, surfaces, machinery, posture, story]
  # An adjective before the noun leaves nothing to keep.
  full: ["{plain} {padding}", "*{adjective} {padding}", "the * surfaces"]
  adjective: [ed, al, ic, ive, able, ible, ous, ary, ent, est, ful, less]
  # The work on a text, which its reader did not see.
  unseen-work: ["{past} {draft} of this {text}", "{past} {draft}s of this {text}", "this {text} {once} {worded}", "in this session", "{done} this session", "my first pass", "after the first draft", "in an earlier draft", "earlier in this conversation", "as you asked"]
  done: [added, built, changed, checked, confirmed, created, done, found, fixed, hit, landed, measured, merged, opened, read, run, shipped, tested, used, verified, written]
  past: [earlier, previous, prior, first, original, initial, old, older]
  draft: [draft, version, wording, revision, pass, attempt, round]
  text: [document, doc, section, page, file, note, spec, plan, guide, report, paragraph, table, list, readme, runbook, proposal]
  once: [once, previously, originally, used to, first]
  worded: [say, said, claim, claimed, state, stated, list, listed, describe, described, recommend, recommended, give, gave, call, called, read]
  # Words, read one row at a time.
  images: {a dial: a setting, a gate: a check, a seam: a boundary, bake in: include, baked in: built in, baked into: built into, bakes in: includes, belt and braces: a second safeguard, belt and suspenders: a second safeguard, belt-and-braces: a second safeguard, belt-and-suspenders: a second safeguard, bites: causes trouble, blast radius: what it can affect, buys nothing: has no effect, buys us: gives us, buys you: gives you, carries its weight: is worth having, carry its weight: be worth having, drift apart: stop matching, drift from: stop matching, drifts: stops matching, earn its place: be needed, earn their keep: are worth having, earn their place: are needed, earned its place: is needed, earns its keep: is worth having, earns its place: is needed, fall out of: follow from, falls out of: follows from, footgun: easy mistake, footguns: easy mistakes, gated behind: only with, gated by: allowed by, gated on: waiting for, guardrail: limit, guardrails: limits, in lockstep: together, knob: setting, knobs: settings, land at: go to, land in: go into, land on: go to, landed as: arrived as, landed at: went to, landed in: went into, landed on: went to, landed with: came with, lands as: arrives as, lands at: goes to, lands in: goes into, lands on: goes to, lands with: comes with, lean on: rely on, leaned on: relied on, leaning on: relying on, leans on: relies on, lever: setting, levers: settings, live alongside: are alongside, live behind: are behind, live beside: are beside, live in: are in, live inside: are inside, live next to: are next to, live outside: are outside, live under: are under, lives alongside: is alongside, lives at: is at, lives behind: is behind, lives beside: is beside, lives in: is in, lives inside: is inside, lives next to: is next to, lives outside: is outside, lives under: is under, load-bearing: needed, loudly: with an error, paper over: hide, papering over: hiding, papers over: hides, pays for itself: is worth it, plumbing: supporting code, pulls its weight: is worth having, quietly: without a message, ride on: depend on, rides on: depends on, sharp edge: problem, sharp edges: problems, sit above: are above, sit alongside: are alongside, sit at: are at, sit behind: are behind, sit below: are below, sit beside: are beside, sit between: are between, sit in: are in, sit inside: are inside, sit next to: are next to, sit on: are on, sit on top of: are on top of, sit outside: are outside, sit under: are under, sits above: is above, sits alongside: is alongside, sits at: is at, sits behind: is behind, sits below: is below, sits beside: is beside, sits between: is between, sits in: is in, sits inside: is inside, sits next to: is next to, sits on: is on, sits on top of: is on top of, sits outside: is outside, sits under: is under, the backbone of: the main part of, the ceiling: the maximum, the dial: the setting, the floor: the minimum, the gate: the check, the seam: the boundary, the seams: the boundaries, the spine of: the main part of, wire up: connect, wired into: connected to, wired to: connected to, wired up: connected, wires up: connects}
  wordy: {in order to: to, due to the fact that: because, in the event that: if, in spite of the fact that: although, despite the fact that: although, at this point in time: now, at the present time: now, for the purpose of: for, for the purposes of: for, with regard to: about, with regards to: about, in regard to: about, in regards to: about, with the exception of: except, prior to: before, subsequent to: after, a large number of: many, a small number of: a few, the majority of: most, has the ability to: can, have the ability to: can, has the capability to: can, is able to: can, are able to: can, on a daily basis: daily, on a weekly basis: weekly, on a monthly basis: monthly, on a regular basis: regularly, in close proximity to: near, make use of: use, makes use of: uses, making use of: using, by means of: by, each and every: every, first and foremost: first, in most cases: usually, a number of: several, a variety of: many, a wide variety of: many, a wide range of: many, a broad range of: many, a wide array of: many, a multitude of: many, a plethora of: many, a myriad of: many, numerous: many, take into consideration: consider, until such time as: until, in light of the fact that: because}
  praise: [seamless, seamlessly, robust, powerful, comprehensive, cutting-edge, state-of-the-art, best-in-class, world-class, enterprise-grade, production-grade, battle-tested, blazing, blazingly, lightning-fast, elegant, elegantly, intuitive, sophisticated, innovative, rock-solid, unparalleled, next-generation, game-changing, game-changer]
---

# Clarity

Two groups of rules. The first finds prose a reader has to unpack: clauses
joined by punctuation, insertions, and paragraphs pressed into list items and
table cells. Recent models write this way, and so do people who know a subject
too well. The second finds words that say nothing. Current models rarely use
those, and human documentation often does.

Each message names one change. Three of them ask for a fact, a figure or a
source, and only someone who knows it can make that change; a rewrite that
invents it is worse than the finding.

All rules read `:prose`, so code spans, markup and double-quoted text are left
out. The patterns are defines, so a module can import std/clarity and count
them, as the `slop` rule of std/ai-text does.

The phrases sit in the tables above, and `(phrase "remarks")` matches any entry
of one. In an entry, `{grade}` stands for any entry of the table `grade`, `...`
for up to three words, and a leading `^` for the start of the sentence.
`[lint.data]` in `satz.toml` adds entries for every rule that reads the table.

## packed-sentence

A sentence that semicolons, colons, dashes and brackets hold together: four of
them, or two semicolons. Each one hides how two clauses relate, and a reader
has to keep all of them open to the end. A bracket around a single word, as an
acronym has, does not count, and neither do lines that each start on a bold
label.

```sq
(define (packed) (sentence :prose #"(?:;|—|:\s|\s[–-]\s|\([^()]*\s[^()]*\)).*(?:;|—|:\s|\s[–-]\s|\([^()]*\s[^()]*\)).*(?:;|—|:\s|\s[–-]\s|\([^()]*\s[^()]*\)).*(?:;|—|:\s|\s[–-]\s|\([^()]*\s[^()]*\))|;.*;" :text (not #"^\*\*[^*\n]+\*\*[^\n]*\n\*\*")))
(rule packed-sentence
  :message "semicolons, colons, dashes and brackets hold this sentence together; make it several sentences or a list"
  (packed) @s)
```

### Matches

```md
The importer reads the file (one row per order): it checks the date; it skips drafts; a row without a total (old exports) goes to the log.
```

### Passes

```md
The importer reads one row per order. It checks the date and skips drafts. Old exports have rows without a total, and those go to the log.
```

## interrupted-sentence

An insertion of 80 characters or more, between dashes or in brackets, with the
sentence going on after it. Clauses set inside a clause cost readers more
recall than any other feature of legal prose (Martínez, Mollica and Gibson
2022).

```sq
(define (interrupted) (sentence :prose #"\w,? ?(?:—|\s[–-]\s)[^—–.!?;:]{80,}(?:—|\s[–-]\s)\s?\w|\w \([^()]{80,}\),? \w"))
(rule interrupted-sentence
  :message "a long insertion splits this sentence; finish the sentence first, then add the rest"
  (interrupted) @s)
```

### Matches

```md
The cache (which holds the parsed tree of every file the last run read, keyed by path and size) is dropped when the schema changes.
```

### Passes

```md
The cache is dropped when the schema changes. It holds the parsed tree of every file the last run read.
```

## joined-colon

Statements joined by a colon in the middle of a sentence, in a file that does
it more often than 95 of 100 human documents. The colon says that the second
statement belongs to the first and leaves out how. A colon that introduces a
list, an example or a value does not count, nor does one after a bold label.

```sq
(define (coloned) (sentence :prose #"(?:\S+ +){3,}\S+: +(?:\S+ +){4,}\S"
  :prose (not #"\{|(?i:\b(?:following|follows?|below|examples?|like this|one of|note|see|values?|options?|includes?|included|including)\b)[^:]{0,40}: |: [^:;.]*,[^:;.]*,[^,:;.]*\b(?:and|or)\b")
  :text (not #"^(?:\[.\] )?\*\*[^*\n]+\*\*[^:\n]{0,60}:")))
(rule joined-colon
  :message "a colon joins two statements, {@r.1} times per 1,000 words in this file; end the sentence there, or write how the two connect"
  :at @s
  (file :prosewords (>= $min-words) (coloned) @s) @f
  (group @s @f (rate [(coloned)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The cache holds one entry per key: the writer drops the oldest one when it fills up.
```

### Passes

```md min-words=0 max=0
The cache holds one entry per key, so the writer drops the oldest one when it fills up. The command
takes one of three values: `on`, `off` or `auto`.
```

```md min-words=0 max=50
The cache holds one entry per key: the writer drops the oldest one when it fills up. It never
reads an entry twice.
```

## joined-dash

Statements joined by a dash, in a file that does it more often than human
documents do. A dash after a bold label does not count. Editors who change such
a sentence end it at the dash or cut what follows, each in a quarter of the
cases.

```sq
(define (dashed) (sentence :prose #"^(?:\S+ +){2,}\S+(?: ?— ?| – )\S"
  :text (not #"^(?:\[.\] )?\*\*[^*\n]+\*\*[^—–\n]{0,60}[—–]")))
(rule joined-dash
  :message "a dash joins two statements, {@r.1} times per 1,000 words in this file; end the sentence there, or cut what follows"
  :at @s
  (file :prosewords (>= $min-words) (dashed) @s) @f
  (group @s @f (rate [(dashed)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The worker retries every job — a crash in the middle leaves no trace.
```

### Passes

```md min-words=0 max=0
The worker retries every job. A crash in the middle leaves no trace.
```

```md min-words=0 max=0
- **Caller timeout** (5 s) — each call ends after this long.
```

## stacked-negation

Two negations in one sentence, in a file where that is common. A reader has to
undo both to learn what does happen.

```sq
(define (negated) (sentence :prose #"(?i)(?:\b(?:not|no|never|nothing|none|without|cannot|nobody)|\w+n['’]t)\b.*(?:\b(?:not|no|never|nothing|none|without|cannot|nobody)|\w+n['’]t)\b"))
(rule stacked-negation
  :message "two negations in one sentence, {@r.1} times per 1,000 words in this file; say what does happen, or split them"
  :at @s
  (file :prosewords (>= $min-words) (negated) @s) @f
  (group @s @f (rate [(negated)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The scan does not stop at a file it cannot read.
```

### Passes

```md min-words=0 max=0
The scan skips a file it cannot read and goes on.
```

## denied-alternative

"Y, not X" or "Y, never X", in a file where that is common. The denial helps where a reader
would expect X. Elsewhere it argues with nobody.

```sq
(define (denied) (sentence :prose #"(?i), (?:and |but )?(?:not|never) [^.;:,]{1,70}(?:[.;:,)—!?]|$)" :prose (not #"(?i), (?:and |but )?not (?:only|just|to mention|that|because|least|all|every|always|necessarily|sure|yet)\b")))
(rule denied-alternative
  :message "\", not …\" denies an alternative, {@r.1} times per 1,000 words in this file; keep what holds and drop the rest, unless a reader would expect it"
  :at @s
  (file :prosewords (>= $min-words) (denied) @s) @f
  (group @s @f (rate [(denied)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The limit applies to files, not directories.
```

### Passes

```md min-words=0 max=0
The limit applies to each file. It is not only a default, and not all files count.
```

## announced-claim

A remark that vouches for the next claim or grades it: "the honest answer",
"the real question", "to be clear", "worth stating". Readers of essays quote
such sentences as the bad ones far more often than others. The phrases are in
the `remarks` table and its slots.

```sq
(define (announced) (sentence :prose (phrase "remarks")))
(rule announced-claim
  :message "this vouches for a claim or grades it; cut the remark and state the claim"
  :at @m
  (sentence :prose (phrase "remarks") @m))
```

### Matches

```md
To be clear, the job may run twice.
```

### Passes

```md
The job may run twice.
```

## joined-semicolon

Clauses joined by a semicolon, in a file that does it more often than 95 of 100
human documents. ASD-STE100, the controlled English of aircraft manuals, does
without semicolons altogether. One is rarely a problem. As a habit they leave
the reader to work out how the clauses relate.

```sq
(define (semicoloned) (sentence :prose #";"))
(rule joined-semicolon
  :message "a semicolon joins clauses, {@r.1} times per 1,000 words in this file; make two sentences, or write how the two connect"
  :at @s
  (file :prosewords (>= $min-words) (semicoloned) @s) @f
  (group @s @f (rate [(semicoloned)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The queue keeps failed jobs for a week; the cleaner deletes them on Monday.
```

### Passes

```md min-words=0 max=0
The queue keeps failed jobs for a week. The cleaner deletes them on Monday.
```

```md min-words=0 max=80
The queue keeps failed jobs for a week; the cleaner deletes them on Monday.
```

## bracketed-remark

Remarks of three words or more in brackets, in a file with more of them than 95
of 100 human documents. A bracket says that its content matters less. When
every other sentence has one, readers cannot tell which they may skip.

```sq
(define (bracketed) (sentence :prose #"\([^()]*\p{L}[^()]*\s[^()]*\s[^()]*\)"))
(rule bracketed-remark
  :message "a remark in brackets, {@r.1} per 1,000 words in this file; cut it, or give it a sentence of its own"
  :at @s
  (file :prosewords (>= $min-words) (bracketed) @s) @f
  (group @s @f (rate [(bracketed)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The importer skips drafts (they have no total yet) and logs their numbers.
```

### Passes

```md min-words=0 max=0
The importer skips drafts, which have no total yet, and logs their numbers. The limit (10 MB) is fixed.
```

## absolute-word

"Every", "never", "nothing", "exactly" and their relatives, in a file that uses
them more often than 95 of 100 human documents. Such a word is right where
an exception would break something. Elsewhere it adds weight and no
information. The words are in the `absolutes` table.

```sq
(define (absolute) (sentence :prose (phrase "absolutes")))
(rule absolute-word
  :message "{@r.1} sentences per 1,000 words here say every, never, nothing or exactly; keep the word only where an exception would matter"
  :at @s
  (file :prosewords (>= $min-words) (absolute) @s) @f
  (group @s @f (rate [(absolute)] @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
Every setting lives in exactly one file, and nothing else reads it.
```

### Passes

```md min-words=0 max=0
The settings live in one file, which only the server reads.
```

## stock-image

An image in place of a plain word, in a file where that is common: a check is a
"gate", a file "lives in" a folder, and what is needed is "load-bearing". The
`images` table gives the plain form of each. An image brings along meanings the
writer did not choose, and readers of essays quote these sentences often.

```sq
(define (imaged) (sentence :prose (phrase "images")))
(rule stock-image
  :message "\"{?w}\" is an image, a habit in this file ({@r.1} per 1,000 words); say what it stands for here, or write \"{?plain}\""
  :at @m
  (row :table "images" :key ?w :value ?plain)
  (file :prosewords (>= $min-words) :prosewords ?words (sentence :prose (word ?w) @m)) @f
  (group @m @f ?words ?w ?plain
    (rate [(imaged)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
The lock file lives in the cache folder.
```

```md min-words=0 min-places=1 max=0
This check is load-bearing.
```

### Passes

```md min-words=0 min-places=1 max=0
The lock file is in the cache folder. The build needs this check.
```

## unexplained-term

A made-up term that the file never explains: "the minutes ledger", "the credit
gate". The writer knew what it stood for and left that out. The rule reports the
first "the X gate" in a file that has named neither the term nor its noun before,
headings, tables and code included.

`abstract` lists the nouns. `established` in `[lint.data]` adds the terms your
readers know.

```sq
(rule unexplained-term
  :message "the file does not explain \"the {?term}\"; say what it is, or name the thing itself"
  :at @s
  (row :table "abstract" :value ?noun)
  (file :prosewords (>= $min-words)
    (sentence :words (> 5)
      :prose #"(?:^|[^(\w])[Tt]he (?<term>[a-z]+(?:-[a-z]+)* (?<noun>[a-z]+))(?:[.,;!?]|$| (?:has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|never|also|still|already|itself|if|when|because|before|after|while|once|unless|until|and|or|to|on|at|with|by|for)\b)"
      :prose (new ?term "established") :prose (new ?noun) :prose (not (phrase "settled"))) @s))
```

### Matches

```md min-words=0
Deliveries, picks and the record workspace all ask the credit gate.
```

```md min-words=0
Calls with a subscription do not use the paid ledger and need no estimate.
```

### Passes

```md min-words=0
A credit gate blocks orders above the limit. Deliveries and picks ask the credit gate.
```

```md min-words=0
Deliveries and picks ask the credit gate, which blocks orders above the limit.
```

```md min-words=0
The existing byte-for-byte tests are the regression oracle.
```

```md min-words=0
Orders run through the validation gate in `scripts/validate.mjs` before they ship.
```

```md min-words=0
The fuzz job runs the **authoritative** `py_rapidfuzz` gate on each commit.
```

```md min-words=0
Deploy the token with your own key before you call the smart contract.
```

## padding-noun

An abstract noun after the word that says it all: "the endpoint surface" for
"the endpoints". The reader looks for a second thing and there is none. The rule
reports the first use of each such pair.

`padding` lists the nouns. Terms in `established`, such as "the attack surface",
pass.

```sq
(rule padding-noun
  :message "\"{?noun}\" adds little to \"{?term}\"; write \"{?word}\" or its plural, or say what about it you mean"
  :at @s
  (row :table "padding" :value ?noun)
  (file :prosewords (>= $min-words)
    (sentence :words (> 5)
      :prose #"(?:^|[^(\w])(?:[Tt]he|[Aa]n?|[Ii]ts|[Oo]ur|[Yy]our|[Ee]ach|[Ee]very|[Tt]his) (?<term>(?<word>[a-z]+(?:-[a-z]+)*) (?<noun>[a-z]+))(?:[.,;:!?)]|$| (?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|never|also|still|already|itself|if|when|because|before|after|while|once|unless|until|and|or|to|in|on|at|with|by|from|for|that|which)\b)"
      :prose (new ?term "established") :prose (not (phrase "full"))) @s))
```

### Matches

```md min-words=0
These two documents describe how login works and the endpoint surface.
```

```md min-words=0
None of the pin machinery is dead, since one backend still calls it.
```

### Passes

```md min-words=0
These two documents describe how login works and which endpoints there are.
```

```md min-words=0
Each open port adds to the attack surface of the server.
```

```md min-words=0
Correct the stale claim about instrumentation that the fold surfaces.
```

```md min-words=0
Names that change at the prompt boundary leak without a designed surface.
```

## unseen-work

A sentence about the work on the text: "an earlier version of this section said",
"checked in this session". The reader has only the text in front of them. Say
what holds now, and keep the history in the commit or the changelog.

```sq
(rule unseen-work
  :message "this is about the work on the text, which its reader did not see; say what holds now"
  :at @m
  (file :prosewords (>= $min-words) (sentence :prose (phrase "unseen-work") @m)))
```

### Matches

```md min-words=0
State the bound precisely, because an earlier version of this section did not.
```

```md min-words=0
Both services list no projects, checked in this session.
```

### Passes

```md min-words=0
The earlier version of the parser read the whole file.
```

```md min-words=0
The method returns the date this session will expire.
```

## packed-item

A list item that holds a whole paragraph. A list helps readers compare short,
like things; reasoning in a list loses its connections.

```sq
(define (packed-items) (item > (paragraph :prosewords (> 80))))
(rule packed-item
  :message "a list item of {@p.prosewords} words; at most {$max}: split it into sub-items, or give the explanation a paragraph of its own"
  (item > (paragraph :prosewords (> $max)) @p))
```

### Matches

```md max=8
- The worker reads the queue every second and writes each job to disk.
```

### Passes

```md max=8
- The worker reads the queue every second.
```

## packed-cell

A table cell with sentences in it.

```sq
(define (packed-cells) (cell :prosewords (> 40)))
(rule packed-cell
  :message "a table cell of {@c.prosewords} words; at most {$max}: give each fact a row, or move the explanation into the text"
  (cell :prosewords (> $max)) @c)
```

### Matches

```md max=8
| Flag | Meaning |
|---|---|
| `-v` | Prints every file as it is read and the time each one took. |
```

### Passes

```md max=8
| Flag | Meaning |
|---|---|
| `-v` | Prints every file. |
```

## long-sentence

A sentence far past the usual limits of 20 to 40 words. Of two Stack Exchange
answers to one question, the one with such a sentence gets fewer votes in 54%
of the pairs.

```sq
(rule long-sentence
  :message "a sentence of {@s.prosewords} words; at most {$max}: split it where the second statement starts"
  (sentence :prosewords (> $max) :text (not #"^\*\*[^*\n]+\*\*[^\n]*\n\*\*")) @s)
```

### Matches

```md max=8
The worker reads the queue every second and writes each job to disk.
```

### Passes

```md max=8
The worker reads the queue every second. It writes each job to disk.
```

## long-paragraph

A paragraph over the 150 words of plainlanguage.gov. Of two Stack Exchange
answers to one question, the one with such a paragraph gets fewer votes in 62%
of the pairs, and raters find it less coherent in answers of language models.

```sq
(rule long-paragraph
  :message "a paragraph of {@p.prosewords} words; at most {$max}: start a new one where the topic changes"
  (paragraph :prosewords (> $max)) @p)
```

### Matches

```md max=8
The worker reads the queue every second. It writes each job to disk.
```

### Passes

```md max=8
The worker reads the queue every second.

It writes each job to disk.
```

## comma-tail

A comment on the sentence, hung on its end: ", a testament to", ", making it
ideal for". Expert editors remove it from half of the AI drafts that have one.

```sq
(define (tailed) (sentence :prose #"(?i), (?:thus |thereby )?making (?:it|them|this) (?:an? |the )?(?:\w+ )?(?:easy|easier|ideal|possible|perfect|suitable|simple|simpler|great|excellent|essential|invaluable|choice|solution|tool)\b[^.;:]*[.!]$|, (?:an?|the) (?:(?:\w+|\w+-\w+) ){0,2}(?:reminder|testament|sign|symbol|reflection|nod|signal|mix|blend|sense|contrast) (?:of|to|that|between)\b[^,;:]*[.!]$"))
(rule comma-tail
  :message "the sentence ends on a comment about itself; cut it, or state the fact behind it"
  (tailed) @s)
```

### Matches

```md
The parser works in one pass, making it ideal for large files.
```

### Passes

```md
The parser works in one pass and reads a 2 GB file in 40 seconds.
```

## additive-opener

A sentence that opens on "Additionally" or one of its relatives. Connectives
for cause and contrast help readers, additive ones do not (Kleijn, Pander Maat
and Sanders 2019).

```sq
(define (additive) (sentence :prose (phrase "openers")))
(rule additive-opener
  :message "the opener only says \"and\"; cut it, or name how the two sentences connect"
  (additive) @s)
```

### Matches

```md
Additionally, the server logs each request.
```

### Passes

```md
The server logs each request.
```

## bare-comparison

A comparison that promises a measurement and gives none.

```sq
(define (bare) (sentence :prose (phrase "comparisons") :prose (not #"\d")))
(rule bare-comparison
  :message "a comparison without a figure; give the measurement, or say what changed"
  :at @m
  (sentence :prose (phrase "comparisons") @m :prose (not #"\d")))
```

### Matches

```md
The new index is significantly faster.
```

### Passes

```md
The new index answers in 4 ms, down from 90 ms.
```

## unnamed-source

A claim put in the mouth of someone unnamed, in a sentence without a reference
or a figure.

```sq
(define (unnamed) (sentence :prose (phrase "unnamed") :prose (not #"\[|\(\w+[^)]*\d{4}|\d{2,}|\b[Ii]f (?:the |most |many )?experts")))
(rule unnamed-source
  :message "a claim from someone unnamed; name the source, or make the claim yourself"
  (unnamed) @s)
```

### Matches

```md
Studies show that short functions have fewer bugs.
```

### Passes

```md
In our tracker, functions under 40 lines had half the bugs per line.
```

## stacked-hedge

Two hedges for one doubt.

```sq
(define (hedged) (sentence :prose (phrase "hedges")))
(rule stacked-hedge
  :message "two hedges for one doubt; keep one"
  :at @m
  (sentence :prose (phrase "hedges") @m))
```

### Matches

```md
The job may possibly run twice.
```

### Passes

```md
The job may run twice.
```

## wordy-phrase

Phrases of the `wordy` table, which gives the short form of each. The table
follows plainlanguage.gov and the lists of prose linters such as write-good and
proselint. The short form saves words; it has not been shown to help
understanding.

```sq
(rule wordy-phrase
  :message "\"{?w}\": write \"{?short}\""
  :at @m
  (row :table "wordy" :key ?w :value ?short)
  (sentence :prose (word ?w) @m))
```

### Matches

```md
Restart the server in order to load the key.
```

### Passes

```md
Restart the server to load the key.
```

## ease-word

Telling the reader that a step is easy. "Easily" and "just" have other uses,
so only instructions count.

```sq
(define (eased) (sentence :prose (phrase "ease")))
(rule ease-word
  :message "calling a step easy does not help a reader who is stuck; cut the word"
  :at @m
  (sentence :prose (phrase "ease") @m))
```

### Matches

```md
You can simply edit the config file.
```

### Passes

```md
Edit the config file.
```

## praise-word

Words of the `praise` table, which rate a thing where the reader needs to know
what it does.

```sq
(rule praise-word
  :message "\"{?w}\" praises; say what the thing does"
  :at @m
  (row :table "praise" :value ?w)
  (sentence :prose (word ?w) @m))
```

### Matches

```md
The library has robust error handling.
```

### Passes

```md
The library retries a failed request three times, then returns the error.
```

## link-text

A link whose text does not say where it leads.

```sq
(rule link-text
  :message "the link text does not say where it leads; name the target"
  (link :norm /^(?:here|click here|this|link|this link|this page|this article|this document|see here|read more|learn more|more)$/) @l)
```

### Matches

```md
The format is described [here](format.md).
```

### Passes

```md
See the [file format](format.md).
```

## chat-residue

A line that answers a prompt.

```sq
(rule chat-residue
  :message "a line from a chat, addressed to whoever asked; delete it"
  (sentence :prose #"(?i)\bi hope this helps\b|\bas an ai (?:language )?(?:model|assistant)\b|^(?:certainly|absolutely)!|\bas of my (?:last|knowledge)\b|^here(?:['’]s| is) (?:the|your|an?) (?:updated|revised|improved|rewritten|polished)\b|\blet me know if you(?:['’]d| would) like me to\b") @s)
```

### Matches

```md
Here's the updated README with your changes.
```

### Passes

```md
The README lists every flag.
```
