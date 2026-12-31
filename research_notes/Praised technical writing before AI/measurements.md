# Praised documentation compared with ordinary and Claude-assisted documents

Own measurements behind the rules `joined-semicolon`, `bracketed-remark` and `absolute-word` in std/clarity and the module std/document. The scripts are in [scripts](scripts/); they read the folder with the texts from `WORK` and the satz binary from `SATZ`. The texts themselves are not in the repository.

## Documents

Three groups are compared:

- **Praised:** 18 sets named by at least two independent sources before November 2022 ([list and sources](praised_docs.md)), as they stood at the last commit before 2022. 1,346 pages of 150 words or more, 1,196 of them with 300 or more. Other formats were converted to Markdown with pandoc, asciidoctor, mandoc and pod2html. Release notes were left out, and a project counts with at most 220 files.
- **Ordinary human:** documents from public repositories, 2022 or earlier, plus library documentation. 47 documents from Django and Flask were taken out of this group because they shared sentences with the praised sets.
- **Claude-assisted:** repository documents credited to Claude Opus 4.x, or to Opus 5 and Fable 5 or later.
- Plans, reviews, logs and other internal documents are left out of the comparison unless noted, so guides are compared with guides.

Projects were split by a hash of their name. Limits were set on 12 praised sets and on the development half of the other groups. The held-out half has six praised sets: Beej's Guide, the FreeBSD Handbook, Laravel, Pro Git, the Rust book and the ZeroMQ Guide.

| Set | Commit | Date |
|---|---|---|
| django | `4400d8568ad5` | 2021-12-31 |
| freebsd | `a5497b59692f` | 2022-01-01 |
| laravel | `d8648180735f` | 2021-12-31 |
| postgres | `3e6e86abca01` | 2021-12-31 |
| mdn | `049b5d41ab6d` | 2022-01-02 |
| php | `eba8e74c7570` | 2021-12-31 |
| openbsd | `05d7ee9d87be` | 2022-01-01 |
| python | `a09bc3a404be` | 2022-01-01 |
| rust-book | `15aef431579a` | 2021-12-29 |
| elixir | `18cc4877aefe` | 2021-12-21 |
| zguide | `e683e3cad962` | 2021-12-31 |
| bgnet | `cce225ad6856` | 2021-01-27 |
| crafting-interpreters | `6c2ea6f71929` | 2021-07-31 |
| vue | `074c0e69cca3` | 2021-12-18 |
| sklearn | `b242b9dd200c` | 2021-12-31 |
| progit | `5a2ed7b76cf2` | 2021-12-21 |
| rails | `ada75680f5b8` | 2022-01-01 |
| go | `f07bd53eacd2` | 2021-12-29 |

## Shares of documents with a finding, final rules

Guides and READMEs with 300 words or more, held-out half: 286 praised, 626 human, 98 Opus 4.x, 185 Opus 5. For the praised sets the value is the mean over projects.

| Rule | Limit | Praised | Human | Opus 4.x | Opus 5 |
|---|---|---|---|---|---|
| `absolute-word` | 4.5 per 1,000 words | 2.4% | 4.3% | 43% | 75% |
| `joined-semicolon` | 5 per 1,000 words | 0.9% | 4.2% | 35% | 53% |
| `bracketed-remark` | 11.5 per 1,000 words | 0.5% | 5.1% | 42% | 29% |
| `bare-section` | 20% of the headings | 1.0% | 12% | 63% | 52% |
| `split-heading` | 8% of the headings | 5.8% | 6.9% | 41% | 40% |
| `single-step` | none | 1.0% | 4.8% | 1.0% | 1.6% |

The limits of the first three are the 95th percentile of ordinary human documents, as for the older habit rules. Those of `bare-section` and `split-heading` are the 95th percentile of the praised pages.

`stacked-callout` found 17 places in 12 of 14,302 repository files, and `invented-domain` 118 in 48. All 6 and all 12 that I read were right.

## Checks against readers

**Sentences readers quoted as bad** (SlopBench essays, 22 tasks held back). Share among quoted sentences divided by the share among unquoted sentences of preferred essays: semicolons 1.96 [1.33, 2.51], absolute words 1.81 [1.40, 2.39]. The essays contain no remarks in brackets. On the other 28 tasks the ratios are 1.40 [1.09, 1.71] and 1.18 [0.93, 1.52]. An earlier comparison found no link between semicolons and the votes on models.

**Votes on Stack Exchange answers** to one question at similar length. Share of pairs in which the reported answer has fewer votes: semicolons 48% [45, 50], absolute words 48% [47, 50], brackets 51% [49, 53], pages without an example 50% [48, 52]. None of them costs votes.

**33 human and Opus documents written from the same brief.** `absolute-word` reports 2 human and 14 Opus documents, with 1.4 against 4.2 per 1,000 words. `joined-semicolon` reports 1 and 1, `bracketed-remark` none, and brackets are more frequent in the human versions (3.9 against 1.4). The briefs fixed the headings, so the pairs say little about the layout rules: `bare-section` 1 and 3, `split-heading` 4 and 5.

## Words behind `absolute-word`

Share of sentences with the word, development half, in percent:

| Word | Praised | Human | Opus 4.x | Opus 5 |
|---|---|---|---|---|
| nothing | 0.14 | 0.18 | 0.63 | 2.62 |
| never | 0.28 | 0.24 | 2.05 | 3.29 |
| every | 0.53 | 0.57 | 3.25 | 5.85 |
| whole | 0.15 | 0.17 | 0.50 | 0.84 |
| exact | 0.12 | 0.12 | 0.52 | 0.47 |
| exactly | 0.29 | 0.21 | 0.59 | 0.98 |
| everything | 0.17 | 0.25 | 0.59 | 0.78 |
| only | 3.25 | 2.79 | 4.86 | 6.45 |
| always | 0.77 | 0.70 | 0.59 | 0.59 |

"Only" is left out of the table since praised documents need it often.

## Candidates that were dropped

These were drafted and measured or read, and did not become rules:

| Candidate | Why |
|---|---|
| page without an example | The advice has the best support of all, but text does not show which page needs one. Most hits were contracts, plans and policies, and limited to pages that address a reader it reports under 2% of them. |
| text that ends in a colon with nothing after it | 0.5% of the documents; in 4 of 6 cases read, the next heading was what the colon announced |
| empty table cell | common in feature matrices, praised ones included |
| abbreviation spelled out after its first use | about half of the hits were wrong |
| paragraph crowded with code names | as frequent in praised pages (27 to 37%, on a wider list of 46 sets) as in Claude documents (28 to 43%) |
| long heading, heading right after a heading | frequent in praised pages too |
| command inside a note | no hit in 14,302 files |
| condition before the action | one study found the reverse order faster to read ([notes](documentation_studies.md)) |

Praised pages also break rules that satz already had. On the held-out half 66% have a `wordy-phrase`, 46% a `praise-word` and 31% an `ease-word`, more than ordinary documents (44%, 14%, 5%). They are longer, which explains part of it. Claude documents have almost none.

## Limits

What weakens these numbers:

- One person's reading decided which hits are right.
- Six held-out sets are few, and Laravel and the Rust book make up over half of their pages.
- Converted formats can lose images and directives, which affects what stands next to a heading.
- Praise comes mostly from search extracts of Hacker News threads.
