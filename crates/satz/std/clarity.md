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
data:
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
  (file :path ?p :prosewords (>= $min-words) (coloned) @all) @f
  (file :path ?p (coloned) @s)
  (group @s @f (rate @all @f @r (> $max))))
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
  (file :path ?p :prosewords (>= $min-words) (dashed) @all) @f
  (file :path ?p (dashed) @s)
  (group @s @f (rate @all @f @r (> $max))))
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
  (file :path ?p :prosewords (>= $min-words) (negated) @all) @f
  (file :path ?p (negated) @s)
  (group @s @f (rate @all @f @r (> $max))))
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

"Y, not X", in a file where that is common. The denial helps where a reader
would expect X. Elsewhere it argues with nobody.

```sq
(define (denied) (sentence :prose #"(?i), (?:and |but )?not [^.;:,]{1,70}(?:[.;:,)—!?]|$)" :prose (not #"(?i), (?:and |but )?not (?:only|just|to mention|that|because|least|all|every|always|necessarily|sure|yet)\b")))
(rule denied-alternative
  :message "\", not …\" denies an alternative, {@r.1} times per 1,000 words in this file; keep what holds and drop the rest, unless a reader would expect it"
  :at @s
  (file :path ?p :prosewords (>= $min-words) (denied) @all) @f
  (file :path ?p (denied) @s)
  (group @s @f (rate @all @f @r (> $max))))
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
such sentences as the bad ones far more often than others.

```sq
(define (announced) (sentence :prose #"(?i)\b(?:to be (?:clear|honest|fair|precise)\b|honestly,|the honest \w+|(?:not|n['’]t) pretend\b|worth (?:saying|stating|naming|knowing|pausing)\b|(?:must|should|has to) be (?:said|stated|admitted) that|the (?:real|hard|harder|hardest|deeper|genuine|interesting) (?:question|point|problem|answer|issue|cost|risk|reason|difference|distinction)\b)"))
(rule announced-claim
  :message "this vouches for a claim or grades it; cut the remark and state the claim"
  (announced) @s)
```

### Matches

```md
To be clear, the job may run twice.
```

### Passes

```md
The job may run twice.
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
(define (additive) (sentence :prose #"^(?:Additionally|Furthermore|Moreover|In addition|What['’]s more|On top of that),"))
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
(define (bare) (sentence :prose #"(?i)\b(?:(?:significantly|dramatically|substantially|greatly|vastly|considerably|noticeably|drastically|massively|far|way) (?:faster|better|slower|more|less|fewer|higher|lower|larger|smaller|easier|simpler|cheaper|cleaner|improve[sd]?|reduce[sd]?|increase[sd]?)|(?:improve|reduce|increase|cut|boost)(?:s|d|ed)? (?:\w+ ){0,3}(?:significantly|dramatically|substantially|greatly|considerably|drastically))\b" :prose (not #"\d")))
(rule bare-comparison
  :message "a comparison without a figure; give the measurement, or say what changed"
  (bare) @s)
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
(define (unnamed) (sentence :prose #"(?:^|[,;:] |\bthat |\b[Bb]ut |\b[Aa]nd )(?:[Mm]any |[Ss]ome |[Mm]ost |[Rr]ecent |[Ss]everal |[Nn]umerous |[Tt]he )?(?:[Ss]tudies|[Rr]esearch|[Ee]xperts|[Cc]ritics|[Oo]bservers|[Aa]nalysts|[Rr]esearchers) (?:have |has )?(?:shown?|shows|suggests?|agree|say|indicates?|believe|argue|proven?|proves|found|finds?)\b|\b[Bb]est practices? (?:suggest|recommend|dictate)s?\b" :prose (not #"\[|\(\w+[^)]*\d{4}|\d{2,}|\b[Ii]f (?:the |most |many )?experts")))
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
(define (hedged) (sentence :prose #"(?i)\b(?:(?:may|might|could|can) (?:potentially|possibly|perhaps|conceivably)|(?:perhaps|possibly) (?:may|might|could)|(?:generally|usually|typically|often) tends? to|tends? to (?:generally|usually|typically|often))\b"))
(rule stacked-hedge
  :message "two hedges for one doubt; keep one"
  (hedged) @s)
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
(define (eased) (sentence :prose #"(?i)\byou (?:can |could |may |will |should |need to |just )?(?:simply|easily|trivially|effortlessly|just need to|just have to)\b|(?:^|\b(?:and|then) )(?:[Ss]imply|[Jj]ust) (?:run|add|use|set|call|create|open|install|copy|put|type|click|pass|write|change|replace|follow)\b"))
(rule ease-word
  :message "calling a step easy does not help a reader who is stuck; cut the word"
  (eased) @s)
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
