# Leave-one-genre-out: train on Claude 5.5 mirrors vs their human originals in all other genres, test on Opus 5.5 in the genre left out, and on GitHub PRs.
import warnings; warnings.filterwarnings("ignore")
import pyarrow.parquet as pq,pyarrow.compute as pc,pyarrow as pa,numpy as np,collections,glob,re,sys,pickle,os
from concurrent.futures import ProcessPoolExecutor
D="../ds/"; rng=np.random.default_rng(0)
def rows():
    T=[]
    for f in("sd_train","sd_val","sd_test"):
        t=pq.read_table(D+f+".parquet",columns=["doc_id","dataset_id","kind","model","words","text"])
        T+=t.filter(pc.and_(pc.is_in(t["kind"],pa.array([0,1])),pc.greater_equal(t["words"],100))).to_pylist()
    return T
R=rows(); hum={x["doc_id"]:x for x in R if x["kind"]==0}
C=[x for x in R if x["kind"]==1 and x["model"] in("claude-haiku-5-5","claude-sonnet-5-5","claude-opus-5-5") and x["doc_id"] in hum]
print("claude 5.5 mirrors",collections.Counter(x["model"] for x in C),"\nby genre",collections.Counter(x["dataset_id"] for x in C))
G=sorted({x["dataset_id"] for x in C if x["model"]=="claude-opus-5-5"})
ids=set(x["doc_id"] for x in C); per=collections.defaultdict(list)
for x in C: per[x["dataset_id"]].append(x)
for g in per: rng.shuffle(per[g]); per[g]=per[g][:1500]
heldh={g:[x["text"] for x in hum.values() if x["dataset_id"]==g and x["doc_id"] not in ids][:1500] for g in G}
opus={g:[x["text"] for x in C if x["dataset_id"]==g and x["model"]=="claude-opus-5-5"] for g in G}
rd=lambda g:[re.sub(r"```.*?(```|$)"," ",open(f,encoding="utf-8").read(),flags=re.S) for f in sorted(glob.glob(f"../run/corpus/{g}/*.md"))]
prh=rd("pr-human"); pr={v:rd(f"pr-opus{v}") for v in("4.8","5","5.5","5.6")}
L=lambda t:len(t.split())
def match(p,h,K=5):
    b=lambda t:min(L(t)//50,12); B=collections.defaultdict(list); [B[b(t)].append(t) for t in h]; c=collections.Counter(b(t) for t in p); k=min([K]+[len(B[x])/n for x,n in c.items()]); return [t for x,n in c.items() for t in B[x][:int(k*n)]]
def auc(p,n): n=np.sort(n); return np.mean((np.searchsorted(n,p,"left")+np.searchsorted(n,p,"right"))/2/len(n))
def job(a):
    kind,g=a; from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfVectorizer; import scipy.sparse as sp
    tr=[x for h in per for x in per[h] if h!=g]; X=[x["text"] for x in tr]+[hum[x["doc_id"]]["text"] for x in tr]; y=np.r_[np.ones(len(tr)),np.zeros(len(tr))]
    if kind=="embedding":
        from model2vec import StaticModel; m=StaticModel.from_pretrained("m2v"); f=lambda t:m.encode(t); A=f(X)
    else:
        v=TfidfVectorizer(token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z']*\b",sublinear_tf=True,ngram_range=(1,2) if kind=="words+pairs" else (1,1),min_df=20,max_features=120000 if kind=="words+pairs" else 300); A=v.fit_transform(X); f=v.transform
    c=LogisticRegression(C=2,max_iter=400).fit(A,y); s=lambda t:c.decision_function(f(t)); out=[]
    tests=[(g,opus[g],heldh[g])] if g!="none" else [(f"PR {v}",p,match(p,prh)) for v,p in pr.items()]
    for n,p,h in tests: sp_,sh=s(p),s(h); out.append((kind,n,len(p),len(h),auc(sp_,sh),np.mean(sp_>np.quantile(sh,.99))))
    if kind=="words+pairs" and g=="none":
        w=np.array(v.get_feature_names_out()); o=np.argsort(c.coef_[0]); out.append(("top",", ".join(w[o[::-1][:45]]),", ".join(w[o[:30]])))
    return out
if __name__=="__main__":
    J=[(k,g) for k in sys.argv[1].split(",") for g in [x for x in G if len(opus[x])>=30]+["none"]]

    with ProcessPoolExecutor(4) as e: res=[r for o in e.map(job,J) for r in o]
    for r in res:
        print(f"{r[0]:14s} {r[1]:16s} opus {r[2]:4d} human {r[3]:5d}  AUC {r[4]:.3f}  caught at 1% FPR {r[5]:.2f}" if r[0]!="top" else f"-- Claude side: {r[1]}\n-- human side: {r[2]}")
