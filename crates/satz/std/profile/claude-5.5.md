---
description: The habits of Claude 5.5 in documentation, which Opus 5.5 and 5.6, Sonnet 5.5, Haiku 5.5 and Fable 5.2 share.
lint:
  enable:
    # std/clarity
    - absolute-word
    - bracketed-remark
    - denied-alternative
    - interrupted-sentence
    - joined-colon
    - joined-semicolon
    - packed-item
    - packed-sentence
    - stacked-negation
    - stock-image
    # std/grammar
    - absent-subject
    - acting-thing
    - joined-and
    - missing-that
    - needless-own
    - trailing-so
    - unchanged-state
    - unmet-noun
    # std/prose
    - abstract-verb
    # std/terms
    - padding-noun
    # std/document
    - bare-section
    - split-heading
    # std/typeset
    - bold-run-in-head
    - long-emphasis
---

# Claude 5.5

These models have dropped the dash, remarks such as "the honest answer", and
"is what" in place of a plain verb. New is the habit of things that keep, leave
or belong, which `abstract-verb` reports.
