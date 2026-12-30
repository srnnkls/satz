# usage: analyse.py <out dir>   reads shipped.<group>.json and values.<group>.json
import json,sys,os,collections,bisect,re
import numpy as np
O=sys.argv[1]; rng=np.random.default_rng(1)
HI="corrective-antithesis additive-antithesis rather-than postposed-negation concessive-pivot caveat-marker bullet-density em-dash tricolon copula-avoidance participle-tail significance-claim stock-vocabulary abstract-verb disjoint-sentences term-drift word-variety".split()
LO="sentence-rhythm paragraph-rhythm weak-carry".split(); CNT=set(HI[:14])
PRES="salience-flag importance-frame signpost recap-marker stock-validator cleft-antithesis fragment-antithesis countdown challenges-formula".split()
TYPE=None
def load(kind,groups):
    D={}
    for g in groups:
        for x in json.load(open(f"{O}/{kind}.{g}.json")):
            d=D.setdefault((g,os.path.basename(x["path"])),{"hits":collections.Counter()})
            v=x.get("values") or {}
            if x["rule"]=="file-words": d["n"]=list(v.values())[0]
            else:
                d["hits"][x["rule"]]+=1
                if x["rule"] in HI+LO: d[x["rule"]]=next(iter(v.values()))
    return D
def auc(p,n):
    n=np.sort(n); return float(np.mean((np.searchsorted(n,p,"left")+np.searchsorted(n,p,"right"))/2/len(n)))
def ci(p,n,B=300):
    p,n=np.array(p),np.array(n); s=[auc(rng.choice(p,len(p)),rng.choice(n,len(n))) for _ in range(B)]; return np.quantile(s,[.025,.975])
A=["ccnews","xsum","medium"]; SETS=[("PR human",["pr-human"])]+[(f"PR {v}",[f"pr-opus{v}"]) for v in("4.6","4.7","4.8","5","5.5","5.6")]+[("Art human",[f"sd-{a}-human" for a in A]),("Art 5.5",[f"sd-{a}-opus5.5" for a in A]),("Fic human",["sd-writingprompts-human"]),("Fic 5.5",["sd-writingprompts-opus5.5"]),("Book human",["sd-gutenberg-human"]),("Book 5.5",["sd-gutenberg-opus5.5"])]+[(f"Essay {v}",[f"essay-opus{v}"]) for v in("4.8","5","5.5")]+[("RFC+Go",["doc-rfcs","doc-go"])]
S={k:load("shipped",g) for k,g in SETS}; V={k:load("values",g) for k,g in SETS}
names=[k for k,_ in SETS]
print("## A. shipped settings: % of files with 300+ prose words that a density or cohesion rule flags")
L={k:[d for d in S[k].values() if d.get("n",0)>=300] for k in names}
print("rule".ljust(23)," ".join(k.rjust(10) for k in names)); print("files 300+".ljust(23)," ".join(f"{len(L[k])}/{len(S[k])}".rjust(10) for k in names))
row=lambda f:" ".join((f"{100*sum(map(f,L[k]))/max(len(L[k]),1):.1f}").rjust(10) for k in names)
for r in HI+LO+["overrep"]: print(r.ljust(23),row(lambda d:d["hits"][r]>0))
D=set(HI+LO+["overrep"])
print("any density/cohesion".ljust(23),row(lambda d:any(d["hits"][r] for r in D))); print("two or more".ljust(23),row(lambda d:sum(d["hits"][r]>0 for r in D)>=2))
print("\n## B. presence rules: % of files (100+ prose words) with a hit | hits per 100k words")
M={k:[d for d in S[k].values() if d.get("n",0)>=100] for k in names}; print("files".ljust(23)," ".join(str(len(M[k])).rjust(10) for k in names))
for r in PRES: print(r.ljust(23)," ".join(f"{100*sum(d['hits'][r]>0 for d in M[k])/len(M[k]):.1f}|{1e5*sum(d['hits'][r] for d in M[k])/sum(d['n'] for d in M[k]):.0f}".rjust(10) for k in names))
T=sorted({r for k in names for d in S[k].values() for r in d["hits"]}-D-set(PRES)); print("-- typeset: % of files")
for r in T: print(r.ljust(23)," ".join(f"{100*sum(d['hits'][r]>0 for d in M[k])/len(M[k]):.1f}".rjust(10) for k in names))
print("\n## C. values, files with 100+ prose words: AUC (0.5 = no separation; above = Opus more extreme in the direction the rule warns about) [95% CI]")
def val(d,r):
    if r in d: return -d[r] if r in LO else d[r]
    return 0.0 if r in CNT else None
def col(k,r,lo=100): return [x for x in (val(d,r) for d in V[k].values() if d.get("n",0)>=lo) if x is not None]
P=[("PR 4.8","PR human"),("PR 5","PR human"),("PR 5.5","PR human"),("PR 5.6","PR human"),("Art 5.5","Art human"),("Fic 5.5","Fic human"),("Book 5.5","Book human")]
print("rule".ljust(23)," ".join(a.rjust(18) for a,_ in P))
for r in HI+LO:
    out=[]
    for a,b in P:
        p,h=col(a,r),col(b,r)
        if len(h)>3000: h=list(rng.choice(h,3000,replace=False))
        if len(p)<20: out.append("n/a".rjust(18)); continue
        c=ci(p,h); out.append(f"{auc(p,h):.2f} [{c[0]:.2f},{c[1]:.2f}]".rjust(18))
    print(r.ljust(23)," ".join(out))
print("\n## D. mean values (rate per 1,000 words or measure), files with 100+ words")
for r in HI+LO: print(r.ljust(23)," ".join((f"{abs(np.mean(col(k,r))):.2f}" if col(k,r) else "-").rjust(10) for k in names))
