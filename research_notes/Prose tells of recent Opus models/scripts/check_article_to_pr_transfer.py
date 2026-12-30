# usage: <load-bearing repo>/data/days  <dir with clones of python/peps, rust-lang/rfcs, golang/proposal>  <Graphite term-rates.json>
# Words chosen ONLY from Graphite's web articles, scored on GitHub PRs (Claude vs human PRs, one per author) and on human design docs.
import sys,glob,re,json,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from practitioner_plain_verb_density import auc
from check_same_genre_and_heldout import one
from multiprocessing import Pool
T=json.load(open(sys.argv[3])); O=("claude-opus-4-6","claude-opus-5","claude-opus-5-5")
U=[x for x in T if re.fullmatch(r"[a-z]+",x["term"]) and x["human"]>0]
r=lambda x,m:x[m]/x["human"]
S=[v for v in "stays holds carries keeps reads names asks leaves gains sees sits lands matters belongs".split()]
D={x["term"]:x for x in U}
print("-s verbs, articles, ratio to human (pooled):",{m:round(sum(D[v][m] for v in S)/sum(D[v]["human"] for v in S),1) for m in O})
print("per verb Opus 5 / 5.5:"," ".join(f"{v} {r(D[v],O[1]):.1f}/{r(D[v],O[2]):.1f}" for v in S+["says","only","every","never","nothing"]))
stable=[x["term"] for x in U if min(r(x,m) for m in O)>=4 and min(x[m] for m in O)>=.002]
new=[x["term"] for x in U if min(r(x,m) for m in O[1:])>=4 and min(x[m] for m in O[1:])>=.002]
print("terms",len(U),"| >=4x in 4.6, 5 and 5.5:",len(stable),"| >=4x in 5 and 5.5:",len(new)); print(" ".join(sorted(stable)))
L={"-s verbs (14)":set(S),"stable list":set(stable),"-s verbs + stable":set(S)|set(stable)}
fs=[f for f in sorted(glob.glob(sys.argv[1]+"/*.jsonl")) if f[-16:-9]<="2025-03" or f[-16:-9]>="2026-02"]
G=collections.defaultdict(dict)
with Pool(4) as p:
    for o in p.imap(one,fs,8):
        for g,a,n,_,_,c in o: G[g].setdefault(a,(n,c))
W=re.compile(r"[a-z][a-z'’-]*"); docs=[]
for g,lim in(("peps/peps/pep-*.rst",680),("rfcs/text/*.md",3000),("proposal/design/*.md",50000)):
    for f in glob.glob(sys.argv[2]+"/"+g):
        m=re.search(r"(\d+)",os.path.basename(f))
        if not m or not 0<int(m[1])<=lim: continue
        t=open(f,errors="ignore").read(); t=re.sub(r"(?s)```.*?(?:```|$)"," ",t); t=re.sub(r"(?m)^(?: {3,}|\t).*$"," ",t); w=W.findall(re.sub(r"``[^`]*``|`[^`\n]*`"," X ",t).lower())
        if len(w)>=300: docs.append((len(w),collections.Counter(w)))
for k,l in L.items():
    f=lambda x:1000*sum(x[1][w] for w in l)/x[0]
    h=[f(x) for x in G["human"].values()]; th=sorted(h)[int(.99*len(h))]; d=sorted(map(f,docs))
    print(f"{k}: human PR p99 {th:.1f}; human docs median {d[len(d)//2]:.1f} p99 {d[int(.99*len(d))]:.1f} (n={len(d)})")
    for g in("Opus 4.6","Opus 4.7","Opus 4.8","Opus 5","Opus 5.5","Opus 5.6"):
        v=[f(x) for x in G[g].values()]; print(f"   {g} n={len(v)} AUC {auc(v,h):.3f} TPR@1%FP {sum(x>th for x in v)/len(v):.2f}")
