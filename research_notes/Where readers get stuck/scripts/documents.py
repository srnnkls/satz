# documents in which a reader got stuck against documents that were commented for other reasons
import pickle,collections,numpy as np,sys; from sklearn.metrics import roc_auc_score
C=pickle.load(open("kept.pkl","rb")); R,L=pickle.load(open("feat.pkl","rb")); X=[];y=[];F=[k for k in next(iter(R.values()))[0] if k not in("words",)]; lab=[]
for c in C:
    f=[x for u,x in zip(c["U"],R[c["id"]]) if u["new"]]; w=sum(x["words"] for x in f)
    if w<120: continue
    d={k:(np.average([x[k] for x in f],weights=[x["words"] for x in f]) if k in("meanz","depth","maxdist","noverb") else 100*sum(x[k] for x in f)/w) for k in F}
    d["share"]=sum(x["unnamed"] for x in f)/max(1,sum(x["unnamed"]+x["named"] for x in f)); d["senlen"]=w/len(f); d["size"]=w; X.append(d); y.append(c["kind"]!="other"); lab.append(c["kind"])
y=np.array(y); lab=np.array(lab); print(y.sum(),"documents with a stuck reader,",(~y).sum(),"with other comments"); o=[]
for k in X[0]:
    v=np.array([d[k] for d in X]); a=roc_auc_score(y,v); se=np.sqrt(1/12*(1/y.sum()+1/(~y).sum())); t=roc_auc_score(y[(lab!="S")],v[lab!="S"]); o.append((abs(a-.5)/se,f"{k:9} {np.median(v[y]):8.2f} {np.median(v[~y]):8.2f}   ranks higher {100*a:.0f}% of the time (terms only {100*t:.0f}%)  z {(a-.5)/se:+.1f}"))
for z,l in sorted(o,reverse=True)[:16]: print(l)
print([l for z,l in o if l.startswith("share")])
