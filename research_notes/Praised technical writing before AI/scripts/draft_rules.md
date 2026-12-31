---
description: draft
params:
  min-words: 300
  bare-section: {max: 20}
  split-heading: {max: 20}
  long-heading: {max: 8}
  semicolon-habit: {max: 8}
  absolute-habit: {max: 10}
  bracket-habit: {max: 15}
  no-example: {long: 800}
data:
  examples: ["for example", "for instance", "e.g.", "such as", "suppose", "imagine", "say you", "let's say", "consider", "example", "examples"]
  before: ["before you", "make sure", "be sure to", "first"]
---

## bare-section
```sq
(rule bare-section
  :message "{@b} of {@n} sections open on a list, table or code; say first what it holds"
  :at @h
  (file :prosewords (>= $min-words) (section > (heading :prose (not #"(?i)^(?:see also|references?|links|resources|further reading|related|contents|table of contents|license|contributors|requirements|prerequisites|synopsis|usage|examples?|installation|options|parameters|arguments|returns?|properties|changelog|authors?|credits|thanks|todo)\b") :node ?n) @h . [(list :ordered false) (table) (code :inline false)])) @f
  (group @f ?n (count (heading) @n (>= 4)) (count (section > (heading :prose (not #"(?i)^(?:see also|references?|links|resources|further reading|related|contents|table of contents|license|contributors|requirements|prerequisites|synopsis|usage|examples?|installation|options|parameters|arguments|returns?|properties|changelog|authors?|credits|thanks|todo)\b") ) . [(list :ordered false) (table) (code :inline false)]) @b) (let @r (* 100 (/ @b @n)) (> $max))))
```

## split-heading
```sq
(rule split-heading
  :message "{@b} of {@n} headings carry a second part after a dash or colon"
  :at @h
  (file :prosewords (>= $min-words) (heading :prose #"\S.*(?: [—–-] |: )\S" :prose (not #"^(?i:step|part|chapter|appendix|phase|figure|table|example|option|rule|\W*\d[\d.]*)\b[^:—–-]{0,12}[:—–-]") :node ?n) @h) @f
  (group @f ?n (count (heading) @n (>= 4)) (count (heading :prose #"\S.*(?: [—–-] |: )\S" :prose (not #"^(?i:step|part|chapter|appendix|phase|figure|table|example|option|rule|\W*\d[\d.]*)\b[^:—–-]{0,12}[:—–-]")) @b) (let @r (* 100 (/ @b @n)) (> $max))))
```

## long-heading
```sq
(rule long-heading
  :message "a heading of {@h.prosewords} words"
  (heading :prosewords (> $max)) @h)
```

## stacked-heading
```sq
(rule stacked-heading
  :message "a heading follows a heading"
  (section :level (>= 2) > (heading) @h . (section)))
```

## single-step
```sq
(rule single-step
  :message "a numbered list with one item"
  (section > (list :ordered true . (item) .) @l))
```

## dangling-colon
```sq
(rule dangling-colon
  :message "the text ends in a colon and nothing follows"
  (section > (paragraph :text #":\**\s*$" :prose #"\S+ \S+ \S+.*:$") @p .))
```

## step-in-note
```sq
(rule step-in-note
  :message "an instruction in a note"
  (quote :text #"^\[!(?:NOTE|TIP|INFO)\][>\s]*(?:Run|Add|Set|Install|Create|Open|Copy|Delete|Remove|Change|Edit|Restart|Replace|Update|Execute|Enable|Disable|Make sure|Ensure)\b") @q)
```

## no-example
```sq
(rule no-example
  :message "{@f.prosewords} words without an example"
  (file :path ?p :prosewords (>= $long)) @f
  (not (file :path ?p (sentence :prose (phrase "examples")))))
```

## semicolon-habit
```sq
(rule semicolon-habit
  :message "{@r.1}% of the sentences join clauses with a semicolon"
  :at @s
  (file :prosewords (>= $min-words) (sentence :prose #";" :node ?n) @s) @f
  (group @f ?n (count (sentence) @n) (count (sentence :prose #";") @b) (let @r (* 100 (/ @b @n)) (> $max))))
```

## absolute-habit
```sq
(rule absolute-habit
  :message "{@r.1}% of the sentences say exactly, only or every"
  :at @s
  (file :prosewords (>= $min-words) (sentence :prose #"(?i)\b(?:exactly|only|every)\b" :node ?n) @s) @f
  (group @f ?n (count (sentence) @n) (count (sentence :prose #"(?i)\b(?:exactly|only|every)\b") @b) (let @r (* 100 (/ @b @n)) (> $max))))
```

## invented-domain
```sq
(rule invented-domain
  :message "a made-up domain that someone may own; use example.com"
  (code :text #"(?i)\b(?:my|your|foo|bar|acme|some|test)-?(?:site|domain|company|server|host|app|org|corp|website|api|service|registry)?\.(?:com|net|org|io|dev)\b") @c)
```

## bracket-habit
```sq
(rule bracket-habit
  :message "{@r.1}% of the sentences carry a remark in brackets"
  :at @s
  (file :prosewords (>= $min-words) (sentence :prose #"\([^()]*\p{L}[^()]*\s[^()]*\)" :node ?n) @s) @f
  (group @f ?n (count (sentence) @n) (count (sentence :prose #"\([^()]*\p{L}[^()]*\s[^()]*\)") @b) (let @r (* 100 (/ @b @n)) (> $max))))
```
