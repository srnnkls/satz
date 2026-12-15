---
description: Typesetting conventions of American English after The Chicago Manual of Style. Off until enabled.
default: off
data:
  caps-words: [ALL, ALWAYS, ANY, CAREFUL, CRITICAL, DEFINITELY, DO, "DON'T", EVER, EVERY, EVERYTHING, IMPORTANT, NEVER, NO, NONE, NOTHING, ONLY, REALLY, STOP, VERY]
---

# Typeset

Conventions of setting text, after *The Chicago Manual of Style* (17th and
18th editions), cross-checked against Bringhurst's *The Elements of
Typographic Style*, Tschichold's *Penguin Composition Rules* and Butterick's
*Practical Typography*. Each rule rests on a convention, not on how often
writers break it, so each flags every instance. Bold has no place in running
text: emphasis comes from phrasing, with italics as an occasional adjunct.

The rules read prose trees, so code spans and code blocks are left out.

## bold-emphasis

Bold in running text: in a sentence or a table's body. Headings and header
rows keep theirs.

```sq
(rule bold-emphasis
  :message "bold in running text; emphasize through phrasing, or italics now and then"
  (paragraph (strong :lead "false") @b))

(rule bold-emphasis
  :message "bold in running text; emphasize through phrasing, or italics now and then"
  (row :header "false" (strong) @b))
```

### Matches

```md
The cache is **fast** and small.
```

### Passes

```md
The cache is *fast* and small.
```

## bold-run-in-head

A paragraph or list item that opens with a bold label. Set a run-in head in
italics, `*Label.*`, or fold it into the sentence.

```sq
(rule bold-run-in-head
  :message "a bold run-in head; set it in italics or fold it into the sentence"
  (paragraph (strong :lead "true") @b))
```

### Matches

```md
- **Recaps.** A closing summary repeats the answer.
```

### Passes

```md
- *Recaps.* A closing summary repeats the answer.
```

## stacked-emphasis

Bold and italics on one span.

```sq
(rule stacked-emphasis
  :message "bold and italics together; keep one"
  [(strong (emphasis)) (emphasis (strong))] @s)
```

### Matches

```md
This is ***very*** fast.
```

### Passes

```md
This is *very* fast.
```

## long-emphasis

Emphasis over a sentence of four or more words, or across sentences.

```sq
(rule long-emphasis
  :message "emphasis over a whole sentence; emphasize a word or two"
  (sentence :prosewords ?n :prosewords (>= 4) [(emphasis :prosewords (>= ?n)) (strong :prosewords (>= ?n))] @e))

(rule long-emphasis
  :message "emphasis over a whole sentence; emphasize a word or two"
  (paragraph > [(emphasis) (strong)] @e))
```

### Matches

```md
*Never run the migration twice in production.*
```

### Passes

```md
Never run the migration *twice* in production.
```

## caps-emphasis

A word in capitals for emphasis, from the `caps-words` table. RFC 2119
keywords such as MUST and SHOULD are not in it.

```sq
(rule caps-emphasis
  :message "\"{?w}\" in capitals for emphasis; use italics"
  :at @m
  (file (paragraph :prose /\b(?<w>[A-Z][A-Z']*[A-Z])\b/ @m) @p) @f
  (row :table "caps-words" :value ?w))
```

### Matches

```md
NEVER run the migration twice.
```

### Passes

```md
The client MUST NOT retry a failed HTTP request.
```

## range-hyphen

A hyphen in a range of numbers: `10-20`, `2-9x`, `68-77%`. ISO dates and
numbers of three parts, such as versions, are left out.

```sq
(rule range-hyphen
  :message "a hyphen in a range; use an en dash: 10–20"
  :at @m
  (paragraph :prose /(?:^|[^\w.\-])\d+(?:\.\d+)?-\d+(?:\.\d+)?(?:x|%)?(?:$|[^\w.\-])/ @m))
```

### Matches

```md
Rates rose 2-9x between 2019-2021.
```

### Passes

```md
Rates rose 2–9x on 2021-12-31 in version 1-2-3 on x86-64.
```

## dash-substitute

A spaced hyphen or a double hyphen between words, standing in for a dash.

```sq
(rule dash-substitute
  :message "a hyphen standing in for a dash; use a closed em dash"
  :at @m
  (paragraph :prose /\w(?: - | ?-- ?)\w/ @m))
```

### Matches

```md
The cache -- small and fast -- holds keys.
```

### Passes

```md
The cache—small and fast—holds keys.
```

## spaced-em-dash

An em dash with a space on either side; American style closes it up.

```sq
(rule spaced-em-dash
  :message "a spaced em dash; close it up"
  :at @m
  (paragraph :prose /\s—|—\s/ @m))
```

### Matches

```md
The cache — small and fast — holds keys.
```

### Passes

```md
The cache—small and fast—holds keys.
```

## heading-period

A heading that ends in a period.

```sq
(rule heading-period
  :message "a heading ends in a period; drop it"
  (heading :prose /[^.]\.$/) @h)
```

### Matches

```md
## Install the tools.
```

### Passes

```md
## Install the tools
```

## stacked-marks

A question mark and an exclamation mark together, or either doubled.

```sq
(rule stacked-marks
  :message "stacked marks; use one"
  :at @m
  (paragraph :prose /[?!]{2,}/ @m))
```

### Matches

```md
It worked?!
```

### Passes

```md
It worked?
```

## ellipsis

Three periods typed for an ellipsis.

```sq
(rule ellipsis
  :message "three periods for an ellipsis; use …"
  :at @m
  (paragraph :prose /(?:^|[^.])\.\.\.(?:[^.]|$)/ @m))
```

### Matches

```md
Wait... it works.
```

### Passes

```md
Wait… it works.
```
