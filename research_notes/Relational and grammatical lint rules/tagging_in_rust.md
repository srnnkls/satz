# Is a grammar tagger worth its cost in satz?

Checked 2026-12-31. `[R]` read in the original (repository, file or paper), `[S]` seen only as a search extract, `[own]` measured here on one thread of a 2.1 GHz Xeon. Accuracy is the share of tokens with the right Universal POS tag, given gold tokens. Test sets are the UD English treebanks EWT (web), GUM (mixed genres), GENTLE (unusual genres) and CTeTex (software requirements).

**Short answer: not now.** The constructions that hold in the same-brief pairs are already found with a determiner, a word list and the `-s` of the verb ([measurements](measurements.md)). A tagger is cheap enough (about 0.45 MB, 0.5 µs per token), but its typical mistake in documentation is the one that makes such rules wrong. The [recommendation](#recommendation) says what would change this and what to build then.

## Which taggers and parsers can Rust use today?

### Takeaway

No crate I found is small, accurate and permissive at once. Harper's tagger is fast but weak; `enmorph` is accurate, but large and share-alike.

### Cited Findings

| Candidate | Accuracy | Size | Speed | Licence: code / model | State |
|---|---|---|---|---|---|
| [harper-brill](https://github.com/Automattic/harper/tree/master/harper-brill) [R] | EWT 87.8, GUM 88.6 [own] | 660 KB JSON | 0.5–0.65 µs/token [own] | Apache-2.0 / training data not stated | active |
| [enmorph](https://github.com/SergeyShk/enMorph) [R] | EWT 95.05, GUM 96.04, GENTLE 90.39, published | dictionary crate 6.7 MB | 9.0 µs/word [own] | MIT / CC BY-SA 4.0 | first release 2026-12-20, one author |
| [ensyntax](https://github.com/SergeyShk/enSyntax) (parser) [R] | UAS / LAS on EWT 89.3 / 86.8, published, gold words | 3.0 MB model file | 41 µs/word after tagging [own] | MIT / CC BY-SA 4.0 | as above |
| [prose v3](https://github.com/jdkato/prose) (Go, used by Vale) [R] | 93.57 on EWT, published, Penn tags | 4.3 MB | 0.69 µs/token [own] | MIT / data listed as CC BY-SA 4.0 and permissive docs | active |
| [nlprule](https://github.com/bminixhofer/nlprule) [R] | none published | 7.2 MB gzipped | not measured | MIT or Apache-2.0 / LGPL-2.1 | last commit February 2022 |
| [spacy-rs](https://github.com/DaniilPak/spacy-rs) [R] | claims output identical to `en_core_web_sm` | weights not bundled | claims 29,000 tokens/s, one document at a time | MIT / MIT | 0.1.0, November 2026 |
| [rust-bert](https://github.com/guillaume-be/rust-bert) [R] | not checked | needs the C++ libtorch | not measured | Apache-2.0 | last release September 2024 |

- Harper's tagger leaves 5–6% of the tokens in EWT and GUM untagged. If untagged nouns count as right, it reaches 92.0 on both [own]. `harper-pos-utils` always pulls in the neural library `burn` ([manifest](https://github.com/Automattic/harper/blob/master/harper-pos-utils/Cargo.toml)) [R].
- `postagger` ships the GPL-3 text and `viterbi_pos_tagger` is GPL-3.0-or-later. `udpipe-rs` binds a C++ library [R]. `rustling` (MIT) has a perceptron tagger [S]; I saw no English model in its README.

### Inferences

- satz's `deny.toml` does not allow CC-BY-SA-4.0, so `cargo deny` should reject `enmorph-dict-en`. I did not run it.

### Gaps

- Harper does not name its training treebank. If it holds EWT or GUM, my figures for it are too high.

## What would our own tagger reach?

### Takeaway

An averaged perceptron needs no dependencies and trains in seconds. Without share-alike data it gets 94.6 on GUM from 446 KB. On terse documentation it still reads present-tense verbs as plural nouns.

### Cited Findings: accuracy and size [own]

24 tags: Universal POS, with verbs split by form and plural nouns marked. Scored as Universal POS.

| Training data | Size | EWT | GUM | GENTLE | Held-out docs* | satz sample† |
|---|---|---|---|---|---|---|
| **docs + 2× CC BY written GUM + word classes** | **446 KB** | **91.2** | **94.6** | **89.1** | **98.0** | **93.3** |
| the same, pruned harder | 216 KB | 90.6 | 94.3 | 88.4 | 97.8 | 92.0 |
| the same as the first, without word classes | 468 KB | 90.2 | 93.8 | 87.9 | 97.8 | 91.8 |
| EWT + open GUM (share-alike), no word classes | ~612 KB | 94.6 | 95.4 | 89.0 | 93.3 | 91.3 |
| *most frequent tag + suffix rules, 17 tags, EWT + open GUM* | – | 89.1 | 89.5 | 84.6 | – | – |

\* Agreement with the teacher model, not truth.
† 550 tokens from satz's docs, corrected by one annotator (me) from this kind of tagger's output. Differences under about 2 points mean nothing, and the figure favours these models.

- "docs" are the Rust Book (MIT or Apache-2.0), the Prometheus docs (Apache-2.0) and the React docs (CC BY 4.0), tagged by spaCy's `en_core_web_lg` (MIT). prose does the same, for the same reason ([script](https://github.com/jdkato/prose/blob/v3/tag/lang/silver/build.sh)) [R].
- "Word classes" say whether a word can be a noun, verb, adjective or adverb. They come from Harper's Apache-2.0 dictionary and are **not** in the sizes above.
- **Speed:** satz's 33 docs (45,632 tokens) take 22–26 ms, or 0.7–0.8 ms per file. Tokenization is not included.

### Cited Findings: what goes wrong

- Taggers with 97–98% on newspaper text get 57.6–74.0% on a set of hard noun-verb cases ([Elkahky et al. 2018](https://aclanthology.org/D18-1277/)) [R]. Stanza averages 94.5 on English treebanks and gets 87.0 on software requirements ([Hassert et al. 2021](https://aclanthology.org/2021.udw-1.5/)) [R].
- On satz's docs `CODE names a pattern` and `satz prints the same` lose their verb [own]:
  - **Sentence without a verb:** 23 of the first 44 findings had a finite verb.
  - **Four nouns in a row:** about 9 of 12 findings hid a verb, as in "Effort level changes style".
  - `enmorph`, the more accurate tagger, made the same mistakes.
- A guard helps the verbless rule. If no word may be a verb in 10% or more of its training uses, precision is 100 on GUM and 95 on EWT, and recall falls to 71 and 56. In satz's docs, 8 of 28 findings were still wrong, not counting citations [own].

### Cited Findings: licences of training data

- **EWT** is CC BY-SA 4.0 ([README](https://github.com/UniversalDependencies/UD_English-EWT)) [R].
- **GUM** is CC BY-NC-SA 4.0 as a whole. Its annotations are CC BY 4.0, and its texts differ by genre: news, interviews, academic, court and textbooks are CC BY, speeches public domain, and other genres share-alike or non-commercial ([GUM licence](https://github.com/amir-zeldes/gum/blob/master/LICENSE.md), [UD licence](https://github.com/UniversalDependencies/UD_English-GUM/blob/master/LICENSE.txt)) [R]. Textbooks are listed as OpenStax, but 3 of the 11 training texts come from other sites, so check each text's own licence.
- **Does share-alike reach a trained model?** Creative Commons' cautious guidance says a publicly shared model based on such content would take the same licence, and that its licences apply only where copyright permission is needed ([guidance](https://creativecommons.org/using-cc-licensed-works-for-ai-training-2/)) [S]. enSyntax calls its model an adaptation and ships it under CC BY-SA 4.0 ([notice](https://github.com/SergeyShk/enSyntax/blob/master/LICENSE-MODEL.txt)) [R].

### Gaps

- I found no public gold set of Markdown documentation.
- Not built: a compact table of word classes (my guess is 0.1–0.2 MB) and a tokenizer for satz. I did not check where Harper's word list came from.
- None of this is legal advice.

## Is a dependency parser worth it?

### Takeaway

No. It finds subjects and objects better than tag patterns do, at about seven times the tagger's time. The measurements also show no use for it: the constructions that need a parse do not hold in the pairs.

### Cited Findings

Greedy transition parser with a perceptron, written for this test, on predicted tags [own]. UAS is 83.4 on EWT and 82.6 on GUM with a model of about 1.8 MB, at 3.6–4 µs/token. On CTeTex the best model gets 70.2.

Precision / recall against the gold trees, with the largest model (7.2 MB):

| Relation | Tag pattern, EWT | Tag pattern, GUM | Parser, EWT | Parser, GUM |
|---|---|---|---|---|
| adjective of a noun | 83 / 74 | 85 / 72 | 86 / 83 | 86 / 85 |
| subject of a verb | 83 / 75 | 84 / 73 | 90 / 91 | 89 / 86 |
| object | 68 / 72 | 72 / 72 | 81 / 89 | 83 / 86 |
| root | 74 / 74 | 78 / 78 | 84 / 88 | 79 / 85 |

About half of the ", …ing" matches are not participle clauses of the main verb in the trees; many are "including …" or "depending on …".

### Inferences

- A subject pattern that is right 5 times in 6 can support a rate per file. It is weak support for a finding on one sentence.

## How do other linters write such rules, and what goes wrong?

### Takeaway

They use token sequences with a word or a tag per position. Precision comes from exceptions, and the riskiest rules are off or opt-in.

### Cited Findings

- **Vale** `sequence` rules list tokens with `pattern`, `tag` or `upos`, `negate`, `skip` and `target`. A literal rules a rule out before the tagger runs ([source](https://github.com/vale-cli/vale/blob/v3/internal/check/sequence.go)) [R]. In nine style repositories I cloned, two rules use it.
- **Harper's Weir** writes tags as capitals: `expr main DET NOUN`, with `!X`, `~X` and `<a, b>` for exceptions ([docs](https://github.com/Automattic/harper/blob/master/docs/weir.md)) [R]. 24 of its 366 rule files name NOUN, ADJ or VERB.
- **LanguageTool** has 5,572 English grammar rules and 9,168 antipatterns by my count. In its [style file](https://github.com/languagetool-org/languagetool/blob/master/languagetool-language-modules/en/src/main/resources/org/languagetool/rules/en/style.xml), "Four nouns in a row" is opt-in, has nine antipatterns and refuses any noun with another possible tag. `PASSIVE_VOICE` is off by default, as is `SENTENCE_FRAGMENT` in the grammar file [R].
- **False alarms:** LanguageTool's three-noun rule fired on "rapture means no" ([forum](https://forum.languagetool.org/t/en-false-positive-3-nouns-for-rapture-means-no/3838)) [S]. Harper's "adjective of a" rule fired on "The light of a star", because each word carries every tag the dictionary allows ([issue 1089](https://github.com/Automattic/harper/issues/1089)) [R]. Both are noun confusions like those above.

### Inferences: syntax for satz, if a tagger comes

**A. Tags as slots in phrase tables.** Upper case is a tag, lower case stays a table. No new form, but no handle on the matched word.

```yaml
data:
  contrast: ["{ADJ} {NOUN}, not {ADJ} {NOUN}"]
  stack: ["{NOUN!} {NOUN!} {NOUN!} {NOUN!}"]   # nouns that are rarely verbs
  tail: [", {VERB.ing}"]
```

**B. A relation as a value.** The variables join and print as usual, and a parser could answer it later. Each relation has to be built in.

```sq
(sentence :prose (subject ?noun ?verb) @m) @s
(row :table "act" :value ?verb)
```

**C. Words as nodes.** The most general form, but it adds a node per word and clashes with the `(word …)` value.

```sq
(sentence (word :tag "ADJ") . (word :tag "NOUN"))
```

A can run as one regex over text with a tag character after each word. On satz's docs four such patterns took 5–18 µs per 1,000 tokens each [own]. `contrast`, in a slightly wider form, matched nothing there, so its yield is unknown.

### Gaps

- `docs.vale.sh` was blocked. I did not study CQL or Tregex, and have no counts of false-alarm reports per rule.

## Recommendation

**Do not add a tagger or a parser now.** The [notes on syntax trees](../Syntax%20trees%20for%20prose%20rules/notes.md) take the question up again.

- The three constructions that hold in the pairs need neither, and `std/grammar` ships them for 3 ms per file ([measurements](measurements.md)).
- Of the rules asked for, verbless sentences and noun stacks are the ones the tagger gets wrong most often in documentation. Verbless sentences were 2.5% against 0% in the pairs, the wrong way round.
- I tested no tag-based rule on the human and Opus documents. "Adjective + noun, not adjective + noun" and noun stacks are therefore open, not refuted.

**What could change this:** `acting-thing` misses plural subjects and past tenses. The parsed version found 33% of the Opus documents in the pairs, and the shipped rule finds 15%. Part of that gap may come from tags, part from different verb lists and limits. spaCy's tags with the shipped verb list later showed that 34 of the 56% of Opus 5's documents are found by the determiner and `-s` alone, and that plural subjects and subjects without a determiner add most of the rest ([measurements](measurements.md#what-it-misses-without-a-parser)).

**If it does, build our own averaged perceptron:**

| | Own tagger | Runner-up: `enmorph` |
|---|---|---|
| Accuracy EWT / GUM / GENTLE | 91.2 / 94.6 / 89.1 [own] | 95.1 / 96.0 / 90.4, published |
| Size | 446 KB plus the word-class table | 6.7 MB crate |
| Speed | about 0.5 µs/token | 9 µs/word |
| Licence | attribution notices | MIT code, CC BY-SA 4.0 data |

Train it on permissive docs and GUM's CC BY and public-domain written genres, without EWT. Tag only when an enabled rule needs it. Add syntax A first, then B for subjects.

**Risks then:** verbs read as nouns in terse documentation; a tokenizer that must split as the training data does; a stand-in for code spans, which `:prose` leaves out; and a licence view that rests on the stated licences only.

The trainer and the parser are not in the repository.
