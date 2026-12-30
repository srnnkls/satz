# Paired technical documents

Run in one working directory that holds `../ds`, `../human`, `../run` and `../learned` from the other script folders.

1. `fetch_manuals.py`: documentation pages from 19 Python packages released in 2020 and 2021.
2. `briefs.py`: picks 40 human documents (Rust RFCs below number 3200, Go proposals, PEPs from before 2022, manual pages) and writes `briefs.json` with title, headings, key terms, code names and length.
3. Opus wrote one document per brief without seeing the original. The texts are not in this repository.
4. `fit_and_edits.py`: fits the Claude score, saves it and tests it on AI-edited text.
5. `mix.py`: compares training on Haiku with training on Opus and Sonnet, and scores public Opus 5.5 answers.
6. `fpr.py`: false alarms on all human documents.
7. `score_pairs.py` and `rules_pairs.sh`: the pairs, scored by the learned score and by our rules.
