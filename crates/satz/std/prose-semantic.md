---
description: LLM prose patterns judged by meaning under the semantic model. Off until enabled; needs [lint.semantic].
default: off
params:
  min-words: 12
  exemplar-echo: {threshold: 0.8}
  recap-echo: {threshold: 0.85}
data:
  exemplars:
    - LLM speech tics are measurable, mostly created by post-training on human preferences, and increasingly studied as linguistic phenomena rather than detection features.
    - The result matters, overuse is genre-dependent.
    - It places the cause in preference data and objectives, not in post-training as such.
    - This is leakage across training contexts, not within a prompt.
    - The leak moved into the trace rather than disappearing.
    - Post-training can cause it, not just amplify it.
    - They are a model-made idiom, not a borrowed one.
    - The test for any of these is deletion.
    - Vocabulary tics move; structure tics stay.
    - The aim is to calibrate rates to the human baseline, not to ban the forms.
    - It is the most direct cause of low signal-to-noise.
    - A feedback loop is forming.
---

# Prose semantics

Rules that compare text by meaning under the `[lint.semantic]` model, for
patterns no regexp pins down. Enabling them without `[lint.semantic]` is a
config error. They carry no Markdown examples, since `satz lint test` runs
without a model.

## exemplar-echo

A sentence close in meaning to an `exemplars` sentence, seeded with the
originals the field guide's self-check revised.

```sq
(rule exemplar-echo
  :message "sentence is {@score.percent} similar to the exemplar \"{?e}\""
  :at @s :score @score :method cosine
  (row :table "exemplars" :value ?e)
  (sentence :prose (similar ?e $threshold @score)) @s)
```

## recap-echo

A section's closing paragraph close in meaning to an earlier paragraph of
the same section.

```sq
(rule recap-echo
  :message "closing paragraph is {@score.percent} similar to {@earlier}"
  :at @last :related @earlier :score @score :method cosine
  (section
    > (paragraph :prose ?t :prosewords (>= $min-words)) @earlier
    > (paragraph :prose (similar ?t $threshold @score)) @last .))
```
