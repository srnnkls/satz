import sys,json,collections,re,os
# usage: analyse_matched.py <out dir> <corpus dir>
CORPUS=sys.argv[2]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"analyse.py")).read())
import numpy as np,warnings; warnings.filterwarnings('ignore')
R=HI+LO
print("## E. PRs, human sample matched to the Opus length distribution (25-word bins to 300, then 100), AUC")
b_=lambda n:int(n//25) if n<300 else 12+int((n-300)//100)
hb=collections.defaultdict(list)
for d in V["PR human"].values():
    if d.get("n",0)>=100: hb[b_(d["n"])].append(d)
def matched(k,seed=1,K=3):
    # K human PRs per Opus PR in every length bin, never the same human PR twice; Opus PRs without enough humans of their length are dropped
    r=np.random.default_rng(seed); B=collections.defaultdict(list); P=[]; H=[]
    for d in V[k].values():
        if d.get("n",0)>=100: B[b_(d["n"])].append(d)
    for b,ds in B.items():
        m=min(len(ds),len(hb[b])//K); P+=[ds[i] for i in r.choice(len(ds),m,replace=False)]; H+=[hb[b][i] for i in r.choice(len(hb[b]),m*K,replace=False)] if m else []
    return P,H
vs=("PR 4.8","PR 5","PR 5.5","PR 5.6"); MM={k:matched(k) for k in vs}
print("rule".ljust(23)," ".join(f"{k} n={len(MM[k][0])}".rjust(18) for k in vs))
for r in R:
    o=[]
    for k in vs:
        P,H=MM[k]; p=[x for x in(val(d,r) for d in P) if x is not None]; h=[x for x in(val(d,r) for d in H) if x is not None]
        c=ci(p,h,200); o.append(f"{auc(p,h):.2f} [{c[0]:.2f},{c[1]:.2f}]".rjust(18))
    print(r.ljust(23)," ".join(o))
print("\n## F. articles, paired: Opus above its own human original / below / tie (100+ words both sides)")
def pair(ds):
    out=[]
    for a in ds:
        H={f:d for (g,f),d in load("values",[f"sd-{a}-human"]).items()}; O5={f:d for (g,f),d in load("values",[f"sd-{a}-opus5.5"]).items()}
        out+=[(H[f],O5[f]) for f in H if f in O5 and min(H[f].get("n",0),O5[f].get("n",0))>=100]
    return out
PA=pair(A)
for r in R:
    q=[(val(h,r),val(o,r)) for h,o in PA]; q=[(a,b) for a,b in q if a is not None and b is not None]
    print(r.ljust(23),f"{sum(b>a for a,b in q):4d} {sum(b<a for a,b in q):4d} {sum(a==b for a,b in q):4d}")
print("\n## G. pooled score over the 20 rule values (logistic regression)")
from sklearn.linear_model import LogisticRegression; from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline; from sklearn.impute import SimpleImputer; from sklearn.model_selection import cross_val_predict,StratifiedKFold
def X(D,rs): return np.array([[np.nan if val(d,r) is None else val(d,r) for r in rs] for d in D],float)
def rep(name,sp,sh):
    th=np.quantile(sh,.99); print(f"  {name:58s} AUC {auc(sp,sh):.3f}  caught at 1% FPR {np.mean(sp>th):.2f}")
mk=lambda:make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),LogisticRegression(C=.3,class_weight="balanced",max_iter=2000))
hp=[h for h,_ in PA]; op=[o for _,o in PA]
for label,rs in(("all 20 rules",R),("without em-dash and bullet-density",[r for r in R if r not in("em-dash","bullet-density")]),("cohesion rules + sentence/paragraph rhythm only",["disjoint-sentences","term-drift","word-variety","weak-carry","sentence-rhythm","paragraph-rhythm"])):
    print(label,"| human n:",{k:len(MM[k][1]) for k in ("PR 5","PR 5.5")})
    for k in("PR 5","PR 5.5"):
        P,H=MM[k]; x=np.vstack([X(P,rs),X(H,rs)]); y=np.r_[np.ones(len(P)),np.zeros(len(H))]
        s=cross_val_predict(mk(),x,y,cv=StratifiedKFold(5,shuffle=True,random_state=1),method="decision_function"); rep(f"{k}, 5-fold",s[y==1],s[y==0])
        m=mk().fit(x,y); k2="PR 5.5" if k=="PR 5" else "PR 5"; P2,H2=MM[k2]; rep(f"  trained on {k}, tested on {k2}",m.decision_function(X(P2,rs)),m.decision_function(X(H2,rs))); rep(f"  trained on {k}, tested on articles 5.5",m.decision_function(X(op,rs)),m.decision_function(X(hp,rs)))
    x=np.vstack([X(op,rs),X(hp,rs)]); y=np.r_[np.ones(len(op)),np.zeros(len(hp))]
    s=cross_val_predict(mk(),x,y,cv=StratifiedKFold(5,shuffle=True,random_state=1),method="decision_function"); rep("articles 5.5, 5-fold",s[y==1],s[y==0])
    m=mk().fit(x,y); P2,H2=MM["PR 5.5"]; rep("  trained on articles 5.5, tested on PR 5.5",m.decision_function(X(P2,rs)),m.decision_function(X(H2,rs)))
print("\n## H. share of files above the human 99th percentile of the same genre, one rule at a time (PRs length-matched)")
for r in R:
    o=[]
    for k in vs:
        P,H=MM[k]; h=[x for x in(val(d,r) for d in H) if x is not None]; p=[x for x in(val(d,r) for d in P) if x is not None]; o.append(f"{np.mean(np.array(p)>np.quantile(h,.99)):.2f}".rjust(8))
    print(r.ljust(23)," ".join(o))

print("\n## I. layout of the paired articles: paragraphs per 100 words, human / Opus 5.5")
for a in A:
    q=lambda g:np.mean([len([p for p in re.split(r"\n\s*\n",open(f"{CORPUS}/{g}/{f}").read()) if p.strip()])*100/max(len(open(f"{CORPUS}/{g}/{f}").read().split()),1) for f in os.listdir(f"{CORPUS}/{g}")]); print("  ",a,f"{q(f'sd-{a}-human'):.2f} / {q(f'sd-{a}-opus5.5'):.2f}")
