# A slop score that names what to change

`slop` now counts eight patterns, and each has a rule in `std/clarity` that names the place and one edit. On 107 pairs of essays held back for the test, readers preferred the essay with fewer marks in 92% of the pairs. The marks of the earlier rule reached 65%, and the rule itself, as a yes or no, 54%.

[S] marks a source read only as an abstract or a search snippet. [own] marks our measurements, described in the [notes](../research_notes/Explainable%20slop%20score%20and%20hints/measurements.md).

## Eight marks, each counting one

| Mark | Hint in the message | Ratio in quoted sentences |
|---|---|---|
| colon between statements | end the sentence there, or write how the two connect | 1.9 |
| dash between statements | end the sentence there, or cut what follows | 2.2 |
| two negations in a sentence | say what does happen, or split them | 1.9 |
| ", not Y" | keep what holds and drop the rest, unless a reader would expect it | 2.1 |
| remark that vouches for a claim | cut the remark and state the claim | 3.3 |
| long insertion | finish the sentence first, then add the rest | 1.1 |
| sentence over 40 words | split it where the second statement starts | 1.4 |
| paragraph over 150 words | start a new one where the topic changes | |

The ratio compares sentences that readers of [SlopBench](https://arxiv.org/abs/2612.40127) quoted as bad with the unquoted sentences of the essays they preferred, on 22 tasks that played no part in choosing the marks [own]. Long insertions fail this check. They stay because the votes on 87 models and people's edits of documentation support them.

Fitted weights did no better than counting each mark as one [own]. The plain count of marked passages already tracked the slop label of copy editors with ρ 0.63 ([Shaib et al.](https://arxiv.org/abs/2509.19163)). A model with free signs and all 72 features does slightly better on essays, .96 against .92 in cross-validation. It gets there with features such as word length, which give a writer nothing to do.

The colon, dash, negation and denial rules speak up only when a file uses the pattern more often than 95 of 100 human documents. A single colon is no fault, and wrong hints are where revision goes wrong: in failed Self-Refine runs the feedback was wrong in 94% of the cases and badly carried out in 6% ([notes](../research_notes/Explainable%20slop%20score%20and%20hints/hints_that_help.md)).

## Patterns that did not make it

- **Semicolons.** Rejected essays have more of them. Models with many semicolons are not rated sloppier, and editors put back as many as they remove.
- **Three-part lists, hedges, long words.** More common in the sentences readers left alone.
- **"-ing" tails.** Editors of fiction cut them. Readers of essays do not object.
- **`packed-sentence`.** The strongest mark of the old rule has weak support from readers. It remains a clarity rule and no longer counts for `slop`.

## Editing: local, once, checked by a person

Readers chose a rewrite by the same model over the draft in 27% of the readings, while model judges chose it in 94 to 100%. After sixteen local edits, 46% chose the edited essay and 16% the draft ([notes](../research_notes/Explainable%20slop%20score%20and%20hints/hints_that_help.md)). Our earlier advice to revise a whole document before linting came from a test with models as readers and is withdrawn.

So edit the reported passages, check that no figure, name or condition was lost or invented, and let a person choose the version.

## What this does not show

- The human judgements concern argumentative essays. For technical documentation there are only clean-up commits, and they say little: 69 files end with fewer marks and 47 with more, and weighted by repository the result is a coin toss [own].
- Length alone agrees with the readers in 93% of the essay pairs and the wording score in 95%. The marks are ahead only on the votes between models, 63% against 53% for the wording score [own].
- Two thirds of the sentences readers quoted carry no mark. Repetition, odd phrases and missing links stay out of reach.
- Nobody has measured whether a text gets better for people when its author follows these hints. That needs human readers for pairs of documentation before and after.
