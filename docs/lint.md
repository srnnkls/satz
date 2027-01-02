# satz lint

`satz lint` checks Markdown and text files with rules written as
[sq](query.md) queries. Each row a rule's query matches becomes a finding.
The [std rules](rules.md) run by default, [modules](#modules) in the
project's and the user's lint directories add rules, and `satz.toml` tunes
them all and adds rules of its own.

Make a document with two problems:

```bash
mkdir -p docs
cat > docs/deploy.md <<'EOF'
# Deploy

Read the runbook first, then tag the release and push the tag to the remote.

## Usage

Run `make release`.

## Usage

Read the runbook first, then tag the release and push the tag to the remote.
EOF
```

```console
$ satz lint
docs/deploy.md:9:4: warning [duplicate-heading] heading repeated; first occurrence on line 5
docs/deploy.md:11:1: warning [duplicate-content] paragraph duplicates docs/deploy.md:3
```

Each finding prints `path:line:column: severity [rule] message`. Errors fail
the run; warnings fail it only under `--strict`:

```console
$ satz lint --strict || echo "exit $?"
docs/deploy.md:9:4: warning [duplicate-heading] heading repeated; first occurrence on line 5
docs/deploy.md:11:1: warning [duplicate-content] paragraph duplicates docs/deploy.md:3
exit 1
```

Exit status 0 is clean, 1 is findings that fail the run, and 2 is a usage or
config error, printed on stderr.

## What lint reads

`satz lint PATH...` reads the files and directories it names, and the current
directory without paths. It reads them as [`satz query`](query.md#files)
does: a directory yields the Markdown files below it, skipping hidden
entries, Git-ignored paths, `.git`, `node_modules` and `vendor`, while a file
named on the command line is always read, as plain text when no frontend
claims its extension. A file that cannot be read is left out with an
`omitted` line on stderr.

`-` reads stdin as one more file, shown under `--stdin-path` (default
`stdin.md`), whose extension picks its frontend; without other paths only
stdin is read. `-` twice, `-` with `--fix`, `--stdin-path` without `-`, and
a `--stdin-path` that names a file also read are usage errors:

```console
$ printf 'This matters.\n' | satz lint - --enable salience-flag --stdin-path reply.md
reply.md:1:1: warning [salience-flag] the sentence declares its importance; state the consequence instead
```

Rules that read [prose](query.md#prose) run over prose trees of the same
files, which `satz lint` parses when such a rule runs.

## Configuration

`satz.toml` in the current directory configures lint under `[lint]`;
`--config FILE` names another file, which must exist.

```bash
cat > satz.toml <<'EOF'
[lint]
disable = ["duplicate-content"]

[lint.config.duplicate-heading]
severity = "error"

[lint.config.outdated-reference.outdated]
runbook = "playbook"

[[lint.rules]]
id = "no-make"
query = '(code :inline true :matches /^make\b/) @c'
message = "Use the mise task, not {@c.text}."
EOF
```

```console
$ satz lint
docs/deploy.md:3:10: warning [outdated-reference] "runbook" is marked outdated; use "playbook"
docs/deploy.md:7:5: warning [no-make] Use the mise task, not make release.
docs/deploy.md:9:4: error [duplicate-heading] heading repeated; first occurrence on line 5
docs/deploy.md:11:10: warning [outdated-reference] "runbook" is marked outdated; use "playbook"
```

- `disable` turns rules off by id; `--disable a,b` adds to it, and repeats.
- `enable` turns on rules that are off by default, by rule id, by module or by
  folder of modules, and applies [profiles](#profiles); `--enable a,b` adds to
  it, and `disable` wins. See [Opt-in modules](#opt-in-modules).
- `[lint.config.<id>]` sets `severity` and overrides the rule's params and
  data tables. A scalar is a param, a table or an array is a data table. Each
  is checked against the rule's own: a number param takes a number, and a
  table keeps its shape.
- `[lint.data]` adds entries to data tables by name, in every rule that has
  the table; see [Dictionaries](#dictionaries).
- `[[lint.rules]]` declares a rule inline; see [Inline rules](#inline-rules).
- `disable_key` names the frontmatter key a file turns rules off with; see
  [Turning rules off](#turning-rules-off).
- `[lint.opacity]` names the model that marks opaque phrases; see
  [Opaque phrases](#opaque-phrases).
- `[lint.semantic]` enables the semantic rules; see
  [Similarity](#similarity).

An unknown key, rule, param or table is an error, and an unknown rule id
suggests the nearest one:

```console
$ satz lint --disable duplicate-headings
satz: no rule duplicate-headings; did you mean duplicate-heading?
```

### Dictionaries

Many rules look for the words of a data table, and `[lint.data]` adds words to
it. A list grows, and a row of a map joins the others or replaces the one with
the same key:

```toml
[lint.data]
remarks = ["make no mistake", "the {grade} takeaway"]
grade = ["sobering"]
wordy = { "with a view to" = "to" }
```

`remarks` and `grade` are tables of [`std/clarity`](rules.md#clarity). An entry
reaches every rule that reads the table, so both `announced-claim` and the
`slop` rule, which counts the same phrases, now find "the sobering takeaway".
Slots such as `{grade}` work in tables that a rule reads with
[`(phrase …)`](query.md#phrases); a rule's module says which those are.

To drop entries, replace the table for one rule:

```toml
[lint.config.announced-claim]
remarks = ["to be {candid},", "the {grade} {matter}"]
```

`[lint.data]` applies first, so the replacement holds only what it lists.

## Severity

A rule reports `warning` unless it says otherwise; `severity = "error"` under
`[lint.config.<id>]` or on an inline rule overrides it. Findings print
ordered by file, line, column, rule and message, each once.

## Turning rules off

A file turns rules off for itself under the key `satz.lint.disable` in its
frontmatter, as a rule id, a comma-separated string of ids, or a list. YAML
nesting works too: the key `satz: {lint: {disable: …}}` is the same key.

```bash
cat > docs/release.md <<'EOF'
---
satz.lint.disable: [duplicate-heading]
---

# Release

## Steps

## Steps
EOF
```

```console
$ satz lint docs/release.md
```

`duplicate-heading, outdated-reference` turns off both rules.
`[lint] disable_key = "lint.off"` reads another key instead.

## Inline rules

An inline rule in `satz.toml` takes:

| Key | Meaning |
|---|---|
| `id` | the rule id |
| `query` | a sq query; its captures locate the finding |
| `message` | the message, with placeholders as in [Rule keys](#rule-keys) |
| `severity` | `warning` (default) or `error` |
| `at` | the captures to locate at, as in `"@l @p"`; the first that matched wins, else the query's first capture |
| `related` | the captures of a related location, chosen the same way |
| `params` | `$param` values, as `{ min-words = 5 }` |
| `data` | data tables, as `{ banned = ["usage"] }` or a table of tables |

```bash
cat > satz.toml <<'EOF'
[[lint.rules]]
id = "short-section"
query = '(section :level 2 :words (< $min-words)) @s'
message = "{@s.title} has fewer than {$min-words} words"
params = { min-words = 5 }
EOF
```

```console
$ satz lint
docs/deploy.md:5:1: warning [short-section] Usage has fewer than 5 words
docs/deploy.md:9:4: warning [duplicate-heading] heading repeated; first occurrence on line 5
docs/deploy.md:11:1: warning [duplicate-content] paragraph duplicates docs/deploy.md:3
docs/release.md:7:1: warning [short-section] Steps has fewer than 5 words
docs/release.md:9:1: warning [short-section] Steps has fewer than 5 words
```

An inline rule holds one query; `(define …)` and `(import …)` belong to
modules. A query that does not read points into the rule's query:

```console
$ printf '[[lint.rules]]\nid = "bad"\nquery = "(headng) @h"\nmessage = "m"\n' > satz.toml
$ satz lint
satz: module "satz.toml", rule bad: unknown type "headng"
  (headng) @h
   ^
  did you mean heading?
```

## Modules

A module is a Markdown file of rules, the form satz's std rules take:

````md
---
data:
  banned: [usage]
---

## repeated-usage

A document keeps a single Usage section.

```sq
(import std/structure)

(rule repeated-usage
  :message "{@repeat.text} repeats; first on line {@first.line}"
  :at @repeat
  (repeated-heading @first @repeat ?text)
  (row :table banned :value ?text))
```

### Matches

```md
## Usage

## Usage
```

### Passes

```md
## Setup

## Setup
```
````

- The frontmatter sets `description`, `params` and `data` for every rule in
  the module, and `default: off` for an [opt-in module](#opt-in-modules). A
  param that is a table keyed by rule id sets that rule's params over the
  others, as `rather-than: {max: 0.268}`; a rule id that is also a param of
  every rule is an error. A `lint` key makes the module a
  [profile](#profiles). Any other key is an error, unless the program
  loading the module declares it.
- Each `## <rule-id>` section explains its rule in prose, defines it in a
  ```` ```sq ```` block, and tests it with ```` ```md ```` examples under
  `### Matches` and `### Passes`. A Matches example must make its rule
  report; a Passes example must not.
- An example overrides params and data in its fence info, as in
  ```` ```md min-words=3 ```` or ```` ```md outdated.legacy=current ````.
- The module name is its path relative to its layer, without `.md`, as in
  `team/headings`, under the layer's package name when it has one.
- Blocks fenced ```` ```tq ```` or ```` ```hq ````, the language's earlier
  names, read the same as ```` ```sq ```` blocks.

Modules come in layers, each a directory of modules. `satz lint` reads two
after satz's std modules, each when it exists:

- the user's, `$XDG_CONFIG_HOME/satz/lint`, else `~/.config/satz/lint`, on
  every platform;
- the project's, `.satz/lint` in the nearest directory above the current one
  that holds `.git`, else in the current directory.

A program embedding satz passes its own layers; see the crate documentation.
Rule ids and module names are unique across all layers, and nothing shadows
anything: to change a std rule, configure it, or disable it and compose a
replacement.

### Opt-in modules

A module with `default: off` in its frontmatter loads with the others, so
its rule ids are taken and `[lint.config.<id>]` and `disable` resolve them,
but its rules run only when `enable` names the module, the rule or a folder
the module is in: `team` turns on `team/headings` and `team/links`. An
unknown name is an error that suggests the nearest. Enabling a rule that
compares texts under the semantic model needs `[lint.semantic]`, and one that
reads opaque phrases needs `[lint.opacity]`. `satz lint test` runs the examples
of every module, opt-in ones included.

### Profiles

A profile is a module that sets up rules of other modules. Its frontmatter has
a `lint` key, which takes `enable`, `config` and `data` as in `satz.toml`:

```md
---
description: How we lint release notes.
lint:
  enable: [std/profile/claude-5.5, praise-word]
  config:
    joined-and: {max: 3}
  data:
    praise: [delightful]
---
```

Saved as `.satz/lint/profile/notes.md`, it applies with
`enable = ["profile/notes"]`. satz brings [profiles for
models](rules.md#profiles).

- A profile is off until `enable` names it. The name of its folder does not
  apply it.
- Your own `[lint]` settings win over a profile's, and a profile's win over those
  of the profiles it enables.
- Two profiles can be on together, and every rule that one of them enables runs.
  If they set a param, a table or a severity of one rule differently, set it
  yourself, or `satz lint` stops with an error.
- A profile can hold rules as well. They run when it is enabled.

### Forms

- `(rule id :key value ... pattern...)` defines a rule: a query whose rows
  become findings. One module may give an id several clauses, each with its
  own keys.
- `(define (name ?var @capture ...) pattern...)` names a pattern. Callers
  pass the variables and captures it binds; every other variable stays local
  to each use. A define that calls itself or is defined more than once is
  [recursive](query.md#defines-and-imports).
- `(define :name (measure argument...))` names a measure as a key, as
  `(define :variety (mattr :prose 50))`; see
  [Defined keys](query.md#defined-keys).
- `(import module)` brings in a module's defines, as `(import std/structure)`
  brings in `repeated-heading`. Names that would collide are an error. The
  module's data tables come along, unless the importing module has a table of
  that name.

Frontmatter `params` scalars become `$name` values. `data` maps and lists
become `row` nodes, outside any file, with `:table`, `:key` for a map or
`:index` for a list, and `:value`. `(row :table banned :value ?text)` above
joins each banned title with the headings that repeat it. `(phrase banned)`
tests prose against all entries at once; see [Phrases](query.md#phrases).

### Rule keys

| Key | Meaning |
|---|---|
| `:severity` | `warning` (default) or `error` |
| `:message` | text with `{@c}` (path:line), `{@c.line}`, `{@c.column}`, `{@c.text}`, `{@c.lines}`, `{@c.source}`, `{@c.KEY}`, a value capture `{@n}`, `{@n.percent}` or `{@n.3}`, `{?var}`, `{$param}`, an expression `{(+ ?l 1)}` and `{shared}` |
| `:at @a @b` | location: the first of these captures that matched; else the query's first capture. A value capture after a regexp or `(word …)` on `:prose` locates at its match |
| `:related @c ...` | related locations, chosen the same way: each match of such a value capture, each node a group collected, or else the capture's node |
| `:focus ?var` | moves a node location to the variable's first occurrence in the node's text, matched case-insensitively as `:contains` matches; a match location stays |
| `:score @capture` | fills `similarity` from a score capture |
| `:method name` | `jaccard`, `containment` or `cosine`; fills `method`, and a `:score` needs it |
| `:shared @a @b` | fills `shared_phrases` and `{shared}` with up to five shared phrases |

A `{?var}` counts as a use of the variable, and rows that print different
values stay separate findings. Placeholders take the filters and expressions
of [edit templates](query.md#edits), as in `{?t|lower}`, and a
[`join`](query.md#grouping) result prints as `{@n}`.

`source` is a built-in key, as `text`, `line`, `column` and `lines` are:
`{@c.source}` is the node's source as written, even on a node with an
attribute named `source`. A message that printed such an attribute as
`{@c.source}` reads it through a variable instead, as
`(directive :source ?s) @c` with `{?s}`.

### Fixes

A rule whose query ends in [edit forms](query.md#edits) fixes what it
finds. `satz lint --fix` reports the findings, then applies the edits of
every rule that found something and names each file it wrote on stderr.
It applies the edits of every row behind a finding, also of rows whose
findings print as one. As `satz query --write` does, it drops edits that
change nothing and writes no file when any of them changed on disk since it
was read:

````md
## shouting-heading

Headings are not written in capitals.

```sq
(rule shouting-heading :message "heading {@h.text} shouts"
  (heading :level ?l :text /^[A-Z ]+$/) @h
  (replace @h "{?l|times:#} {@h.text|capitalize}"))
```
````

### Grouped rules

A rule may end with a [`(group ...)`](query.md#grouping) clause, whose
filters take `$params`. This one flags files with more code blocks than
`max-code`:

````md
---
params:
  max-code: 1
---

## code-heavy

A file holds at most `max-code` code blocks.

```sq
(rule code-heavy
  :message "{@f.path} has {@n} code blocks; at most {$max-code}"
  :at @f
  (file (code :inline false)? @c) @f
  (group @f (count @c @n (> $max-code))))
```
````

Grouped rows feed `:at`, `:related`, `{@n}` and `{?var}` unchanged, and a
collected capture such as `@c` locates at its first node.

A grouped rule may fix too. This one fills a `:::toc` block with the level-2
sections after it:

```sq
(rule toc :message "table of contents"
  (file
    (directive :name "toc") @m
    (section :level 2 :title ?t :id ?id) @s)
  (group @m (join @s "- [{?t}](#{?id})" @toc))
  (replace @m ":::toc\n{@toc}\n:::"))
```

### Table rules

A rule can pair each `data` row with each document and keep the pairs that a
top-level [`(not ...)`](query.md#joins) misses. This one reports each axis a
Conventions table leaves out:

````md
---
data:
  axes: [Errors, Effects]
---

## missing-axis

A Conventions table has a row per axis.

```sq
(rule missing-axis
  :message "Conventions has no {?axis} row"
  :at @s
  (row :table axes :value ?axis)
  (file :path ?p (section :title "Conventions") @s)
  (not (file :path ?p (section :title "Conventions"
    (table (row (cell :column "Axis" :text ?axis)))))))
```
````

Over a file whose Conventions table holds only an Errors row and two code
blocks, the modules above report:

```text
notes/errors.md:1:1: warning [code-heavy] notes/errors.md has 2 code blocks; at most 1
notes/errors.md:1:1: warning [missing-axis] Conventions has no Effects row
```

## Similarity

`similar-content` and `semantic-content` compare each paragraph of at least
`min-words` words with the earliest earlier paragraph above a threshold.
`duplicate-content` reports exact copies, which the similarity rules leave
out. Both rules stay off until a threshold is set:

```toml
[lint.config.similar-content]
similarity = 0.3   # word-shingle Jaccard
containment = 0.9  # shared shingles over the shorter paragraph

[lint.semantic]
enabled = true
model_path = "/path/to/potion-base-2M"

[lint.config.semantic-content]
threshold = 0.5    # cosine; calibrate against accepted and rejected pairs
```

`model_path` names a local [Model2Vec](https://github.com/MinishLab/model2vec)
directory holding `config.json`, `tokenizer.json` and `model.safetensors`.
`$VAR` and `${VAR}` expand first, an unset variable to nothing, then a
leading `~/` to the home directory, and a relative path resolves against the
directory of the config file. satz downloads no models. Enabling the semantic
rules without a `model_path`, or with one that names no directory, is a
config error, and a model that fails to load is an error naming it.
`satz query --model DIR` names the model for `(similar …)`, else it reads the
same `model_path`.

`semantic-content` reports only what `similar-content` misses: where
`similar-content` reports a paragraph under its own config, the
`semantic-content` finding at that paragraph is left out. More generally,
within one module a finding scored by cosine is left out where a finding
scored by `jaccard` or `containment` points at the same place.

```bash
cat > docs/review.md <<'EOF'
# Review

Inspect every changed function and report concrete failures with enough context to reproduce the problem.

## Checklist

Inspect every changed function and report each concrete failure with enough context to reproduce it.
EOF
cat > satz.toml <<'EOF'
[lint.config.similar-content]
similarity = 0.3
EOF
```

```console
$ satz lint docs/review.md
docs/review.md:7:1: warning [similar-content] paragraph has 36.8% word-shingle jaccard with docs/review.md:3; shared phrases: changed function and; context to reproduce; enough context to; every changed function; function and report
```

## Opaque phrases

`opaque-phrase` reports phrases that leave a reader asking what is meant. A
model finds them, and satz runs it locally:

```toml
[lint]
enable = ["std/opacity"]

[lint.opacity]
enabled = true
model_path = "/path/to/model"

[lint.config.opaque-phrase]
min-score = 0.7    # how sure the model must be, from 0.5 to 1
```

`model_path` names a directory with two files. `model.onnx` takes `input_ids`
and `attention_mask` and returns `scores`, one number for each token, where a
number above 0 marks the token. `tokenizer.json` is the model's
[tokenizer](https://github.com/huggingface/tokenizers), which must have the
tokens `[CLS]` and `[SEP]`. Paths expand and resolve as they do for
[`[lint.semantic]`](#similarity). satz downloads no models.

The model reads the file without frontmatter, code blocks, tables and images, in
pieces of 512 tokens. satz joins the marked words into phrases and adds each to
the [prose tree](query.md#prose) as an `opaque` node with its `:prose` and its
`:score`. Your own rules and `satz query` can read these nodes:

```sq
(sentence (opaque :score (>= 0.9)) @o)
```

## JSON output

`--format json` prints the findings as an array, `[]` when there are none.
Each finding has `path`, `line`, `column`, `severity`, `rule` and `message`,
and `related` locations when the rule names them. A similarity finding adds
`similarity`, the score, and `method`; a lexical one adds `shared_phrases`,
and a semantic one `model`. With `--values`, a finding adds `values`, what the
rule's message prints: each value capture with one value, such as an
aggregate, as `@name`, and each variable as `?name`, as text.

```console
$ satz lint docs/review.md --format json
[
  {
    "path": "docs/review.md",
    "line": 7,
    "column": 1,
    "severity": "warning",
    "rule": "similar-content",
    "message": "paragraph has 36.8% word-shingle jaccard with docs/review.md:3; shared phrases: changed function and; context to reproduce; enough context to; every changed function; function and report",
    "related": [
      {
        "path": "docs/review.md",
        "line": 3,
        "column": 1
      }
    ],
    "similarity": 0.3684210526315789,
    "method": "jaccard",
    "shared_phrases": [
      "changed function and",
      "context to reproduce",
      "enough context to",
      "every changed function",
      "function and report"
    ]
  }
]
```

## Examples

`satz lint test` runs the Matches and Passes examples of every rule, std
and layered, each as a file of its own, and prints the examples that fail:

```console
$ satz lint test
68 lint examples passed
```
