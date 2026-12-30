# Is the learned score a Claude score or a "fluent prose" score? Imports data and helpers from logo.py; trains on Claude 5.5 mirrors in all genres except PRs and docs.
import sys; job_id=sys.argv[1]; sys.argv=["logo.py","x"]
from logo import *
import gc,logo
for g in per: per[g]=per[g][:700]
need={x['doc_id'] for g in per for x in per[g]}
hum={k:v for k,v in hum.items() if k in need}; logo.R=logo.C=logo.hum=R=C=None; gc.collect()
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfVectorizer,CountVectorizer; import scipy.sparse as sp
TOK=r"(?u)\b[a-zA-Z][a-zA-Z']*\b"; nq=lambda t:t.replace("\u2019","'")
def prose(t):
    t=re.sub(r"<!--.*?-->"," ",t,flags=re.S); out=[l for l in t.split("\n") if l.strip() and not re.match(r"\s*([#>|]|[-*+]\s|\d+[.)]\s|\[.\])",l)]
    return re.sub(r"`[^`]*`|https?://\S+"," ","\n".join(out))
def chunks(t,n=200):
    w=prose(t).split(); return [" ".join(w[i:i+n]) for i in range(n,len(w)-n,n*3)][:3]   # up to 3 passages from the middle of each document
docs={"RFC passages":[c for t in rd("doc-rfcs") for c in chunks(t)],"Go proposal passages":[c for t in rd("doc-go") for c in chunks(t)]}
ess={v:rd(f"essay-opus{v}") for v in("4.8","5","5.5")}
def train_set(skip=()):
    tr=[x for h in per if h not in skip for x in per[h]]; return [nq(x["text"]) for x in tr]+[nq(hum[x["doc_id"]]["text"]) for x in tr],np.r_[np.ones(len(tr)),np.zeros(len(tr))]
q=lambda s,p:float(np.quantile(s,p))
if job_id=="never":
    X,y=train_set(); v=TfidfVectorizer(token_pattern=TOK,sublinear_tf=True,ngram_range=(1,2),min_df=20,max_features=120000); A=v.fit_transform(X); c=LogisticRegression(C=2,max_iter=400).fit(A,y)
    s=lambda T:c.decision_function(v.transform([nq(t) for t in T])); keep=lambda T,n=60:[t for t in T if L(t)>=n]
    HU={"human PR, whole":prh,"human PR, prose only":keep(map(prose,prh)),**docs}
    OP={**{f"PR {k}, whole":p for k,p in pr.items()},**{f"PR {k}, prose only":keep(map(prose,p)) for k,p in pr.items()},**{f"essay {k}":p for k,p in ess.items()}}
    SH={k:s(p) for k,p in HU.items()}; SO={k:s(p) for k,p in OP.items()}; pool=np.concatenate([s(heldh[g][:400]) for g in G])
    print("score of human sets: n, median, 99th percentile, share above the general limit (99th pct of held-out human articles, fiction, papers)"); T=q(pool,.99); print(f"  general limit {T:.2f}")
    for k,x in SH.items(): print(f"  {k:24s} {len(x):5d} {np.median(x):6.2f} {q(x,.99):6.2f}  {np.mean(x>T):.3f}")
    print("Opus sets: n, median, share caught | general limit | limit = 1% FPR on RFC passages | 1% on Go passages | 1% on human PR of same form")
    for k,x in SO.items(): print(f"  {k:24s} {len(x):5d} {np.median(x):6.2f} | {np.mean(x>T):.2f} | {np.mean(x>q(SH['RFC passages'],.99)):.2f} | {np.mean(x>q(SH['Go proposal passages'],.99)):.2f} | {np.mean(x>q(SH['human PR, prose only' if 'prose' in k else 'human PR, whole'],.99)):.2f}")
    # same length as the passages: first 200 prose words of PRs that have them
    for k in("5","5.5"):
        p=[" ".join(prose(t).split()[:200]) for t in pr[k]]; p=[t for t in p if L(t)>=150]; h=[" ".join(prose(t).split()[:200]) for t in prh]; h=[t for t in h if L(t)>=150]; x,z=s(p),s(h); r=SH["RFC passages"]
        print(f"  PR {k}, 150-200 prose words: n {len(p)} vs human PR n {len(h)}: AUC {auc(x,z):.3f}, caught {np.mean(x>q(z,.99)):.2f} | vs RFC passages AUC {auc(x,r):.3f}, caught {np.mean(x>q(r,.99)):.2f}")

if job_id=="S":
    tk=re.compile(TOK); fs=lambda A,n:sp.csr_matrix(sp.diags(1000/np.maximum(n,1))@A).sqrt(); cnt=lambda T:np.array([len(tk.findall(t)) for t in T])
    def fit(skip,Ns):
        X,y=train_set(skip); v=CountVectorizer(token_pattern=TOK,ngram_range=(1,2),min_df=40,max_features=20000); A=v.fit_transform(X).tocsr().astype(np.float32); B=fs(A,cnt(X)); del X
        c=LogisticRegression(C=.05,max_iter=300).fit(B,y); sd=np.sqrt(np.asarray(B.power(2).mean(0)).ravel()-np.asarray(B.mean(0)).ravel()**2); od=np.argsort(-np.abs(c.coef_[0])*sd); out={}
        for N in Ns:
            idx=od[:N]; c2=LogisticRegression(C=1,max_iter=500).fit(B[:,idx],y); w=np.array(v.get_feature_names_out())[idx]; o=np.argsort(c2.coef_[0])
            def s(T,idx=idx,c2=c2): T=[nq(t) for t in T]; return c2.decision_function(fs(v.transform(T).tocsr().astype(np.float32),cnt(T))[:,idx])
            out[N]=(s,w[o[::-1]],w[o])
        return out
    Ns=(50,150,500,2000); r={N:[] for N in Ns}
    for g in("ccnews","medium","arxiv","xsum"):
        for N,(s,_,_) in fit((g,),Ns).items(): a,b=s(opus[g]),s(heldh[g]); r[N].append(f"{g} {auc(a,b):.2f}/{np.mean(a>q(b,.99)):.2f}")
    for N,(s,up,dn) in fit((),Ns).items():
        R_=s(docs["RFC passages"]); T=q(np.concatenate([s(heldh[g][:400]) for g in G]),.99)
        for k in("5","5.5","5.6"): a,b=s(pr[k]),s(match(pr[k],prh)); r[N].append(f"PR {k} {auc(a,b):.2f}/{np.mean(a>q(b,.99)):.2f} (general limit {np.mean(a>T):.2f})")
        r[N].append(f"human PR above general limit {np.mean(s(prh)>T):.3f}, RFC {np.mean(R_>T):.3f}"); print(f"{N} words and pairs, AUC/caught at 1% FPR:"," | ".join(r[N]))
        if N==150: print("  more in Claude:",", ".join(up[:70])); print("  more in people:",", ".join(dn[:50]))
