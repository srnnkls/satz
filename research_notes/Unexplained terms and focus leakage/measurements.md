# Unexplained terms and focus leakage

Own measurements behind `unexplained-term`, `padding-noun` and `coined-terms` in `std/terms` and `unseen-work` in `std/clarity`. The documents are those of the [profiles study](../Model%20and%20vendor%20profiles/measurements.md), plus 2,460 pages of praised documentation from before November 2022. The [scripts](scripts/) read them from `WORK` and the satz binary from `SATZ`. `mkrules.py` also needs the repository in `REPO` and `std/terms` as of commit `645d644` in `WORK/vend/terms.before.md`.

Focus leakage is the name for a habit of models: names and remarks from the work on a text end up in the text, where the reader can't resolve them.

## Length and abstraction

Medians over documents of 300 words or more, unless the row says otherwise.

| | Human | Claude 4.5–4.7 | Opus 4.8 | Claude 5 | Claude 5.5 | Gemini |
|---|---|---|---|---|---|---|
| Median length in words | 578 | 735 | 704 | 845 | 727 | 511 |
| Abstract nouns per 1,000 words | 7.3 | 24.5 | 29.5 | 26.5 | 19.5 | 20.8 |
| Files with 3 or more unexplained terms per 1,000 words | 2% | 13% | 23% | 17% | 9% | 8% |
| Paragraphs of 30 words or more that name nothing concrete | 7.9% | 4.1% | 2.2% | 4.5% | 3.0% | 1.6% |

The list of abstract nouns was written by hand with the favourites of Claude in it, so the gap is likely overstated. Models name files, figures and functions more often than people do. What is missing is the explanation of their terms.

## unexplained-term, first version

This section describes the rule before [posts decided](#which-terms-people-use) which terms pass. The rule looks for the first "the X gate" in a file that has used neither "X gate" nor "gate" before.

1. With any noun, the pattern says little: 2.7 per 1,000 words in human files, 4.3 in those by Claude 5.
2. Terms that two human projects or pull request authors used are left out. The pull requests are from the first quarter of 2025.
3. Nouns such as "path", "flow", "layer" and "loop" were dropped. Half of their findings were clear to a reader.

| Files with a finding, both halves | Human | Praised | Claude 4.x | Claude 5 | Claude 5.5 | Gemini | Codex |
|---|---|---|---|---|---|---|---|
| `unexplained-term` | 0 / 0 | 0.2% | 4.2 / 4.5% | 4.0 / 8.0% | 3.5 / 2.4% | 0 / 0 | 6.7 / 13.3% |
| `unseen-work` | 0 / 0 | 0.4% | 1.6 / 0% | 3.2 / 1.4% | 0.6 / 1.2% | 0 / 0 | 6.7 / 0% |

The findings were read in five rounds, and each of the first four changed the rule. In the last round, with findings that had not been read before, a person called about 24 of 26 unclear or needlessly abstract. The model that wrote the rule had counted 17 from excerpts. With the full sentences it counted 9 as unclear and 5 as arguable, since it passed every term it could work out from the context. Two of the 26 had code between the words and one took a verb for a noun; the rule now skips all three.

Essay readers quoted 15.2% of the sentences with such a term as bad, against 11.4% of others of their length. With 99 sentences that can be chance.

Neither rule is in a [profile](../../docs/rules.md#profiles), since a profile takes rules that report at least 10% of the documents.

## padding-noun, first version

"The endpoint surface" says no more than "the endpoints". The rule reports the first use of each pair of a word and a noun from the `padding` table. Adjectives before the noun and terms from the `established` table are left out. Share of files with a finding, by noun:

| | Human | Praised | Claude 4.x | Claude 5 | Claude 5.5 |
|---|---|---|---|---|---|
| surface | 0 | 0 | 2.9% | 4.6% | 0.8% |
| machinery | 0 | 0.5% | 0.5% | 1.1% | 0.3% |
| posture | 0 | 0 | 0.2% | 0.5% | 0 |
| story | 0.2% | 0.2% | 1.1% | 0.5% | 0.2% |
| path | 0.4% | 1.1% | 8.9% | 13.6% | 6.0% |
| layer | 0.9% | 0.6% | 2.9% | 3.9% | 1.2% |
| flow | 0.2% | 0.2% | 1.3% | 2.7% | 1.2% |
| loop | 0.4% | 1.1% | 2.4% | 2.5% | 1.7% |
| side | 0.2% | 0.7% | 1.4% | 2.3% | 1.5% |
| half | 0 | 0.1% | 0.4% | 2.3% | 0.3% |
| boundary | 0 | 0.5% | 5.1% | 4.1% | 1.7% |
| shape | 0 | 0.2% | 1.8% | 3.5% | 1.1% |

The first version held the first four nouns. A person who was given 30 findings with all of these nouns could not say which were padding, so the two sections below look for evidence from other people.

## What human editors cut and add

If human editors cut a noun more often than they add it, it is padding to them. Two sources, both from before models wrote much text:

- [WikiAtomicEdits](https://arxiv.org/abs/1808.09422): 9.4 million cuts and 13.7 million additions in English Wikipedia. 47,307 cuts and 50,582 additions are of one noun after another noun.
- The history up to November 2022 of 20 documentation repositories, among them Django, Kubernetes, Docker, React, Rust and Git. Each pair of words counts once per project, which leaves 2,016 cuts and 1,369 additions.

| Cut / added | Wikipedia | Documentation |
|---|---|---|
| surface | 6 / 17 | 1 / 0 |
| path | 1 / 4 | 7 / 1 |
| layer | 1 / 6 | 3 / 2 |
| flow | 7 / 6 | 1 / 0 |
| loop | 2 / 2 | 1 / 1 |
| side | 38 / 53 | 1 / 0 |
| half | 10 / 26 | 0 / 0 |
| boundary | 6 / 3 | 0 / 0 |
| shape | 8 / 13 | 0 / 0 |
| machinery | 2 / 1 | 1 / 1 |
| story | 26 / 40 | 0 / 0 |
| posture | 0 / 0 | 0 / 0 |

This does not decide anything. People rarely built such terms, so there was little for editors to cut. Only "path" in documentation leans towards a cut, as in Django's change from "in your project path" to "in your project" ([b41ebcf1b9](https://github.com/django/django/commit/b41ebcf1b9)).

The edits do show which nouns help. Maintainers add nouns that name a kind of thing:

| Cut / added in documentation | | An edit |
|---|---|---|
| flags | 1 / 21 | |
| class | 3 / 10 | "created a formset" to "created a formset class" ([Django](https://github.com/django/django/commit/4c762588ff)) |
| function | 6 / 13 | |
| value | 7 / 17 | |
| command | 17 / 17 | "The join pulls several images" to "The join command pulls several images" ([Docker](https://github.com/docker/docs/commit/113d8e7a67)) |

## Which terms people use

Terminologists tell a term from a chance pair of words by its use in a collection of texts on the subject ([review](https://www.ida.liu.se/~larah03/Publications/tereview_v2.pdf)). The collection here is 6.8 million posts from 45 Stack Exchange sites on software and technology, written by 2021 and taken from the [flax-sentence-embeddings](https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_body_jsonl) copies. Of Stack Overflow it has the first 1.8 GB out of 7.8. The posts come from the Stack Exchange dump of June 2021 (CC BY-SA 4.0; the card of one copy says CC BY-NC-SA 4.0). This repository holds only the counted terms, no text from the posts. A term counts where it stands after an article or a word such as "this" or "your".

Posts with the term, against known judgments:

| Made up by a model | Posts | In use | Posts |
|---|---|---|---|
| endpoint surface | 0 | attack surface | 509 |
| credit gate | 0 | logic gate | 367 |
| claim ledger | 0 | service layer | 1,396 |
| bridge receipt | 0 | happy path | 129 |
| verification story | 0 | test harness | 233 |
| refund path | 0 | critical path | 221 |

A term from ten or more posts passes. In documents by Claude 5, 72% of the candidates are in fewer than five posts, and in praised documentation 28%. That was measured with a count of terms in any position.

The limit decides term by term, so the nouns "path", "layer", "flow", "loop", "boundary", "shape" and "half" could come back into `unexplained-term`. "Machinery", "mechanism" and "side" are out: Git, Django and NumPy write about "the merge machinery" and "the writable side". "Step", "edge", "window", "hook" and "core" are out because they need 1,856 entries in the list and find little.

| Files with a finding | Human | Praised | Claude 4.x | Claude 5 | Claude 5.5 | Gemini | Codex |
|---|---|---|---|---|---|---|---|
| `unexplained-term` | 0.7% | 0.9% | 9.2% | 11.0% | 6.5% | 2.1% | 15.0% |
| `padding-noun` | 0.2% | 0 | 4.0% | 5.3% | 0.8% | 0.8% | 0 |
| either | 0.9% | 1.0% | 12.9% | 15.4% | 7.2% | 3.0% | 15.0% |

Of the 26 findings a person had judged, 22 are still reported. "The web tiers" passes now, and the person had named it as one that may be all right. The other three are two misreadings fixed earlier and "the loaded surface", where "loaded" is an adjective.

In a fresh sample of 30 findings, the model that wrote the rule counted four false alarms: a verb ("the platform claims to be"), a term that links to its page, the surface of a real object and an adjective. The rules now skip the first two. No person has read this sample.

The limits of the method:

- A term can be good and have no posts, because the subject is not software or the term is younger than 2021.
- A reader may not know a term that ten posts use.
- `unexplained-term` reports 9.7% of the Claude 5 documents in one half and 12.2% in the other, so it stayed out of the [profiles](../../docs/rules.md#profiles), which ask for 10% in both. The [next section](#when-the-noun-can-go) changes these rules.

## When the noun can go

The section on [human editors](#what-human-editors-cut-and-add) compared cuts with additions. A model trained on that comparison guesses: its AUC on unseen projects is 0.53, where 0.5 is chance. Editors cut and add nouns in the same places, where both versions work.

The question here is which noun an editor cut and which ones in the same passage stayed. The passages come from the histories of 43 documentation projects up to November 2022, among them .NET, PowerShell, MDN, Kubernetes, Docker, Django and Rust. 866 passages from 40 of them hold a cut, with 1,449 different pairs of words, 657 of them cut. The properties of the words were counted in 4.1 million Stack Exchange posts written by 2021.

| Property | AUC alone | Weight in the model |
|---|---|---|
| The first word stands alone after an article more often than before a noun | 0.66 | +0.64 |
| The pair is in use | 0.39 | -0.31 |
| The noun is plural | 0.48 | -0.21 |
| The noun names kinds of things ("a command called x") | 0.52 | -0.02 |
| The first word is an instance of the noun ("a join is a command") | 0.51 | +0.02 |
| Seven others | 0.39 to 0.53 | -0.11 to +0.05 |

All twelve together reach 0.68 on unseen projects and 0.68 on unseen nouns. The first two alone reach the same. Trees do no better than a linear model.

| Share cut | In no post | 1 to 9 | 10 to 99 | 100 or more |
|---|---|---|---|---|
| Word almost never alone (ratio below 1 in 2.7) | 34% | 42% | 25% | 19% |
| Word less often alone | 60% | 43% | 53% | 39% |
| Word more often alone | 66% | 60% | 56% | 42% |
| Word almost always alone (above 2.7) | 66% | 55% | 59% | 48% |

These are shares in passages that hold a cut, so they say which noun goes first. They don't say how often a noun is padding.

An earlier guess was that a noun helps when it names a kind of thing. The edits do not show that. The word before the noun decides.

### Where a noun is missing

The same model read backwards: a word stands alone after an article, and the editor adds a noun or leaves it. 1,031 nouns were added and 2,346 places left. The AUC is 0.80 on unseen projects and 0.81 on unseen nouns. The strongest property is again whether the word stands alone elsewhere (AUC 0.77). A name in code has nine times the odds of a word to get a noun, and where a verb follows ("the `x` is") 82 of 96 got one. Google's [style guide](https://developers.google.com/style/code-in-text) asks for the same.

A rule for this was tried and dropped. It would report 4% of human documents, 4% by Claude 5 and 15% of the praised pages, and most of what it finds is clear: "a `TypeError` is raised".

### On documents

The model has seen no text by a language model. It ranks the pairs in documents by Claude higher than those in human ones: 18% of the pairs by Claude 5 and 17% of those by Claude 5.5 are above the limit that 10% of the praised ones pass. "The endpoint surface" is above 96% of the praised pairs and "the attack surface" above 63%.

The number of all such pairs after an article is the same for all, about 40 per 1,000 words. Correction: an earlier version concluded that people use other nouns. Pairs that nobody else uses are two to four times as frequent in documents by Claude, [with any noun](../Syntax%20trees%20for%20prose%20rules/notes.md#made-up-compounds-without-a-noun-list), and the 34 nouns cover 15% of the surplus of Claude 5. In texts [from the same brief](../Syntax%20trees%20for%20prose%20rules/notes.md#it-does-not-hold-from-the-same-brief) there is no surplus.

The edits can't say which nouns are padding, since the 34 nouns are rare in them. Another test failed too: whether the same file also uses the first word alone. That holds for 32% of the pairs with "surface" and for 58% of those with "table", so it only shows what a file is about.

### The rules

The first word now decides which rule reports a term. `padding-noun` takes those whose first word is in the `alone` table, 3,821 words from the same posts, and covers all 34 nouns. `unexplained-term` takes the others. `coined-terms` counts both per file.

| Files with a finding, both halves | Human | Praised | Claude 4.x | Claude 5 | Claude 5.5 | Gemini | Codex |
|---|---|---|---|---|---|---|---|
| `unexplained-term` | 0.9 / 0.4% | 0.5 / 0.4% | 6.5 / 7.0% | 6.5 / 6.6% | 2.2 / 3.9% | 1.5 / 1.9% | 10.0 / 6.7% |
| `padding-noun` | 1.4 / 1.7% | 2.6 / 3.6% | 15.3 / 19.3% | 24.8 / 26.1% | 15.5 / 11.7% | 3.0 / 3.8% | 23.3 / 33.3% |
| `coined-terms` | 0 / 1.2% | 0.3 / 0.5% | 19.5 / 19.3% | 20.1 / 24.7% | 8.8 / 6.0% | 0.8 / 0% | 20.0 / 26.7% |
| any | 2.3 / 2.5% | 3.2 / 4.2% | | 32.4 / 38.3% | 18.6 / 17.1% | | |

Of the 26 findings a person had judged, 23 are reported, and "the web tiers" still passes.

The model that wrote the rules read 26 findings of `padding-noun` in documents by Claude. In 11 the noun can go as it is: "the normal pairing flow", "a paid plan tier". In 7 the text should say what is meant. 8 are false alarms: a path of a file, a route on a map, a verb ("the tests of the new branch pass"). "Pass" was taken off the list after that. No person has read this sample.

## Other signs of the writer's work

Share of files with at least one use:

| | Human | Claude 5 | Claude 5.5 | Rule |
|---|---|---|---|---|
| "already" | 26% | 74% | 47% | none, readers quote these sentences less often than others |
| "still" | 21% | 59% | 55% | none, readers quote them as often as others |
| "verified", "measured", "confirmed" | 4% | 50% | 40% | none, a reader can use the result of a check |
| a check with its date | 0 | 9% | 7% | none, the date tells how old the result is |
| "no longer" | 7% | 14% | 17% | none, it helps those who know the earlier state |
| "the old", "the earlier" | 4% | 14% | 18% | none, for the same reason |
| "this session", "this pass", "this change" | 5% | 16% | 12% | `unseen-work`, for a session only |
| "an earlier version of this section" | 0 | 2% | 1% | `unseen-work` |
