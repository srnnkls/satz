---
description: Wording that Gemini uses in documentation and other models rarely do. Off until enabled.
default: off
params:
  min-words: 300
  min-places: 2
  ensured-result: {max: 3}
  emphatic-word: {max: 4}
data:
  ensured: ["ensure", "ensures", "ensured", "ensuring"]
  emphatic: [strict, strictly, significant, significantly, massive, massively, completely, fully, highly, extremely, absolutely, critical, critically, crucial, vital, pivotal, essential]
  outlined: ["^this {document} {outlines}"]
  document: [document, guide, page, file, readme, section, report, plan, specification, roadmap]
  outlines: [outlines, details, summarizes, covers, serves as, provides an overview, provides a, provides detailed, provides comprehensive]
---

# Gemini

## ensured-result

"Ensure" and its forms, in a file where they are common. The word promises a
result and leaves out what brings it about. Say what the code or the reader
does: "validates the data" for "ensures that the data is validated".

```sq
(define (ensuring) (sentence :prose (phrase "ensured")))
(rule ensured-result
  :message "\"ensure\" promises a result, a habit in this file ({@r.1} per 1,000 words); say what brings it about"
  :at @m
  (file :prosewords (>= $min-words) :prosewords ?words
    (sentence :prose (phrase "ensured") @m)) @f
  (group @m @f ?words
    (rate [(ensuring)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
The hook ensures that the data is validated.
```

### Passes

```md min-words=0 min-places=1 max=0
The hook validates the data.
```

## emphatic-word

Words of the `emphatic` table, such as "strictly", "significantly" and
"massive", in a file where they are common. They raise the tone and add no
fact. Cut them, or give the number or the rule behind them.

```sq
(define (emphasized) (sentence :prose (phrase "emphatic")))
(rule emphatic-word
  :message "the word adds weight and no fact, a habit in this file ({@r.1} per 1,000 words); cut it, or give the number or the rule behind it"
  :at @m
  (file :prosewords (>= $min-words) :prosewords ?words
    (sentence :prose (phrase "emphatic") @m)) @f
  (group @m @f ?words
    (rate [(emphasized)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
The cache significantly lowers the load.
```

### Passes

```md min-words=0 min-places=1 max=0
The cache lowers the load by 40%.
```

## outlined-document

A sentence that announces the document: "This document outlines", "This guide
provides". The title says that already, so open with the first thing the reader
needs to know.

```sq
(rule outlined-document
  :message "the sentence announces the document; open with what the reader needs first"
  :at @m
  (sentence :prose (phrase "outlined") @m))
```

### Matches

```md
This document outlines the API endpoints of the server.
```

```md
This guide provides a detailed look at the cache.
```

### Passes

```md
The server has four API endpoints.
```
