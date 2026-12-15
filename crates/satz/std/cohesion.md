---
description: Prose whose sentences do not connect, measured per file, whoever wrote it. Off until enabled.
default: off
params:
  min-words: 300
  disjoint-sentences: {max: 0.84}
  weak-carry: {min: 0.03}
  term-drift: {max: 15}
  word-variety: {max: 0.87, window: 50}
---

# Cohesion

Readers follow prose by what each sentence carries over from the one before:
a repeated term, a referent, a shared word. These rules measure that carry
and the distance a term travels before it returns, over files of at least
`min-words` prose words. Each threshold is the loosest 96.5th percentile, or
3.5th for `weak-carry`, of six sources of pre-2022 human documents.

## disjoint-sentences

The share of sentences that share no content word with the sentence before
them.

```sq
(rule disjoint-sentences
  :message "{@f.path}: {@share.percent} of sentences share no content word with the one before; at most {$max}"
  :at @f
  (file :prosewords (>= $min-words)) @f
  (group @f
    (count (sentence :carry (<= 0)) @disjoint)
    (count (sentence :carry (>= 0)) @carried)
    (let @share (/ @disjoint @carried) (> $max))))
```

### Matches

```md min-words=0 max=0
The cache holds keys. Rain fell on Tuesday.
```

### Passes

```md min-words=0 max=0
The cache holds keys. The keys expire hourly.
```

## weak-carry

The mean share of a sentence's content words that the sentence before it
holds.

```sq
(rule weak-carry
  :message "{@f.path} carries {@mean.percent} of each sentence's content words over from the one before; at least {$min}"
  :at @f
  (file :prosewords (>= $min-words)) @f
  (group @f
    (sum :carry (sentence :carry (>= 0)) @total)
    (count (sentence :carry (>= 0)) @carried)
    (let @mean (/ @total @carried) (< $min))))
```

### Matches

```md min-words=0 min=0.5
The cache holds keys. Rain fell on Tuesday.
```

### Passes

```md min-words=0 min=0.5
The cache holds keys. The cache holds keys.
```

## term-drift

The median number of sentences before a word of six or more letters returns.

```sq
(rule term-drift
  :message "{@f.path}: its longer words return after a median {@gap} sentences; at most {$max}"
  :at @f
  (file :prosewords (>= $min-words)
    (sentence :prose /(?i)\b(?<w>[a-z]{6,})\b/ :prose (gap ?w @d))) @f
  (group @f (median @d @gap (> $max))))
```

### Matches

```md min-words=0 max=1
Ledgers record payments. Rain fell. Ledgers close nightly.
```

### Passes

```md min-words=0 max=1
Ledgers record payments. Ledgers close nightly.
```

## word-variety

The moving-average type-token ratio over windows of `window` words: how many
distinct words each stretch uses. High variety names one thing several ways.

```sq
(define :variety (mattr :prose $window))

(rule word-variety
  :message "{@f.path} uses {@v.percent} distinct words per window of {$window}; at most {$max}"
  :at @f
  (file :prosewords (>= $min-words) :variety (> $max) @v) @f)
```

### Matches

```md min-words=0 max=0.9 window=5
The parser reads, scans and emits tokens.
```

### Passes

```md min-words=0 max=0.9 window=5
The parser reads the parser reads the parser.
```
