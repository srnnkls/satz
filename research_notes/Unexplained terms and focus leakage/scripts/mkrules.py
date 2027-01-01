import os,re
S=os.environ["WORK"]+"/"; p=os.environ["REPO"]+"/crates/satz/std/terms.md"; t=open(S+"vend/terms.before.md").read(); al=open(S+"vend/alone.txt").read().rstrip("\n"); nal=al.count(",")+1
def row(n): return re.search(rf"(?m)^  {n}: .*\n",t)[0]
ab=", ".join(w for w in re.search(r"(?m)^  abstract: \[(.*)\]$",t)[1].split(", ") if w!="pass"); E=" (?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|never|also|still|already|itself|if|when|because|before|after|while|once|unless|until|and|or|to|in|on|at|with|by|from|for|that|which)\\b"
RX=r'#"(?:^|[^(\w])(?:[Tt]he|[Aa]n?|[Ii]ts|[Oo]ur|[Yy]our|[Ee]ach|[Ee]very|[Tt]his) (?:[a-z]+(?:-[a-z]+)* )?(?<term>(?<word>[a-z]+(?:-[a-z]+)*) (?<noun>[a-z]+))(?:[.,;:!?)]|$|'+E+')"'
ux=t[t.index("## unexplained-term\n"):t.index("## padding-noun\n")]; sq=re.search(r"```sq\n(.*?)```",ux,re.S)[1]
rx=re.search(r'(      :prose #".*?"\n)',sq)[1]
rx=rx.replace("(?<term>[a-z]+(?:-[a-z]+)* (?<noun>","(?<term>(?<word>[a-z]+(?:-[a-z]+)*) (?<noun>")
new="""(rule unexplained-term
  :message "the file does not explain \\"the {?term}\\"; say what it is, or name the thing itself"
  :at @s
  (row :table "abstract" :value ?noun)
  (file :prosewords (>= $min-words)
    (sentence :node ?s :words (> 5) :prose (phrase "abstract")
"""+rx+"""      :prose (new ?term "established") :prose (new ?noun) :prose (not (phrase "settled"))) @s)
  (not (row :table "alone" :value ?word))
  (not (sentence :node ?s (link :prose (word ?term)))))
"""
ux=ux.replace(sq,new)
ux=ux.replace("headings, tables and code included.\n","headings, tables and code included. Where X can stand alone, as in \"the claim\nledger\", padding-noun reports the term instead.\n")
ux=ux.replace("Calls with a subscription do not use the paid ledger and need no estimate.","Calls with a subscription do not use the offline ledger and need no estimate.")
head=t[:t.index("  # Nouns that models make")].replace("  min-words: 300\n","  min-words: 300\n  coined-terms: {max: 1, min-places: 2}\n"); intro=t[t.index("# Terms\n"):t.index("## unexplained-term\n")]
fm=head+f'''  # Nouns that models make terms with and people rarely do.
  abstract: [{ab}, posture, stories, story, surface, surfaces]
  # A sentence with one of these explains the term or uses plain words.
{row("settled").replace(', "claims to", "claims that"','')}{row("be")}{row("article")}{row("plain").replace("plain: [","plain: [and, any, by, each, every, for, from, in, more, most, no, not, of, on, or, overall, such, to, with, ")}  # The nouns as verbs.
  verbal: ["the * surfaces", "claims to", "claims that"]
  # Terms that ten or more Stack Exchange posts up to 2021 use after an article.
{row("established")}  # Words that stand alone after an article in these posts more often than before
  # another noun.
{al}
---

'''
pad='''## padding-noun

An abstract noun after a word that does without it: "the endpoint surface" for
"the endpoints", "the timeout budget" for "the timeout". The reader looks for a
second thing and there is none. The rule reports the first use of each such pair.

Whether the noun can go depends on the word before it. In the histories of 40
documentation projects, editors cut a noun more often after a word that stands
alone in other texts, and added one more often after a word that does not. The
`alone` table holds the words that stand alone. Terms in `established`, such as
"the attack surface", pass.

Without the noun the sentence can lose something: a wake budget is not a wake. Then
say what the noun stands for.

```sq
(define (coined ?term ?word ?noun)
  (sentence :words (> 5) :prose (phrase "abstract")
    :prose '''+RX+'''
    :prose (new ?term "established") :prose (not (phrase "verbal"))))
(rule padding-noun
  :message "\\"{?noun}\\" may add nothing to \\"{?term}\\"; try \\"the {?word}\\" or its plural, or say what you mean by \\"{?noun}\\""
  :at @s
  (file :path ?path :prosewords (>= $min-words) (coined ?term ?word ?noun) @s)
  (row :table "abstract" :value ?noun)
  (row :table "alone" :value ?word)
  (not (row :table "plain" :value ?word))
  (not (file :path ?path (link :prose (word ?term)))))
```

### Matches

```md min-words=0
These two documents describe how login works and the endpoint surface.
```

```md min-words=0
A pull request never changes a risk tier, a merge rule or the owner list.
```

```md min-words=0
The mismatch is between the timeout budget and the work given to one worker.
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
Names that change at the prompt leak without a designed surface.
```

```md min-words=0
The color of the bottom layer shows through in both of the drawings.
```

## coined-terms

Two or more terms that no one else uses, at a rate of more than `max` per 1,000
words. One such term is easy to live with. In number they make a language of their
own, which the reader has to learn before the text says anything. The finding
lists the terms, whether the file explains them or not.

```sq
(rule coined-terms
  :message "only this file uses {@terms}; name the things themselves, or keep the few terms you need and say what each one is"
  :at @f
  (file :path ?path :prosewords (>= $min-words) :prosewords ?words (coined ?term ?word ?noun) @s) @f
  (row :table "abstract" :value ?noun)
  (not (row :table "plain" :value ?word))
  (not (file :path ?path (link :prose (word ?term))))
  (group @f ?words
    (count @s @n (>= $min-places))
    (let @rate (/ (* @n 1000) ?words) (> $max))
    (join ?term "\\"the {?term}\\"" ", " @terms)))
```

### Matches

```md min-words=0
A failed call goes through the refund path and writes to the credit ledger as well.
The nightly job then closes the strict gate before anyone looks at it.
```

### Passes

```md min-words=0
A failed call is refunded and the credit is booked again on the same day.
The nightly job then stops every release before anyone looks at it.
```

```md min-words=0
Each open port adds to the attack surface of the server in the same way.
The happy path of the login is tested on every commit to the main branch.
```

```md min-words=0
A failed call goes through the refund path and the customer gets the money back.
```
'''
open(p,"w").write(fm+intro.replace("Each was used in ten posts or more. \"The happy path\" and \"the attack surface\" are in it\nand pass.","Each was used in ten posts or more, as \"the happy path\" and \"the attack surface\" were.\nThese pass.")+ux+pad); print(nal,"words")
