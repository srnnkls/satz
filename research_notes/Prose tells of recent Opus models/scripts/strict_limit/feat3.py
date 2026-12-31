# counts of the v2 vocabulary for every new human text
import json,glob,os,re,pickle,sys,collections,numpy as np,scipy.sparse as sp; sys.path.insert(0,"../rule"); from feats import doc
from concurrent.futures import ProcessPoolExecutor
V=[str(v) for v in pickle.load(open("../v2/feat.pkl","rb"))[0]]; ix={v:i for i,v in enumerate(V)}
def one(f):
    s=collections.defaultdict(list); [s[r["p"]].append(r["t"]) for r in json.load(open(f[:-7]+".s.json"))]; half,rest=os.path.basename(f)[:-7].split("+"); src,dom,_=rest.split("_"); R=[];I=[];P=[0]
    for r in json.load(open(f)):
        n=int(float(r["n"]))
        if n<100: continue
        k=sorted({ix[g] for g in doc(s.get(r["p"],[])) if g in ix}); I+=k; P.append(len(I)); R.append((half,src,dom,os.path.basename(r["p"])[:-3],n))
    return R,np.array(I,np.int32),np.array(P)
if __name__=="__main__":
    F=sorted(glob.glob("sent/*.n.json")); R=[];X=[]
    with ProcessPoolExecutor(4) as e:
        for r,i,p in e.map(one,F,chunksize=4): R+=r; X.append(sp.csr_matrix((np.ones(len(i),np.float32),i,p),shape=(len(p)-1,len(V))))
    X=sp.vstack(X).tocsr(); half=np.array([r[0] for r in R])
    for h in("mine","sealed"): k=np.where(half==h)[0]; pickle.dump(([R[i][1:] for i in k],X[k]),open(f"{h}.pkl","wb")); print(h,len(k),"words",sum(R[i][4] for i in k))
