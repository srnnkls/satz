# Coordinator checks on the density-score claim (own measurements, 2026-12-30)

These take precedence over the AUC figures in `practitioner_rules_and_lexicons.md` where they differ. Unpublished, not peer-reviewed. Scripts: `scripts/check_*.py`, `scripts/pr_rates_by_author.py`. Data: load-bearing PR corpus (GitHub PR descriptions), Graphite's per-term file for web articles, PEPs / Rust RFCs / Go proposals in the pre-LLM range, the Clark et al. sample documents.

"Density score" = 15 short verbs (stays, holds, carries, keeps, reads, says, names, refuses, asks, leaves, gains, sees, sits, lands, survives) + absolutes (nothing, every, never, only, still, already, whole) + ", so the ..." clauses, per 1,000 words.

## 1. Same genre, length-matched: the score holds within PR descriptions
Claude PRs against human PRs of January to March 2025, one PR per author, at least 100 words. The researcher's published comparison was against design docs, which mixes genre with authorship.

| Version | PRs | AUC, all human PRs | AUC, length-matched | TPR at 1% FPR, length-matched |
|---|---|---|---|---|
| Opus 4.6 | 38 | .72 | .71 | .11 |
| Opus 4.7 | 77 | .87 | .87 | .27 |
| Opus 4.8 | 118 | .88 | .88 | .35 |
| Opus 5 | 141 | .96 | .97 | .73 |
| Opus 5.5 | 299 | .95 | .96 | .65 |
| Opus 5.6 | 42 | .96 | .97 | .69 |

Caveats: the score was designed after looking at this corpus; human PRs are from early 2025 and Claude PRs from 2026, so period and project mix also differ; people may have edited the Claude PRs.

## 2. Words picked on half the authors, scored on the other half
25 words picked automatically by document-frequency log-odds, attribution words ("claude", "opus", "session" and so on) removed, two-fold over authors.
- Opus 5: AUC .93 / .93, TPR at 1% FPR .62 / .59. The same words on Opus 5.5: .90 / .91, TPR .37 / .36.
- Opus 5.5: AUC .96 / .94, TPR .63 / .58. The same words on Opus 5: .94 / .93, TPR .54 / .52.
- Picked in both halves. Opus 5: carries, carry, five, gate, guard, holds, measured, reads, recorded, says, silently, stays. Opus 5.5: agent, alone, covers, holds, keeps, leaves, opens, plus, reads, recorded, refused, says, stay, stays, unchanged, writes.
- A first run without the attribution filter gave .98 to .99 for Opus 5.5. That was leakage; do not quote it.

## 3. Transfer between genres: verbs carry over, content words do not
Graphite web articles, ratio to human articles:
- 14 third-person verbs pooled (stays, holds, carries, keeps, reads, names, asks, leaves, gains, sees, sits, lands, matters, belongs): 3.1x (Opus 4.6), 5.7x (Opus 5), 4.8x (Opus 5.5).
- Per verb, Opus 5 / 5.5: matters 15.4/13.4, carries 14.0/7.5, sits 10.8/5.1, belongs 9.5/6.0, reads 6.9/2.0, keeps 6.6/7.9, stays 5.7/5.9, asks 4.9/3.3, lands 4.2/1.8, holds 3.6/3.4, gains 2.3/2.3, sees 2.3/2.8, names 2.1/1.9, leaves 1.9/1.8.
- Two members of the density score reverse in articles: "says" 0.4/0.3 and "only" 0.7/0.8. "never" (1.8/1.0) and "nothing" (2.8/0.9) are at the human rate in Opus 5.5. "every" 2.3/2.2.

Scored on PRs (human PRs as baseline):

| Word list | Opus 4.6 | 4.7 | 4.8 | 5 | 5.5 | 5.6 |
|---|---|---|---|---|---|---|
| 14 verbs, AUC | .59 | .70 | .70 | .84 | .85 | .90 |
| 14 verbs, TPR at 1% FPR | .05 | .14 | .14 | .23 | .22 | .19 |
| 101 words at 4x human or more in Opus 4.6, 5 and 5.5 articles, AUC | .57 | .63 | .63 | .80 | .63 | .63 |
| same, TPR at 1% FPR | 0 | .01 | 0 | 0 | 0 | 0 |

So a lexicon derived from articles does not work on developer prose; the verb habit appears in both genres. The verb list itself came from the PR corpus (minus says, refuses, survives; plus matters and belongs from our `abstract-verb` rule); its elevation in articles is independent evidence.

## 4. Thresholds in the genre the linter targets
- Density score on whole human documents of at least 300 words: PEPs (474) median 5.7, p99 19.7; Rust RFCs (428) median 6.3, p99 23.5; Go proposals (81) median 6.8, p99 27.2.
- 14 verbs on the same documents (990 with 300 words or more after cleaning): median 0.4, p99 9.4 per 1,000 words.
- Clark et al. sample, pooled density score: Opus 5 essays 14.2, chat 11.9, coding replies 21.4; Opus 5.5 essays 11.6, chat 11.4, coding replies 22.5 (12, 12 and 6 documents each). About twice the human design-doc median, yet below the human p99. One p99 rule would not flag a typical Opus essay.
- No Opus-written design docs or READMEs were tested. That is the open question for the linter.

## 5. Version jumps in PRs (author-level bootstrap)
See the check paragraph in `corpora_and_baselines.md`: "rather than" 2.86 per 1,000 words in Opus 5 PRs against 0.45 (4.8) and 0.25 (5.5); em dashes 9.13 (5) against 0.72 (5.5).

## 6. Field guide source check
Anthropic's Opus 5.5 post attributes "40% less verbose" to Box, a customer ("In our evaluations ... its answers were 40% less verbose without losing accuracy"). The guide's section 9 gives it as Anthropic's own evaluation. Read at https://www.anthropic.com/claude-opus-5-5.
