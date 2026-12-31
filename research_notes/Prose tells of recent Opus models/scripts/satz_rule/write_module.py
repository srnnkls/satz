# writes crates/satz/std/ai-text.md from the fitted list. usage: write_module.py <(words, weights) pickle> <module path>
import pickle,sys
v,W=pickle.load(open(sys.argv[1],"rb"))
key=lambda w:f'"{w}"' if w in("no","yes","on","off","true","false","null","y","n") else w
t=", ".join(f"{key(w)}: {x:g}" for w,x in sorted(zip(v,W),key=lambda r:(-r[1],r[0])))
F="```"
open(sys.argv[2],"w").write(f'''---
description: A learned score for wording that reads like AI text. Off until enabled.
default: off
params:
  min-words: 100
  ai-wording: {{max: 40}}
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
word or phrase of the `weights` table that the file's prose holds adds its
weight once, however often it occurs: positive where models use it more and
negative where people do. The rule reports a file of at least `min-words`
prose words whose sum is above `max`. The message names the words the file
holds that weigh 4 or more, except words of one to three letters.

At the default `max` of 40, about 1 in 1,200 older human texts is reported. Set
it to 65 or 70 where a false alarm costs more than a miss, as in a check that
blocks a merge.

The weights are a logistic regression over texts by people and by several
vendors' models in eleven genres, over documents from public repositories and
over human texts from before ChatGPT. Set your own under `[lint.config.ai-wording.weights]`.

{F}sq
(rule ai-wording
  :message "the wording scores {{@score.1}}, above {{$max}}, and reads like AI text: {{@words}}"
  :at @f
  (row :table "weights" :key ?w) @row
  (file :prosewords (>= $min-words) (sentence :prose (word ?w))) @f
  (row :table "weights" :key ?w @named :key /.{{4}}/ :value (>= 4))?
  (group @f
    (sum :value @row @score (> $max))
    (join @named "{{@named}}" ", " @words)))
{F}

### Matches

{F}md min-words=0
Afterward the crew kept the whole plan. The harder part sits elsewhere, and nobody
was honest about it.
{F}

{F}md min-words=0 weights.gizmo=45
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
Afterward the crew kept the whole plan. The harder part sits elsewhere, and nobody
was honest about it.
{F}
''')
print(len(v))
