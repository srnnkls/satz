---
description: Phrases that leave a reader asking what is meant, as a learned model marks them. Off until enabled; needs [lint.opacity].
default: off
params:
  opaque-phrase: {min-score: 0.5}
---

# Opacity

One rule that reads the marks of the `[lint.opacity]` model. Enabling it
without that model is a config error. It carries no Markdown examples, since
`satz lint test` runs without a model.

## opaque-phrase

A phrase a reader would ask about, because nothing in the file up to there says
what is meant: "the seam scan", "a calm reading surface", "toy-consistency
defaults". The writer knew what it stood for and left that out. Say what it is,
or name the thing itself.

The model has read documents in which readers marked such phrases. It knows no
list of words, so it also reports phrases nobody has written before. `min-score`
is how sure it must be, from 0.5 to 1.

```sq
(rule opaque-phrase
  :message "a reader may not know what \"{?phrase}\" means here; say what it is, or name the thing itself"
  :at @o
  (opaque :prose ?phrase :score (>= $min-score)) @o)
```
