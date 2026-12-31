# satz lint over prose

`std/prose` over the field guide its rules come from, with thresholds set in `satz.toml`, so the cases hold whatever the module's calibrated defaults: at twice the 2019 rates of ACL papers (Zamaraeva et al. 2026), the two rules report the guide's recorded hits, each listed as a related location (AC-23).

```scrut
$ export HOME="$PWD/home" XDG_CONFIG_HOME="$PWD/config" XDG_CACHE_HOME="$PWD/cache"
```

```scrut
$ cp "$TESTDIR/fixtures/field-guide.md" guide.md && printf '[lint.config.rather-than]\nmax = 0.268\nmin-words = 300\n\n[lint.config.postposed-negation]\nmax = 0.098\nmin-words = 300\n' > satz.toml && satz lint guide.md --enable rather-than,postposed-negation
guide.md:1:1: warning [postposed-negation] guide.md has "Y, not X" 0.38 times per 1,000 words; at most 0.098
guide.md:1:1: warning [rather-than] guide.md says "rather than" or "instead of" 0.57 times per 1,000 words; at most 0.268
```

```scrut
$ satz lint guide.md --enable rather-than,postposed-negation --format json | grep '"line"' | tr -d ' ,' | paste -sd' ' -
"line":1 "line":222 "line":292 "line":1 "line":98 "line":132 "line":244
```

With `--values`, JSON findings carry the values their messages print: here the rate, the aggregate `@r`.

```scrut
$ satz lint guide.md --enable rather-than --format json --values | grep -A2 '"values"'
    "values": {
      "@r": 0.5666792595391009
    }
```

## Phrase tables

Rules of `std/clarity` read their phrases from tables, whose entries can hold slots. `[lint.data]` adds entries for every rule with the table, and `[lint.config.<rule>]` replaces a table for one rule.

```scrut
$ printf 'The sobering question stays open. Also, make no mistake, the hard answer is no.\n' > remarks.md && satz lint remarks.md --enable announced-claim | cut -d' ' -f1-3
remarks.md:1:58: warning [announced-claim]
```

```scrut
$ printf '[lint.data]\ngrade = ["sobering"]\n' > satz.toml && satz lint remarks.md --enable announced-claim | cut -d' ' -f1-3
remarks.md:1:1: warning [announced-claim]
remarks.md:1:58: warning [announced-claim]
```

```scrut
$ printf '[lint.config.announced-claim]\nremarks = ["make ... mistake"]\n' > satz.toml && satz lint remarks.md --enable announced-claim | cut -d' ' -f1-3
remarks.md:1:41: warning [announced-claim]
```

```scrut
$ printf '[lint.data]\ngrades = ["sobering"]\n' > satz.toml && satz lint remarks.md 2>&1; rm satz.toml
satz: no rule has a data table "grades"; did you mean grade?
```

## Typeset

`std/typeset` flags typesetting conventions on sight: bold in running text, a hyphen in a range, a spaced em dash.

```scrut
$ printf '# Notes\n\n**Note.** Rates rose 2-9x \xe2\x80\x94 and **twice**.\n' > typeset.md && satz lint typeset.md --enable std/typeset
typeset.md:3:1: warning [bold-run-in-head] a bold run-in head; set it in italics or fold it into the sentence
typeset.md:3:21: warning [range-hyphen] a hyphen in a range; use an en dash: 10–20
typeset.md:3:26: warning [spaced-em-dash] a spaced em dash; close it up
typeset.md:3:35: warning [bold-emphasis] bold in running text; emphasize through phrasing, or italics now and then
```

## AI text

`std/ai-text` scores a whole file's wording against a weighted table and names the listed words that weigh most. Words people use more pull the score down, and a file under `min-words` is left alone.

```scrut
$ printf '# Notes\n\nAfterward the crew kept the whole plan. The harder part sits elsewhere, and nobody was honest about it.\n' > ai.md && printf '# Notes\n\nHowever, there are various reasons to keep the plan, or not. Perhaps it was sound.\n' > human.md && printf '[lint.config.ai-wording]\nmin-words = 10\n' > satz.toml && satz lint ai.md human.md --enable ai-wording
ai.md:1:1: warning [ai-wording] the wording scores 54.2, above 40, and reads like AI text: nobody, and nobody, afterward, honest
```

```scrut
$ printf '' > satz.toml && satz lint ai.md --enable ai-wording
```

`slop` reports such a file only when it also holds marked passages, and `std/clarity` names the places. The same wording without them passes.

```scrut
$ printf '\nIt needs one person this week: the rest of the crew can wait until spring.\n' | cat ai.md - > marked.md && printf '[lint.config.slop]\nmin-words = 10\n[lint.config.joined-colon]\nmin-words = 10\n' > satz.toml && satz lint ai.md marked.md --enable slop,std/clarity --disable duplicate-content
marked.md:1:1: warning [slop] reads like AI text (wording 51.9, above 40) and has 29.4 marked passages per 1,000 words, above 10 (colons 29.4, dashes 0.0, negations 0.0, denials 0.0, announcements 0.0, insertions 0.0, long sentences 0.0, long paragraphs 0.0); std/clarity names the places
marked.md:5:1: warning [joined-colon] a colon joins two statements, 29.4 times per 1,000 words in this file; end the sentence there, or write how the two connect
```
