---
description: How a document is laid out, after documentation that developers praise. Off until enabled.
default: off
params:
  min-words: 300
  bare-section: {max: 20}
  split-heading: {max: 8}
data:
  # Headings that say enough about the list or code below them.
  plain: ["^see also", "^references", "^reference", "^links", "^resources", "^further reading", "^related", "^contents", "^table of contents", "^license", "^authors", "^contributors", "^credits", "^changelog", "^todo", "^requirements", "^prerequisites", "^synopsis", "^usage", "^example", "^examples", "^installation", "^install", "^options", "^parameters", "^arguments", "^returns", "^properties"]
---

# Document

Rules on the layout of a page: what stands between a heading and its list, what
a heading holds, how lists and callouts are built.

The limits of `bare-section` and `split-heading` come from documentation that
developers named among the best before November 2022, such as the manuals of
Django, PostgreSQL and OpenBSD. 95 of 100 pages in those sets stay under them. The other three rules follow published style guides.

## bare-section

A section that goes from its heading straight to a list, a table or a code
block, in a file where more than a fifth of the sections do. A sentence before
the list says what the items have in common and why the reader needs them.
Numbered lists do not count, since steps can follow a heading that names the
task, and neither do headings from the `plain` table, such as "See also".

```sq
(rule bare-section
  :message "{@b} of {@n} sections in this file open on a list, a table or code; write a sentence before it that says what it holds"
  :at @h
  (file :prosewords (>= $min-words) (section > (heading :node ?n :prose (not (phrase "plain"))) @h . [(list :ordered false) (table) (code :inline false)])) @f
  (group @f ?n
    (count (heading) @n (>= 4))
    (count (section > (heading :prose (not (phrase "plain"))) . [(list :ordered false) (table) (code :inline false)]) @b)
    (let @r (* 100 (/ @b @n)) (> $max))))
```

### Matches

```md min-words=0
# Backups

## Storage

- S3
- Local disk

## Schedule

| Job | Time |
|---|---|
| full | Sunday |

## Restore

Run the restore command on the new host.
```

### Passes

```md min-words=0
# Backups

## Storage

A backup goes to one of two places:

- S3
- Local disk

## Restore

1. Stop the server.
2. Run the restore command.

## See also

- [Monitoring](monitoring.md)
```

## split-heading

A heading with a second part after a dash or a colon, in a file where more than
8% of the headings have one. The second part is the start of the text below.
Numbered headings such as "Step 2: Install" do not count.

```sq
(rule split-heading
  :message "{@b} of {@n} headings in this file have a second part after a dash or colon; keep the topic and move the rest into the text"
  :at @h
  (file :prosewords (>= $min-words) (heading :node ?n :prose #"\S.*(?: [—–-] |: )\S" :prose (not #"^(?i:step|part|chapter|appendix|phase|figure|table|example|option|rule|\W*\d[\d.]*)\b[^:—–-]{0,12}[:—–-]")) @h) @f
  (group @f ?n
    (count (heading) @n (>= 4))
    (count (heading :prose #"\S.*(?: [—–-] |: )\S" :prose (not #"^(?i:step|part|chapter|appendix|phase|figure|table|example|option|rule|\W*\d[\d.]*)\b[^:—–-]{0,12}[:—–-]")) @b)
    (let @r (* 100 (/ @b @n)) (> $max))))
```

### Matches

```md min-words=0
# Cache

## Eviction: why the oldest entry goes first

## Limits

## Metrics
```

### Passes

```md min-words=0
# Cache

## Eviction

## Step 1: Install

## Metrics
```

## single-step

A numbered list with one item. Either there is nothing to number, or text
between two steps is not indented, and the page shows a second list that starts
again at 1.

```sq
(rule single-step
  :message "a numbered list with one item; write a sentence, or indent the text between steps so that the list goes on"
  [(section > (list :ordered true . (item) .) @l) (file > (list :ordered true . (item) .) @l)])
```

### Matches

```md
1. Stop the server.

It takes a minute.

2. Copy the files.
```

### Passes

```md
1. Stop the server.

   It takes a minute.

2. Copy the files.
```

## stacked-callout

Two callouts in a row. Each asks for attention first, so neither gets it. The
style guides of GitLab and Red Hat both rule this out.

```sq
(rule stacked-callout
  :message "a second callout right after another; keep the more important one and write the other as text"
  :at @b
  [(section > (quote :text #"^\[!") . (quote :text #"^\[!") @b) (file > (quote :text #"^\[!") . (quote :text #"^\[!") @b)])
```

### Matches

```md
> [!NOTE]
> The import takes an hour.

> [!WARNING]
> It overwrites existing rows.
```

### Passes

```md
The import takes an hour.

> [!WARNING]
> It overwrites existing rows.
```

## invented-domain

A made-up domain in code, such as `mycompany.com` or `foo.org`. Somebody may own
it, and readers who copy the line send their data there. RFC 2606 reserves
`example.com`, `example.org` and `example.net` for this.

```sq
(rule invented-domain
  :message "somebody may own this made-up domain; use example.com, example.org or example.net"
  (code :text #"(?i)(?:^|[/@.\s\"'=])(?:my|your|foo|bar|acme|some)-?(?:site|domain|company|server|host|org|corp|website|registry)?\.(?:com|net|org|io|dev)\b") @c)
```

### Matches

```md
Open `https://yourcompany.com/admin` in the browser.
```

### Passes

```md
Open `https://admin.example.com` in the browser, or import `my.org_chart`.
```
