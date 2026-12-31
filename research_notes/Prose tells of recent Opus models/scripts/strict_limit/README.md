# The strict limit

Run in one working directory next to `../v2` (the files of `improved_score/`), `../rule`, `../learned` and satz built at `../target/release/satz`.

1. `sources.txt`: the downloads, into `dl/` and `git/`.
2. `seen.py`: starts of the texts used earlier. `make.py . <source>`: cuts, filters and splits one source into `text/mine` and `text/sealed`. Run it once per source, in any order.
3. `q.sh <folder>`: satz's sentences and word counts. `feat3.py`: which listed words each text holds; writes `mine.pkl` and `sealed.pkl`.
4. `now.py`: the 1,000-word model on the open half.
5. `hard.py`: the fit with extra human texts, judged on the other part of the open half (`SWAP=1` swaps the parts). `var3.py`, `var4.py`, `var5.py`: hard texts, equal weight, list size, damping.
6. `freeze.py`: the final weights `final_v3.pkl` and the limits, written to `frozen.json`.
7. `open_sealed.py`: the sealed half, run once.
8. `recall.py`, `groups.py`, `deflt.py`, `figures.py`: what is caught, by group. `eqc.py`: satz's scores against the model's.

`../satz_rule/write_module.py final_v3.pkl crates/satz/std/ai-text.md` writes the module.
