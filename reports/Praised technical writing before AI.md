# What praised documentation did before AI, and eight rules from it

satz has eight new rules. They come from technical writing standards, from the classics, from studies of documentation and from 18 sets of documentation that developers named among the best before November 2022. The most telling rule needs seven words: Claude's guides say "every", "never", "nothing" or "exactly" so often that `absolute-word` reports 75% of them, against 4% of ordinary human guides and 2% of the praised pages.

[S] marks a source read only as an abstract or a search extract. [own] marks our measurements, described in the [notes](../research_notes/Praised%20technical%20writing%20before%20AI/measurements.md).

## Which documentation is praised, and for what

Among threads, lists and newsletters from before November 2022, 10 sources name Stripe and 9 name Django [S]. SQLite, the FreeBSD Handbook and Laravel have 6 each, PostgreSQL and MDN 5. Eighteen of the sets named at least twice have public sources that we could read as they stood at the end of 2021.

The reason given most often is examples, for about 19 sets. Completeness follows with about 14 and clear, plain writing with about 11 ([list and sources](../research_notes/Praised%20technical%20writing%20before%20AI/praised_docs.md)).

Studies of documentation agree. In a sample of 101 documentation bugs, 86 concerned the content and 4 the readability, and wrong code examples were the largest single type ([Silva et al.](https://arxiv.org/pdf/2402.11048)). Only 26% of the code in tutorials ran as pasted ([Docable](https://2020.esec-fse.org/details/fse-2020-papers/136/Docable-Evaluating-the-Executability-of-Software-Tutorials)) [S]. A linter for prose can't check either, so our rules cover the smaller part of what makes documentation good.

## What praised pages do differently

These are averages over guides and READMEs [own].

| | Praised | Ordinary human | Opus 5 |
|---|---|---|---|
| "will", per 1,000 words | 7.1 | 6.5 | 0.7 |
| "can", per 1,000 words | 8.5 | 7.6 | 2.8 |
| "if", per 1,000 words | 6.6 | 7.7 | 2.2 |
| "for example", per 1,000 words | 2.3 | 1.4 | 0.5 |
| semicolons, per 1,000 words | 1.1 | 1.0 | 8.5 |
| share of the words that stand in lists | 15% | 31% | 46% |
| lists that follow a paragraph | 87% | 70% | 46% |

Praised pages differ clearly from Claude's and only a little from ordinary human ones. They explain in paragraphs, tell the reader what happens in which case, and say what a list holds before it starts.

## The new rules

The columns give the share of guides that a rule reports, among documents that played no part in setting the limits [own].

| Rule | Reports | Praised | Human | Opus 4.x | Opus 5 |
|---|---|---|---|---|---|
| `absolute-word` | "every", "never", "nothing", "exactly" as a habit | 2% | 4% | 43% | 75% |
| `joined-semicolon` | semicolons as a habit | 1% | 4% | 35% | 53% |
| `bracketed-remark` | longer remarks in brackets as a habit | 1% | 5% | 42% | 29% |
| `bare-section` | sections that open on a list, table or code | 1% | 12% | 63% | 52% |
| `split-heading` | headings such as "Cache: why it exists" | 6% | 7% | 41% | 40% |
| `single-step` | a numbered list of one item | 1% | 5% | 1% | 2% |
| `stacked-callout` | two callouts in a row | 0 | 0 | 0 | 0 |
| `invented-domain` | `mycompany.com` in code | under 1% | under 1% | under 1% | under 1% |

The first three are in `std/clarity` and the others in a new module, `std/document`. The last three find plain mistakes, whoever made them. `single-step` often reveals a list that restarts at 1 because the text between two steps is not indented.

Most of the rules also have a published source. ASD-STE100, the controlled English of aircraft manuals, rules out semicolons [S]. MDN wants a sentence before code, and Microsoft wants one before a table. Microsoft and Red Hat don't number a single step, GitLab forbids callouts in a row, and the RFC style guide asks for reserved domain names ([standards](../research_notes/Praised%20technical%20writing%20before%20AI/standards.md)). `absolute-word`, `bracketed-remark` and `split-heading` rest on our measurements alone.

## How far to trust them

`absolute-word` passes two harder checks [own]. In 33 pairs of documents from the same brief it reports 14 by Opus and 2 by people. In essays held back for the test, sentences that readers quoted as bad have such a word 1.8 times as often as others.

Semicolons are 2.0 times as frequent in the quoted sentences. In the pairs, though, Opus and people use them about equally, and brackets are more common in the human versions. Much of the gap in the table therefore depends on what people have Claude write in repositories.

On Stack Exchange, answers with these marks get as many votes as others. One semicolon is no fault, so the rules wait until a file has more of them than 95 of 100 human documents.

The pairs can't test the layout rules, because the briefs fixed the headings.

## What we left out

Some advice is sound and still makes a poor lint rule, and some doesn't hold up.

- **Missing examples.** This advice has the best support of all. In 64% of the longer guides by Opus 5 no sentence or heading says "for example", "such as" or the like, against 4% of the human ones [own]. The text doesn't show which page needs an example, though, and most of the pages we read were contracts and plans. In the pairs from one brief there is no difference.
- **The condition before the action.** STE asks for it, but one experiment found the other order faster to read [S].
- **Readability scores.** In our test on 32 rated READMEs, Flesch had no relation to the ratings (a correlation of 0.03) [own].
- **Bans on "simply", "note that" or "this" without a noun.** Admired texts use all three often. Praised pages also contain more words like "powerful" and "easily" than ordinary ones do.

## One repair

Four older rules, `joined-colon` among them, stopped the whole run with an error when a file had more than about 316 such sentences. They now count without that limit and give the same 13,050 findings on our test documents.

## Next

Two things are worth trying:

- Try `bare-section` and `absolute-word` on documentation you know, and raise the limits where they annoy.
- Add your own words with `[lint.data]`: `absolutes` for words, `plain` for headings that need no sentence before a list.
