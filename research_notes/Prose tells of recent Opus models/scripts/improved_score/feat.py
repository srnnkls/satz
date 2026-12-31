# counts of words and pairs per text, matched as satz's (word ...) does
import json,glob,os,collections,pickle,re,sys,numpy as np,scipy.sparse as sp; sys.path.insert(0,"../rule"); from feats import doc
from sklearn.feature_extraction.text import CountVectorizer
from concurrent.futures import ProcessPoolExecutor
def load(pat):
    G=collections.defaultdict(list)
    for f in sorted(glob.glob(pat)):
        g=re.sub(r"_\d+$","",os.path.basename(f)[:-7]); s=collections.defaultdict(list)
        for r in json.load(open(f[:-7]+".s.json")): s[r["p"]].append(r["t"])
        G[g]+=[(os.path.basename(r["p"])[:-3],r["n"],s.get(r["p"],[])) for r in json.load(open(f))]
    return G
def vec(a):
    v,x=a; c=CountVectorizer(analyzer=lambda s:doc(s),vocabulary=v,dtype=np.float32); return c.transform(x)
def df(x):
    c=collections.Counter(); [c.update(set(doc(s))) for s in x]; return collections.Counter({k:n for k,n in c.items() if n>3})
if __name__=="__main__":
    T=load("sent/*.n.json"); [T[g].sort(key=lambda r:int(r[0])) for g in T]; al=[r[2] for g in("ai","human") for r in T[g]]
    ch=[al[i:i+2500] for i in range(0,len(al),2500)]
    with ProcessPoolExecutor(3) as e:
        c=collections.Counter(); [c.update(x) for x in e.map(df,ch)]; V=sorted(w for w,n in c.items() if n>=250); print("vocabulary",len(V)); X=sp.vstack(list(e.map(vec,[(V,x) for x in ch]))).tocsr()
        D=load("dev/*.n.json"); old=pickle.load(open("../rule/sent.pkl","rb")); D.update({g:[(os.path.basename(p)[:-3],n,s) for p,n,s in L] for g,L in old.items() if not g.startswith("train")}); M={}
        for g,L in D.items(): M[g]=([r[0] for r in L],np.array([r[1] for r in L],float),sp.vstack(list(e.map(vec,[(V,[r[2] for r in L[i:i+2500]]) for i in range(0,len(L),2500)]))).tocsr())
    pickle.dump((V,X,np.array([r[1] for g in("ai","human") for r in T[g]],float),len(T["ai"]),M),open("feat.pkl","wb")); print(X.shape,{g:len(m[0]) for g,m in M.items()})
