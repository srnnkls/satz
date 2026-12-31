# What readers complain about and what editors change

Measured on 2026-12-31 from three datasets on disk. Scripts and intermediate
tables are in a scratch directory and were not kept.

- **SlopBench**: 450 readings by 228 readers of 90 essay pairs on 28 questions,
  all written by Opus 4.8. Only tasks with an even SHA-1 hash were read; the
  other 22 are untouched.
- **LAMP**: 1,282 AI drafts edited by professional writers, 311 of them not
  fiction. 9,538 edits have a category and an original and a new span.
- **HelpSteer3 edits**: 1,500 sampled from 3,489 English answers (general and
  stem) whose change summary speaks of the writing. The removal rates use the
  1,226 of up to 700 words that the alignment could follow.

## Table

"Named" is the number of readers (of 228) who name the pattern when they say
what is wrong. "Quoted" is how often the pattern occurs in the 772 sentences
readers quoted as bad, divided by how often it occurs in the 2,211 unquoted
sentences of the preferred essays, with a 95% interval over tasks.
"Removed / base" is the share of cases an editor removed or changed, against
the share for words (or punctuation marks) at random places in the same texts:
LAMP non-fiction, LAMP fiction, HelpSteer3. "Net" is the change in the rate per
1,000 words from draft to edited text, in the same order. Bold means that the
interval leaves out zero.

| Pattern | Named | Quoted | Removed / base | Net change | Dominant edit | Hint | Can a pattern find it |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| Contrast: "not X but Y", "not X; it is Y", ", not Y" | 40 | 1.0; 1.5; **2.8** | .36/.31, .41/.42, .38/.32 ("not X but Y") | **−26%**, **−25%**, +7% | delete, or keep only Y | say what it is; drop what it is not | yes |
| Remark about the argument or its honesty ("I will not pretend", "the honest answer is") | 44 first person, 14 thinking aloud, 8 "honest" | **15.9** (I + arguing verb), **2.6** (candour words) | no edit data | no edit data | none observed; the preferred draft lacks the remark | cut the remark and state the claim | yes |
| Argument as an object ("load-bearing", "floor", "bites", "turns on") | 53 (any metaphor) | **2.3** | .26/.19, .29/.31, .25/.27 | −10%, −6%, +4% | none | say in plain words what depends on what | partly, by a word list |
| -ing tail (", making ...") | 0 | 0.6 | .36/.24, .45/.34, .32/.30 | **−19%**, **−24%**, **+5%** | delete, or give it its own verb | cut the tail, or make it a sentence | yes |
| Simile | 3 (53 for any metaphor) | 0.9 | .36/.26, .46/.33, .24/.25 | **−24%**, **−24%**, **+20%** | cut the image, keep the plain statement | say the property itself | yes |
| Stock phrase ("a sense of", "a mix of", "testament to") | 18 say cliche, trope or buzzword in general | 0.6 (wider word list) | .36/.24, .48/.35, .31/.29 (wider list) | **−28%**, **−48%**, **−21%** | delete, or name the thing | name the thing itself | yes, by a word list |
| Closing lesson ("Ultimately", "Overall", "In the end") | not separable | 3 cases | .44/.31, .41/.37, .30/.32 | **−35%**, **−48%**, **−29%** | delete the sentence | stop at the last fact | yes, with position |
| "It is important to note that" | 0; 5 quote "worth stating", "worth naming" | too few | sentence gone .27, phrase alone dropped .12 (HelpSteer3) | few, few, **−29%** | delete, or start with the fact | start with the fact | yes |
| Em dash | 56 | **2.0** | .24/.17, .29/.21, .18/.18 | −5%, **+23%**, +13% | split (25%) or delete (26%) | end the sentence, or use a comma | yes |
| Semicolon | 11 | **1.4** | .26/.16, .31/.21, .23/.15 | +7%, **+33%**, **+135%** | none; delete, join and split all occur | no hint of its own | yes |
| Colon in a sentence | 6 | **1.6** | .21/.17, .28/.18, .16/.20 | +5%, **+62%**, −1% | none | no hint | yes |
| Long sentence | 76 (long or dense) | **1.3** at 35 words, **2.1** at 45 | intact as often as a sentence of 12–21 words | +10%, +10%, −3% (35 words) | split in 15–32% of the changed ones | split it where the second claim starts | yes |
| Long paragraph | 30 | not a sentence | not measured | not measured | not measured | split at the change of subject | yes |
| "But" / "And" / "So" / "Yet" at the start | 1 | **1.5** | .33/.25, .31/.30, .27/.22 | **−18%**, **+14%**, **−14%** | drop the word | drop the opener | yes |
| "However" / "Additionally" at the start | 0 | never quoted | .17/.17, .29/.27, .39/.29 | +12%, **+23%**, −6% | drop the word | weak; no hint | yes |
| Three-part list | 24 | **0.6–0.7** | .15–.20/.23–.32, .28–.37/.29–.47, .24–.29/.30–.33 | flat, flat, **−7% to −9%** | none | no hint | yes, but it marks nothing |
| Hedge | 38 (loose code) | **0.7** | .26/.24, .42/.31, .32/.28 | −3%, **−12%**, −5% | drop "may" or "likely" | only for a doubled hedge | yes |
| Intensifier | 2 | 0.8 | .39/.21, .46/.30, .27/.22 | **−19%**, −6%, **+9%** | drop the word | drop the word | yes |
| Brackets | 0 | none in these essays | HelpSteer3 .23/.34 | +3% | none; editors keep them | no hint | yes, but it marks nothing |
| Abstract subject + verb of action | in "odd phrase" | **0.5** | 14, 39 and 66 cases: at or below base | no clear change | none | no hint | not with this pattern |
| Odd or unclear phrase | 100 | – | – | – | – | – | no |
| Wordy, filler | 108 | – | – | – | – | – | no, only fixed phrases |
| Repetition of a point | 98 | – | – | – | – | – | no, not in one sentence |
| Missing link between ideas | 96 | – | – | – | – | – | no |
| Jargon, big words | 72 | long words **0.6** | – | – | – | – | not by word length |
| Abstract, no example | 68 | – | – | – | – | – | no |
| Names or claims without a source | 55 (loose code) | – | – | – | – | – | partly |

Intervals for the quoted column: ", not Y" 1.9–4.7, I + arguing verb 7–43,
candour words 2.0–3.5, argument as an object 1.8–2.8, em dash 1.4–2.9,
semicolon 1.1–1.7, colon 1.2–2.0, 35 words 1.1–1.7, 45 words 1.5–3.0,
opening conjunction 1.03–2.1, "not X but Y" 0.7–1.4, "not X; it is Y" 0.9–2.2.

## Main findings

1. **What editors cut and what readers mark differ.** Editors cut -ing tails,
   similes, stock phrases, closing lessons and contrasts. Readers of Opus 4.8
   mark remarks about the argument, ", not Y", argument-as-object words, dashes
   and very long sentences. Contrast has the clearest support
   from both sides. An opening "But" or "And" has weak support from both.
2. **Dashes and semicolons are what readers name, but editors do not reduce
   them.** Editors change them more often than other punctuation, then add as
   many or more. A hint against the mark itself does not match what editors do.
3. **The first-person remark is the sharpest sentence mark.** It is in 6.5% of
   quoted sentences, 0.4% of unquoted sentences in preferred essays and 1.1% in
   the worse essays. No edit data shows what a human would do with it.
4. **Two marks in one sentence say more than one.** With seven patterns (I +
   arguing verb, candour words, announcing a move, grading one's own point,
   argument as object, ", not Y", "That is ..."), at least one is in 36% of
   quoted sentences against 15%, and two or more in 9.5% against 1.4% (ratio
   6.5, 4.2–11.3). I chose these seven after reading the quotes, so both figures
   are too good. They need the held-back half.
5. **Long paragraphs have the clearest link to a worse rating.** Across the 90
   pairs, more paragraphs per 1,000 words goes with a better rating (rank
   correlation −.41 with "worse", −.59 to −.26, comparison type removed).
6. **Long words, hedges and three-part lists point the other way.** They are
   more common in unquoted sentences of preferred essays than in quoted ones.

## Was the text without the edit judged worse

SlopBench is the only one of the three with readers who did not make the edit.
Raw correlations over the 90 pairs look strong for the em dash (.42 with the
slop rating), but most of it is the amount of rewriting: rewrite 16 has more of
everything and is liked less. With the comparison type removed, em dash falls to
.13 with slop and −.03 with "worse"; I + arguing verb to .11 and .12; argument
as object to .03 and .01. Three keep an interval above zero for "worse":
two marks in one sentence (.27, .08–.47), "rather than / instead of" (.26,
.07–.49) and an opening -ing clause (.22, .05–.45). With 65 patterns tried,
about three such results are expected by chance; only the paragraph result is
well beyond that.

LAMP's scores come from the editors themselves. The change in a pattern's rate
hardly follows the gain in score: stock phrases −.17, -ing tails −.07, all
others within ±.12.

HelpSteer3 has 1,200 pairs of a good and a bad edit of one answer. Bad edits
have more em dashes (3.4 against 2.5 per 1,000 words, p = .01) and are shorter.
Of 36 comparisons, that is weak evidence.

So "editors cut it" holds for six patterns: contrast, -ing tail and simile in
LAMP only, stock phrase and closing lesson in all three sets, "it is important
to note" in HelpSteer3. "Text that keeps it is worse" is not shown for any of
them on its own.

## Edits by pattern

Counts are one coder's reading of random samples from LAMP, not a second
coder's check. The examples are real; long ones are cut with "...".

### Contrast (42 edits)

16 deleted the passage, 8 replaced it with other content, 7 kept only Y, 7 kept
a contrast in another form ("while", "rather than"), 4 said both parts plainly.

- LAMP: "This wasn't just any visit; it was the first time he'd see her place"
  → "It was the first time Alex would see her place."
- HelpSteer3: "not only popular but also seemingly harmless" → "popular and
  seemingly harmless"
- Kept: "cluttered but not chaotic" (LAMP), and "a form of learning, not merely
  a demonstration of it" in a preferred SlopBench essay. Both deny something a
  reader could think.

Readers mark the short form at the end of a sentence (", not Y"), and "not X but
Y" no more often than other sentences. "Not only ... but also" is the easiest
case for a hint: "and" does the same work.

### -ing tail (26 edits, LAMP non-fiction)

14 deleted the tail, 7 gave it a finite verb or its own sentence, 5 rewrote the
passage. Over all 2,710 cases, editors left 55–64% alone.

- LAMP: ", offering input only when asked." → ". He offered thoughtful input
  only when asked."
- HelpSteer3: "... reduced directional stability, making the aircraft more
  susceptible to yaw movements." → "... reduced directional stability."
- Kept: a tail that states a result the reader needs ("leading to insulin
  resistance", HelpSteer3). HelpSteer3 editors add slightly more than they cut.

### Simile (20 edits, LAMP non-fiction)

9 kept the plain statement, 4 deleted it, 4 used another image, 3 rewrote.

- LAMP: "the numbers glaring back at me like an unsolvable riddle" → "The numbers
  stared back"
- Kept or added: HelpSteer3 answers gain 20% more, mostly comparisons that
  explain a subject.

### Stock phrase

LAMP's editors file these under "Cliche". 27% of the edits delete the span and
about a third shorten it.

- LAMP: "... a sense of belonging to this place, and to these people, that I
  couldn't quite explain." → "I felt at home here."

### Closing lesson

The last sentence of a text is gone in 23% of LAMP non-fiction, 30% of fiction
and 28% of HelpSteer3, against 11%, 14% and 19% of the other sentences. With a
closing opener, HelpSteer3 editors delete 28% of the sentences, drop only the
opener in 6% and keep it in 65%.

- LAMP: "Finally, don't discount the power of small, everyday actions ..." →
  deleted
- HelpSteer3: "Overall, the key to maximizing Aegon's damage rotation is ..." →
  "The key to maximizing Aegon's damage rotation is ..."
- Kept: most of them. A summary after a long answer usually stays.

### "It is important to note that"

93 HelpSteer3 sentences: 27% deleted, 12% kept without the phrase, 61% kept
with it. The word "important" or "worth" in other uses is left alone.

- HelpSteer3: "It's important to note that prolonged loss of appetite can lead
  to weight loss ..." → "Prolonged loss of appetite can lead to weight loss ..."

### Em dash and semicolon

26 LAMP non-fiction dash edits: 10 rewrote, 6 deleted the phrase after the dash,
4 split, 4 moved the phrase into the clause, 2 put a comma. 22 semicolon edits:
8 rewrote, 8 deleted, 3 joined, 2 split, 1 other mark. Nine of those
semicolons stood in "not X; it is Y", so the contrast was the target.

- HelpSteer3: "her most prized possession - a silver locket, a gift from her
  grandmother, and" → "her most prized possession, a silver locket gifted by her
  grandmother, and"
- HelpSteer3: "once the alliance was formed; they just didn't know it" → "once
  the alliance was formed, though they didn't know it"

The second one shows the only edit that adds something: the editor wrote the
word for the relation that the semicolon left out. That fits the present text
of `packed-sentence`.

### Long sentence

Editors leave a sentence of 30 words or more alone as often as one of 12 to 21
words (LAMP non-fiction 48% and 49%). When they change one and keep it, they
split it more often: 15% against 11%, fiction 28% against 16%, HelpSteer3 32%
against 20%.

- LAMP: "It wasn't just about knowing my feelings, but Rosie had this rare gift
  ..." → "It wasn't just about knowing my feelings. Rosie had this rare gift ..."
- Kept: a long list of ingredients or names (LAMP, HelpSteer3).

### Remarks about the argument

No human edited these essays. The nearest sentence in the preferred essay shows
the version readers liked better, written by the model:

- SlopBench: "There is real force here, and I will return to test my thesis
  against its hardest form." / "There is real force here."
- SlopBench: "These considerations connect to a deeper point about consent, but
  the point must be stated carefully ..." / "This connects to a deeper point
  about consent."

Phrases readers quoted, with counts in the 772 quoted and the 2,211 preferred
unquoted sentences: "I want to" 5 and 1, "I will not" 4 and 0, ", and I" 18 and 0,
"pretend" 8 and 4, "verdict" 10 and 4, "honest" 28 and 38, "sharpest / sharper"
7 and 1, "deserves" 7 and 12, "real" 43 and 88. The single words "honest",
"real" and "worth" are too common to mark alone.

### Argument as an object

Counts in quoted, preferred unquoted and worse unquoted sentences: "floor"
12/1/17, "bites" 5/0/4, "load-bearing" 4/0/7, "grain" 4/0/7, "skeleton" 3/0/4,
"lands" 3/2/9, "price" 10/20/36, "rests on" 8/12/13. Drop "price", "land",
"rests on" and "instrument"; they have ordinary uses. "Floor" and "grain" come
from few essays each.

- SlopBench: "rests on unstated knowledge" / "depends on unstated knowledge"
- Kept: price, floor or skeleton where the text is about one.

## What a sentence pattern cannot find

253 of the 772 quoted sentences have none of the seven marks, no dash, colon or
semicolon, and fewer than 35 words. I read 60 of them: 18 are plain sentences,
quoted for their content or for repetition; 13 give an abstract noun a
figurative act; 12 are hard to parse; 11 speak about the argument in words the
patterns miss; 6 are aphorisms ("The work is the work"). The verbs in the second
group are too varied for a list, and the pattern for an abstract subject with a
common verb fires less often on quoted sentences than on others.

## Limits

- LAMP's editors were asked to find seven kinds of fault, cliche and needless
  exposition among them, and three quarters of the texts are fiction. The
  non-fiction is travel, food, advice and memoir, not technical prose.
- LAMP's tail, simile and stock-phrase rates belong to 2024 models. Opus 4.8
  essays have them less often (tails in 6% of sentences against 17%), so
  readers had less to quote.
- HelpSteer3 edits often correct content, so a removed word need not have been
  removed for its style.
- "Named" comes from regular expressions over the answers to the seven questions
  about faults. I read seven matches per code. Dash, contrast, first person and
  semicolon are nearly all right; three-part list, hedge, source and metaphor
  have several wrong ones. Mentions of an opening or a conclusion were mostly
  neutral and are left out.
- "Removed" depends on a word alignment (difflib). Texts that kept less than a
  quarter of their words are left out of the removal rates, not of the net
  change.
- Readers quote what they remember, often a sentence near the start of a
  paragraph (1.5 times the control rate).
- The seven patterns and the word lists were tuned on this half of SlopBench.
