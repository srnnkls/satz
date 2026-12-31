# The learned score as a satz rule

Run in one working directory next to `../more`, `../learned` and `../run` from the other script folders, with satz built at `../target/release/satz`.

1. `dump.py`: writes every text as a file under `text/`, group by group. Large groups were then copied into folders of 330 to 2,000 files (`text2/`, `text3/`), because one query over a whole group exceeds satz's combination limit.
2. `q.sh` and `q4.sh`, one folder at a time: satz's own word counts and sentences. `q4.sh` binds each sentence's `:node`; without it, `satz query` prints two identical sentences of a file once.
3. `load4.py`, `build.py` (with `feats.py`): sentences to counts of words and pairs, matched as `(word …)` matches them.
4. `final.py 0`: the short lists and their test on other genres.
5. `write_module.py <weights> <path>`: writes `crates/satz/std/ai-text.md`. It now takes the weights of `../improved_score/`.
6. `l.sh`, one folder at a time, then `check.py`: the shipped rule on every group, compared with the model file by file.
