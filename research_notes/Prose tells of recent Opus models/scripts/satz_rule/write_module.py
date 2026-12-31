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
  slop: {{max: 40, marks: 10, min-words: 300}}
data:
  weights: {{{t}}}
---

# AI text

Two rules on whole files. `ai-wording` scores the wording. No word in it is a
tell: each shifts the score a little, and human writing holds plenty of words
from both ends of the list. A finding is evidence that a file reads like AI
text; it does not prove who wrote it. `slop` adds the question the score leaves
open, whether the text needs editing. Enable one of the two; the rules of
std/clarity then name the places.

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

## slop

A file that reads like AI text and needs editing: its wording scores above
`max`, and it holds at least `marks` marks per 1,000 prose words. Each mark is
a passage that readers call slop more often than its neighbors, and each has a
rule in std/clarity that names one edit:

- statements joined by a colon or a dash
- two negations in one sentence
- ", not Y"
- a remark that vouches for the next claim
- a long insertion
- a sentence of more than 40 words
- a paragraph of more than 150 words

Every mark counts one. Weights fitted to the readers' choices did no better.
Ten marks per 1,000 words is more than 95 of 100 human documents have.

Of two essays, readers preferred the one with fewer marks in 92% of the pairs
held back for the test. The wording score is only a gate. It says little about
which words to change, so edit what the marks name and look at the score
afterwards.

{F}sq
(import std/clarity)
(rule slop
  :message "reads like AI text (wording {{@score.1}}, above {{$max}}) and has {{@marks.1}} marked passages per 1,000 words, above {{$marks}} (colons {{@colons.1}}, dashes {{@dashes.1}}, negations {{@negations.1}}, denials {{@denials.1}}, announcements {{@claims.1}}, insertions {{@insertions.1}}, long sentences {{@sentences.1}}, long paragraphs {{@paragraphs.1}}); std/clarity names the places"
  :at @f
  (row :table "weights" :key ?w) @row
  (file :prosewords (>= $min-words) (sentence :prose (word ?w))) @f
  (group @f
    (sum :value @row @score (> $max))
    (rate [(coloned)] @f @colons)
    (rate [(dashed)] @f @dashes)
    (rate [(negated)] @f @negations)
    (rate [(denied)] @f @denials)
    (rate [(announced)] @f @claims)
    (rate [(interrupted)] @f @insertions)
    (rate [(sentence :prosewords (> 40))] @f @sentences)
    (rate [(paragraph :prosewords (> 150))] @f @paragraphs)
    (let @marks (+ @colons @dashes @negations @denials @claims @insertions @sentences @paragraphs) (>= $marks))))
{F}

### Matches

{F}md min-words=0
Afterward the crew kept the whole plan. The harder part sits elsewhere, and nobody
was honest about it: the crew agreed to keep the plan.
{F}

### Passes

{F}md min-words=0
Afterward the crew kept the whole plan. The harder part sits elsewhere, and nobody
was honest about it.
{F}

{F}md min-words=0
The writer drops the oldest entry: the cache holds one entry per key, and no more.
{F}
''')
print(len(v))
