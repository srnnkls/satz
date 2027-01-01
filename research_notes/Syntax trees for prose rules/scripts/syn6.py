# what carries over from wild documents to texts from one brief; each classifier of syn2 on the pairs, and made-up compounds there
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,collections,numpy as np,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"vend"); import syn2 as S2, nmod as M; from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction import DictVectorizer; from scipy.sparse import diags; from multiprocessing import Pool
low=lambda s:[(a,b.lower(),c,d,e,(h if h<len(s) else i)) for i,(a,b,c,d,e,h) in enumerate(s)]
P=pickle.load(open("gram/parsed.pkl","rb")); P2=pickle.load(open("gram/parsed2.pkl","rb")); P.update({k:v for k,v in P2.items() if k not in P})
def docs(g): D=collections.defaultdict(list); [D[x[0]].append(low(x[3])) for x in P[g] if len(x[3])>=6]; return D
def nopunct(c): return {q:v for q,v in c.items() if "punct" not in q and "PUNCT" not in q and not any(ch in q for ch in "—–;:()") }
def ff(a): return S2.f(a)
def comp(S):
    n=sum(map(len,S)); o=set()
    for s in S:
        for i,t in enumerate(s):
            if t[4]=="compound" and t[2]=="NOUN" and i+1<len(s) and t[5]==i+1 and s[i+1][2]=="NOUN":
                x,y=t[0].lower(),s[i+1][0].lower(); ys=M.sing(y)
                if x.isalpha() and y.isalpha() and M.p.get((x,y),0)+M.p.get((x,ys if ys!=y else y+"s"),0)==0 and min(M.h[x]+M.X[x]+M.Y[x],M.h[y]+M.X[y]+M.Y[y])>=300: o.add((x,y))
    return 1000*len(o)/n,o
if __name__=="__main__":
    O=pickle.load(open("vend/syn1.pkl","rb")); g=np.array([a[0] for a,S in O]); h=np.array([a[2] for a,S in O]); A,B=docs("pair-human"),docs("pair-opus"); N=[("h",d,S) for d,S in A.items()]+[("o",d,S) for d,S in B.items()]; yy=np.array([x[0]=="o" for x in N]); co=sorted(set(A)&set(B))
    other={k:docs(k) for k in("fresh-humanbefore2022","fresh-OpusFable5x","fresh-Opus4x")}
    with Pool(4) as p:
        for n in S2.V:
            X=p.map(ff,[(n,S) for a,S in O],chunksize=40); Z=p.map(ff,[(n,x[2]) for x in N],chunksize=8); W={k:p.map(ff,[(n,S) for S in D.values()],chunksize=20) for k,D in other.items()}
            for pu in(False,True):
                if pu: X2=[nopunct(x) for x in X]; Z2=[nopunct(x) for x in Z]; W2={k:[nopunct(x) for x in v] for k,v in W.items()}
                else: X2,Z2,W2=X,Z,W
                tr=np.where(np.isin(g,["human","praised","proposal","C4","C5"]))[0]; df=collections.Counter(q for i in tr for q in X2[i]); keep={q for q,c in df.items() if c>=15}; dv=DictVectorizer(); T=dv.fit_transform([{q:v for q,v in X2[i].items() if q in keep} for i in tr]); mu=np.asarray(T.mean(0)).ravel(); sd=np.sqrt(np.asarray(T.multiply(T).mean(0)).ravel()-mu**2)+.1; D=diags(1/sd)
                m=LogisticRegression(C=3e-4,max_iter=300,class_weight="balanced").fit(T@D,np.isin(g[tr],["C4","C5"])); s=m.decision_function(dv.transform(Z2)@D); q=dict(zip([(x[0],x[1]) for x in N],s)); w={k:m.decision_function(dv.transform(v)@D) for k,v in W2.items()}
                print(f"{n:26s}{'no punctuation' if pu else '':15s} pairs AUC {roc_auc_score(yy,s):.2f}, Opus higher in {sum(q['o',d]>q['h',d] for d in co)} of {len(co)} | other wild documents:"," ".join(f"{k[6:]} {roc_auc_score([0]*len(w['fresh-humanbefore2022'])+[1]*len(w[k]),np.r_[w['fresh-humanbefore2022'],w[k]]):.3f}" for k in("fresh-Opus4x","fresh-OpusFable5x")),"| Opus from briefs called a model:",f"{100*np.mean(s[yy]>0):.0f}%, humans {100*np.mean(s[~yy]>0):.0f}%",flush=True)
    a={d:comp(S) for d,S in A.items()}; b={d:comp(S) for d,S in B.items()}; print("compounds nobody uses, per 1,000 words, from one brief: human",round(np.mean([v[0] for v in a.values()]),2),"Opus",round(np.mean([v[0] for v in b.values()]),2),"AUC",round(roc_auc_score([0]*len(a)+[1]*len(b),[v[0] for v in a.values()]+[v[0] for v in b.values()]),2),"Opus higher in",sum(b[d][0]>a[d][0] for d in co),"of",len(co))
    print("  wild, same measure:",{k[6:]:round(np.mean([comp(S)[0] for S in D.values()]),2) for k,D in other.items()}); print("  Opus:",", ".join(" ".join(x) for v in list(b.values())[:14] for x in sorted(v[1])[:3]))
