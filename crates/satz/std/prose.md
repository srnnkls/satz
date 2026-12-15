---
description: LLM prose patterns, flagged on sight or by their rate per 1,000 prose words of human text. Off until enabled.
default: off
params:
  min-words: 300
  corrective-antithesis: {max: 5.17}
  additive-antithesis: {max: 3.18}
  rather-than: {max: 6.7}
  postposed-negation: {max: 5.17}
  concessive-pivot: {max: 2.98}
  caveat-marker: {max: 12.73}
  bullet-density: {max: 91.05}
  em-dash: {max: 8.23}
  tricolon: {max: 3.26}
  copula-avoidance: {max: 1.75}
  participle-tail: {max: 1.53}
  significance-claim: {max: 0.6}
  stock-vocabulary: {max: 6.7}
  abstract-verb: {max: 2.56}
  sentence-rhythm: {min: 0.4, min-sentences: 8}
  paragraph-rhythm: {min: 0.36, min-paragraphs: 6}
  overrep: {ratio: 10, min-count: 3}
data:
  restart-stops: [when, then, but, and, yet, right, normal, true, sure, only, still, rarely, already, wrong, want, just, couldn, could, saw, started, remember, struggled, watched, goal, took, kept, reminded, time, have, acted, smiled, think, give, grab, gave, turn, justify]
  restart-verbs: [were, wasn, weren, aren]
  time-units: [minute, minutes, hour, hours, day, days, year, years, second, seconds]
  after-stops: [with, even]
  additive-stops: [I]
  caveats: [may, might, perhaps, possibly, arguably, generally, typically, could potentially, tends to, it's worth noting, it is worth noting]
  significance: [a testament to, plays a crucial role, plays a pivotal role, plays a vital role, plays a key role, plays a significant role, a pivotal moment, evolving landscape, indelible mark, deeply rooted, setting the stage for, sets the stage for, underscores the importance, highlights the importance, reflects broader, focal point, key turning point, enduring legacy, lasting impact]
  stock-words: [additionally, boasts, bolstered, delve, delves, emphasizing, enduring, garner, intricate, intricacies, interplay, meticulously, pivotal, underscore, underscores, tapestry, testament, vibrant, fostering, highlighting, showcasing, showcases, dependable, multifaceted, prioritize, quietly]
  abstract-verbs: [keeps, leaves, matters, belongs]
  baseline: {adaptable: 0.000633, beacon: 0.000915, burgeoning: 0.000352, camaraderie: 0.000774, clarion: 7.03e-05, complexities: 0.00331, corridors: 0.00204, coursing: 0.000211, crackled: 7.03e-05, crescendo: 0.000492, dappled: 7.03e-05, echoing: 0.00204, embodiment: 0.000915, fleeting: 0.00134, flicker: 0.0012, forefront: 0.000633, gestured: 0.000352, glimmer: 0.000915, grandeur: 0.0012, grapple: 0.000633, harrowing: 0.000492, illuminating: 0.000492, inclusivity: 0.000352, innovate: 0.00148, instilled: 0.000211, interplay: 0.00176, intricacies: 0.000774, intricate: 0.00162, intricately: 0.000211, kaleidoscope: 0.000211, labyrinthine: 0.000211, misstep: 7.03e-05, multifaceted: 0.000211, navigated: 0.000211, necessitates: 0.00148, newfound: 0.000633, normalcy: 0.000211, overstated: 7.03e-05, palpable: 0.00106, prioritize: 0.00345, prioritizes: 0.000774, pulsing: 0.000633, punctuated: 0.000774, reeling: 0.000774, reminder: 0.00753, reverberate: 7.03e-05, rustle: 0.000774, seep: 0.000352, seeped: 0.000352, skepticism: 0.00106, tirelessly: 0.000633, triumphs: 0.000633, underscores: 0.0148, unease: 0.000774, unfolds: 0.0012, unravel: 0.000633, unyielding: 0.000492, wafted: 0.000352, weaving: 0.000915, wove: 7.03e-05}
---

# Prose

The patterns of the field guide on LLM speech tics that text alone shows.
Presence rules report each instance of a phrase human writing rarely needs.
Density rules judge patterns that are fine once and a tic in excess: a file
of at least `min-words` prose words is measured by its rate per 1,000 prose
words against `max`, or `min` for the rhythm rules, thresholds calibrated
on human text. Each density finding points at its file and lists every hit
as a related location. Typesetting conventions, such as bold in running text
and hyphens in ranges, are std/typeset's; whether sentences connect is
std/cohesion's.

All rules read `:prose`, so code spans, markup and double-quoted text are
left out: a pattern quoted as an example is no instance of it.

The antithesis rules port the five regexps of Appendix L of Paech, Roush,
Goldfeder and Shwartz-Ziv, "Antislop" (ICLR 2026, CC BY 4.0), with their
lookahead exclusions as data tables.

## salience-flag

A sentence that opens by declaring its own importance.

```sq
(rule salience-flag
  :message "the sentence declares its importance; state the consequence instead"
  (sentence :prose /(?i)^this (?:matters|is important)\b/) @s)
```

### Matches

```md
This matters. The cache holds stale keys.
```

### Passes

```md
The cache holds stale keys, so reads return old values.
```

## importance-frame

A heading or sentence framed as why something matters.

```sq
(rule importance-frame
  :message "\"why it matters\" frames instead of informing; say what follows"
  [(heading :prose /(?i)^why\b.+\bmatters?\b/) (sentence :prose /(?i)^why\b.+\bmatters\b/)] @n)
```

### Matches

```md
## Why caching matters

Reads are faster.
```

### Passes

```md
## Caching

Reads are faster.
```

## signpost

A phrase that announces the point before making it.

```sq
(rule signpost
  :message "a signpost announces the point; make it"
  :at @m
  (sentence :prose /(?i)\b(?:here['’]s (?:the part|what|why)|the honest answer is)\b/ @m) @s)
```

### Matches

```md
Here's the part that surprised us: reads got slower.
```

### Passes

```md
Reads got slower after the change.
```

## recap-marker

A sentence that opens a recap of what was just said.

```sq
(rule recap-marker
  :message "a recap marker repeats what the reader just read"
  (sentence :prose /(?i)^(?:in short|in summary|to sum up|tl;dr)\b/) @s)
```

### Matches

```md
The cache holds stale keys. In short, reads return old values.
```

### Passes

```md
The cache holds stale keys. Reads return old values.
```

## stock-validator

Praise of the question or agreement before any content.

```sq
(rule stock-validator
  :message "a stock validation; answer instead"
  :at @m
  (sentence :prose /(?i)\b(?:you['’]re (?:absolutely|completely) right|great question)\b/ @m) @s)
```

### Matches

```md
Great question! The cache expires hourly.
```

### Passes

```md
The cache expires hourly.
```

## corrective-antithesis

"It's not X. It's Y.": a negated alternative nobody proposed, then the claim.
Human writers use it too, so the rule counts paragraphs that hold one.
Appendix L patterns 1 to 4; each paragraph counts once and is a related
location.

```sq
(rule corrective-antithesis
  :message "{@f.path} denies an alternative before the claim in {@r.2} paragraphs per 1,000 words; at most {$max}"
  :at @f :related @p
  (file :prosewords (>= $min-words)
    [(paragraph :prose /(?i)\b(?:\w+n['’]t)\s+[^.;:?!…]{1,100}?[.;:?!…]\s*(?:it|they|you)(?:['’](?:s|re|m))?\s+(?-i:(?<next>[a-z]{2,}(?:[a-km-z][a-z]|l[a-xz])))\b(?<after>)/)
     (paragraph :prose /(?i)\bnot\s+(?:just|only|merely|because)\s+[^.;:?!…]{1,100}?[.;:?!…]\s*(?:it|they|you)(?:['’](?:s|re|m))?\s+(?-i:(?<next>[a-z]{2,}(?:[a-km-z][a-z]|l[a-xz])))\b(?<after>)/)
     (paragraph :prose /(?i)\b(?:\w+n['’]t|not)\s+(?:just|only|merely)?\s*[^—–.?!…]{1,80}?(?:[—–]|\s-{1,2}\s)\s*\w+(?:['’]\w+)?\s+(?<next>)(?<after>)/)
     (paragraph :prose /(?i)\b(?:wasn['’]t|weren['’]t|isn['’]t|aren['’]t|ain['’]t|not)\s+(?-i:(?<after>[a-z]+|[^a-z\s]\w*))\b[^.;:?!…]{0,120}?[.;:?!…]\s*(?:it|they|you|that)(?:\s+(?:was|were|is|are)\b|['’](?:s|re|m)\b)(?<next>)/)
     (paragraph :prose /(?i)\bno\s+longer\s+(?:just|only|merely)?\s*[^.;:?!…]{1,120}[.;:?!…]\s*(?:it|they|you)\s+(?:is|are|was|were)\b(?<next>)(?<after>)/)] @p) @f
  (not (row :table "restart-stops" :value ?next))
  (not (row :table "restart-verbs" :value ?next))
  (not (row :table "time-units" :value ?after))
  (not (row :table "after-stops" :value ?after))
  (group @f (rate @p @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
It wasn't the rain. It was the silence.
```

### Passes

```md min-words=0 max=0
It wasn't even close, and it was over by noon. We no longer ship it. I cannot wait; it was lovely.
```

## additive-antithesis

"Not X, but Y" and "not only X but also Y", counted by paragraph as
`corrective-antithesis` is. Appendix L pattern 5, which leaves out "but I".

```sq
(rule additive-antithesis
  :message "{@f.path} stacks a denied alternative on the claim in {@r.2} paragraphs per 1,000 words; at most {$max}"
  :at @f :related @p
  (file :prosewords (>= $min-words)
    [(paragraph :prose /(?i)\b(?:wasn['’]t|weren['’]t|isn['’]t|aren['’]t|ain['’]t|not)\s+(?:just|only|merely)?\s*[^.?!…]{1,80}?[,;:—–-]\s*but\s+(?<next>\w+)\b/)
     (paragraph :prose /(?i)\bnot\s+only\b[^.?!…]{1,80}?\bbut\s+also\b(?<next>)/)] @p) @f
  (not (row :table "additive-stops" :value ?next))
  (group @f (rate @p @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The fix is not a patch, but a redesign.
```

### Passes

```md min-words=0 max=0
I did not want to go, but I went.
```

## cleft-antithesis

"What matters is not X but Y."

```sq
(rule cleft-antithesis
  :message "a cleft contrast; say what matters"
  :at @m
  (sentence :prose /(?i)\bwhat matters (?:is|was) not\b.+\bbut\b/ @m) @s)
```

### Matches

```md
What matters is not the tool but the habit.
```

### Passes

```md
The habit matters more than the tool.
```

## fragment-antithesis

A fragment followed by "Not Y.": "Clarity. Not cleverness."

```sq
(rule fragment-antithesis
  :message "a fragment pair contrasts with what nobody proposed"
  :at @m
  (paragraph
    (sentence :prosewords (<= 4))
    . (sentence :prosewords (<= 4) :prose /(?i)^not\s+[^,;:]+[.!]$/ @m)))
```

### Matches

```md
Clarity. Not cleverness.
```

### Passes

```md
Clarity matters. Cleverness does too.
```

## countdown

"No X. No Y. Just Z."

```sq
(rule countdown
  :message "a countdown of fragments; say what it offers"
  (paragraph
    (sentence :prose /(?i)^no\s/) @s
    . (sentence :prose /(?i)^no\s/)
    . (sentence :prose /(?i)^just\s/)))
```

### Matches

```md
No setup. No config. Just results.
```

### Passes

```md
It needs no setup and no config.
```

## challenges-formula

The "Despite its …, faces challenges" closing, after Wikipedia's Signs of AI
writing.

```sq
(rule challenges-formula
  :message "a \"despite …, challenges\" formula; state the specific problem"
  (sentence :prose /(?i)^despite (?:its|their|these|this|the)\b.*\bchallenges?\b/) @s)
```

### Matches

```md
Despite its speed, the parser faces several challenges.
```

### Passes

```md
The parser is fast but leaks memory on deep nesting.
```

## rather-than

"Rather than" and "instead of", at most twice the rate of 2019 ACL papers
(0.134 per 1,000 words, Zamaraeva et al. 2026).

```sq
(rule rather-than
  :message "{@f.path} says \"rather than\" or \"instead of\" {@r.2} times per 1,000 words; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /(?i)\b(?:rather than|instead of)\b/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
We model the process rather than the outcome.
```

### Passes

```md min-words=0 max=0
We model the process.
```

## postposed-negation

"Y, not X", at most twice the 2019 human rate (0.049, Zamaraeva et al. 2026).

```sq
(rule postposed-negation
  :message "{@f.path} has \"Y, not X\" {@r.2} times per 1,000 words; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /(?i),\s+not\s+(?:just\s+|only\s+|merely\s+)?[^.;:,]{1,60}(?:[.;:]|$)/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The bottleneck is memory, not compute.
```

### Passes

```md min-words=0 max=0
The bottleneck is memory.
```

## concessive-pivot

"While X, Y" openers.

```sq
(rule concessive-pivot
  :message "{@f.path} opens {@r.2} sentences per 1,000 words with \"While …,\"; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /^While\b[^,]+,/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
While speed matters, reliability matters more.
```

### Passes

```md min-words=0 max=0
Reliability matters more than speed.
```

## caveat-marker

Hedges from the `caveats` lexicon.

```sq
(rule caveat-marker
  :message "{@f.path} hedges {@r.2} sentences per 1,000 words; at most {$max}"
  :at @f :related @s
  (row :table "caveats" :value ?c)
  (file :prosewords (>= $min-words) (sentence :prose (word ?c)) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The cache might expire early.
```

### Passes

```md min-words=0 max=0
The cache expires hourly.
```

## bullet-density

List items that hold a paragraph.

```sq
(rule bullet-density
  :message "{@f.path} has {@r.2} list items per 1,000 words; at most {$max}"
  :at @f :related @i
  (file :prosewords (>= $min-words) (item (paragraph)) @i) @f
  (group @f (rate @i @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
- One point.
```

### Passes

```md min-words=0 max=0
One point.
```

## em-dash

Sentences with an em dash.

```sq
(rule em-dash
  :message "{@f.path} has {@r.2} sentences per 1,000 words with an em dash; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /—/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The cache — small and fast — holds keys.
```

### Passes

```md min-words=0 max=0
The cache, small and fast, holds keys.
```

## tricolon

Lists of exactly three, run in or in parentheses.

```sq
(rule tricolon
  :message "{@f.path} lists three items {@r.2} times per 1,000 words; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /(?:^|[^,]\s)\w+, \w+,? (?:and|or) \w+\b|\(\w+, \w+, \w+\)/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
We tested red, green, and blue.
```

### Passes

```md min-words=0 max=0
We tested red, green, blue, and gold.
```

## copula-avoidance

"Serves as", "stands as", "boasts" and "functions as" in place of "is" or
"has".

```sq
(rule copula-avoidance
  :message "{@f.path} replaces \"is\" or \"has\" {@r.2} times per 1,000 words; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /(?i)\b(?:serves? as|stands? as|functions? as|boasts?)\b/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The cache serves as a buffer.
```

### Passes

```md min-words=0 max=0
The cache is a buffer.
```

## participle-tail

A sentence that ends on an "-ing" phrase glossing its own significance.

```sq
(rule participle-tail
  :message "{@f.path} ends {@r.2} sentences per 1,000 words on an \"-ing\" gloss; at most {$max}"
  :at @f :related @s
  (file :prosewords (>= $min-words) (sentence :prose /(?i),\s+(?:highlighting|underscoring|emphasizing|reflecting|symbolizing|showcasing|ensuring|contributing to|fostering|cultivating|enhancing|encompassing|reinforcing|solidifying|paving the way)\b[^.;:]*[.!]?$/) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The parser caches every token, ensuring fast lookups.
```

### Passes

```md min-words=0 max=0
The parser caches every token, so lookups are fast.
```

## significance-claim

Stock claims of importance from the `significance` table.

```sq
(rule significance-claim
  :message "{@f.path} claims significance {@r.2} times per 1,000 words; at most {$max}"
  :at @f :related @s
  (row :table "significance" :value ?c)
  (file :prosewords (>= $min-words) (sentence :prose (word ?c)) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The scheduler plays a pivotal role in the release.
```

### Passes

```md min-words=0 max=0
The scheduler orders the release steps.
```

## stock-vocabulary

Sentences with a word of the `stock-words` table, the vocabulary Wikipedia's
Signs of AI writing lists for 2023 to 2026 less words common in technical
prose. Where `overrep` weighs each word against its own baseline, this rule
counts the table as a whole.

```sq
(rule stock-vocabulary
  :message "{@f.path} uses stock vocabulary in {@r.2} sentences per 1,000 words; at most {$max}"
  :at @f :related @s
  (row :table "stock-words" :value ?c)
  (file :prosewords (>= $min-words) (sentence :prose (word ?c)) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The design delves into a rich tapestry of options.
```

### Passes

```md min-words=0 max=0
The design lists three options.
```

## abstract-verb

Design prose that keeps, leaves, matters and belongs: "the type keeps the
invariant", "this leaves the caller free", "what matters is", "the check
belongs in the parser". Each verb stands in for a mechanism the sentence
does not name.

```sq
(rule abstract-verb
  :message "{@f.path} uses keeps, leaves, matters or belongs in {@r.2} sentences per 1,000 words; at most {$max}"
  :at @f :related @s
  (row :table "abstract-verbs" :value ?v)
  (file :prosewords (>= $min-words) (sentence :prose (word ?v)) @s) @f
  (group @f (rate @s @f @r (> $max))))
```

### Matches

```md min-words=0 max=0
The check belongs in the parser.
```

### Passes

```md min-words=0 max=0
The parser runs the check.
```

## sentence-rhythm

Sentence lengths that barely vary, as a coefficient of variation below
`min` over at least `min-sentences` sentences. Opus 5.5's text measures
0.475 (Pangram).

```sq
(rule sentence-rhythm
  :message "{@f.path} varies its sentence lengths by {@v.2}; at least {$min}"
  :at @f
  (file :prosewords (>= $min-words) (sentence) @s) @f
  (group @f (count @s @n (>= $min-sentences)) (cv :prosewords @s @v (< $min))))
```

### Matches

```md min-words=0 min-sentences=3
One two three four. One two three four. One two three four.
```

### Passes

```md min-words=0 min-sentences=3
One. One two three four five six seven. One two three.
```

## paragraph-rhythm

Paragraph lengths that barely vary, as a coefficient of variation below
`min` over at least `min-paragraphs` paragraphs: every paragraph the same
size, whatever it has to say.

```sq
(rule paragraph-rhythm
  :message "{@f.path} varies its paragraph lengths by {@v.2}; at least {$min}"
  :at @f
  (file :prosewords (>= $min-words) (paragraph) @p) @f
  (group @f (count @p @n (>= $min-paragraphs)) (cv :prosewords @p @v (< $min))))
```

### Matches

```md min-words=0 min=0.5 min-paragraphs=2
The parser reads tokens from the stream.

The writer emits nodes into the tree.
```

### Passes

```md min-words=0 min=0.5 min-paragraphs=2
The parser reads tokens.

The writer emits nodes into the tree, one per token, and closes each subtree when the parser reports the end of a block, so that the tree always mirrors the input.
```

## overrep

Words the file uses far more often than human text of its genre: in at
least `min-count` sentences, at over `ratio` times their `baseline` rate,
after Paech et al. §3. The rate counts sentences that hold the word, the
baseline counts occurrences, so the comparison errs toward silence. The
`baseline` table holds 60 words that every instruct model of the HAP-E
corpus uses at least three times as often as the human texts it continued,
each with its occurrences per 1,000 words of pre-2022 human text; set your
own under `[lint.config.overrep.baseline]`.

```sq
(rule overrep
  :message "\"{?w}\" appears in {@r.2} sentences per 1,000 words, over {$ratio}x its baseline of {?h}"
  :at @f :related @s
  (row :table "baseline" :key ?w :value ?h)
  (file :prosewords (>= $min-words) (sentence :prose (word ?w)) @s) @f
  (group ?w ?h @f
    (rate @s @f @r (> (* ?h $ratio)))
    (count @s @n (>= $min-count))))
```

### Matches

```md min-words=0 min-count=1 baseline.tapestry=0.01
A rich tapestry of ideas.
```

### Passes

```md min-words=0 min-count=1 baseline.tapestry=0.01
A rich mix of ideas.
```
