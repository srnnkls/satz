# writes crates/satz/std/ai-text.md from the fitted list. usage: write_module.py <fit pickle> <size> <module path>
import pickle,sys
v,W=pickle.load(open(sys.argv[1],"rb"))[int(sys.argv[2])]
key=lambda w:f'"{w}"' if w in("no","yes","on","off","true","false","null","y","n") else w
t=", ".join(f"{key(w)}: {x:g}" for w,x in sorted(zip(v,W),key=lambda r:(-r[1],r[0])))
F="```"
open(sys.argv[3],"w").write(f'''---
description: A learned score for wording that reads like AI text. Off until enabled.
default: off
params:
  min-words: 300
  ai-wording: {{max: 20}}
data:
  weights: {{{t}}}
---

# AI text

One rule that scores a whole file's wording. No word in it is a tell: each
shifts the score a little, and human writing holds plenty of words from both
ends of the list. A finding is evidence that a file reads like AI text; it
does not prove who wrote it.

## ai-wording

A file whose words, taken together, are the ones language models favor. Every
sentence that holds a word or phrase of the `weights` table adds that entry's
weight, positive where models use it more and negative where people do. The
score is the sum per 1,000 prose words, and the rule reports a file of at
least `min-words` prose words that scores above `max`. The message names the
words the file holds that weigh 3 or more.

The weights are a logistic regression over 10,858 human texts and as many
rewrites of them by Claude models, limited to words that lean the same way
in at least ten of the eleven genres. Set your own under
`[lint.config.ai-wording.weights]`.

{F}sq
(rule ai-wording
  :message "the wording scores {{@score.1}}, above {{$max}}, and reads like AI text: {{@words}}"
  :at @f
  (row :table "weights" :key ?w :value ?h @h)
  (file :prosewords (>= $min-words) (sentence :prose (word ?w))) @f
  (row :table "weights" :key ?w @named :value (>= 3))?
  (group @f
    (sum @h @sum)
    (sum :prosewords @f @n)
    (let @score (* 1000 (/ @sum @n)) (> $max))
    (join @named "{{@named}}" ", " @words)))
{F}

### Matches

{F}md min-words=0
Afterward the crew kept the whole plan, though the harder part sits somewhere else.
{F}

{F}md min-words=0 weights.gizmo=5
Our gizmo spins.
{F}

### Passes

{F}md min-words=0
However, there are various reasons to deal with it, or not.
{F}

{F}md min-words=0
Of course the harder part is "roughly" what we have, and `afterward` is code.
{F}

{F}md
Afterward the crew kept the whole plan, though the harder part sits somewhere else.
{F}
''')
print(len(v))
