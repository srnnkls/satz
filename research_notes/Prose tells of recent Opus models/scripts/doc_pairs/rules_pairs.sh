B=../target/release/satz; for s in opus human; do rm -rf lint_$s; mkdir lint_$s; for f in pairs/opus/*.md; do cp pairs/$s/$(basename $f) lint_$s/; done; $B lint --config ../run/shipped.toml --format json --values lint_$s > lint_$s.json 2>lint_$s.err; done
python3 - <<'PY'
import json,collections,os
R={}
for s in("opus","human"):
    c=collections.defaultdict(set); n={}
    for x in json.load(open(f"lint_{s}.json")):
        f=os.path.basename(x["path"])
        if x["rule"]=="file-words": n[f]=list(x["values"].values())[0]
        else: c[x["rule"]].add(f)
    R[s]=(c,n)
T={"bold-emphasis","bold-run-in-head","caps-emphasis","dash-substitute","ellipsis","heading-period","long-emphasis","range-hyphen","spaced-em-dash","stacked-emphasis","stacked-marks"}
N=len(os.listdir("lint_opus")); print("files",N,"| 300+ prose words: opus",sum(v>=300 for v in R["opus"][1].values()),"human",sum(v>=300 for v in R["human"][1].values()))
for k in sorted(set(R["opus"][0])|set(R["human"][0]),key=lambda k:-len(R["opus"][0][k])): print(f"  {k:24s} opus {len(R['opus'][0][k]):3d}  human {len(R['human'][0][k]):3d}{'  (typeset)' if k in T else ''}")
for s in R: print(s,"any std/prose or std/cohesion rule:",len(set().union(*[v for k,v in R[s][0].items() if k not in T])),"of",N)
PY
