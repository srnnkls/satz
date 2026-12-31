# The improved word score

Run in one working directory next to `../ds` (slop-detect-dataset-v6), `../learned`, `../run`, `../rule` and `../wild` from the other script folders, with satz built at `../target/release/satz`.

1. `pick.py`: training pairs from 18 models with their human originals, without the test originals.
2. `q.sh`, `qd.sh`: satz's own sentences and word counts, one folder at a time. Folders hold up to 700 short or 150 long texts because of satz's combination limit.
3. `feat.py`: counts of words and pairs, matched as `(word …)` matches them. `common.py` loads them and defines the dev groups and the report.
4. `base.py`: the first rule on the dev groups. `fit.py`: training mix, list size, damping. `pres.py`, `var.py`, `unit.py`: each word counted once per text; filters, regularisation, rounded weights.
5. `../form_leaks/collect.py` on 2,800 new repositories, then `split.py` (half for training, half sealed, by owner) and `nfeat.py`.
6. `dom.py`: how much weight the repository documents get. `size.py`: final size. `limit.py`: limit and shortest length; writes `final_v2.pkl`, the weights in `std/ai-text`.
7. `sealed.py`: both rules on the sealed half, run once after the weights and the limit were fixed. `plain.py`: the same on plain sentences, with shuffled weights. `banv.py`: projects that ban AI text. `tab.py`: figures for `docs/rules.md`.
