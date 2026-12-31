from banv import V,J,W,oJ,oW
from common import *
import sys; sys.path[:0]=["../wild","../rule"]; from neutral import sentences; from feats import doc; from sklearn.feature_extraction.text import CountVectorizer
me=json.load(open("meta_test.json")); seen=set(); T=[];Y=[]
for d in me:
    c=d["credit"]; y=1 if c.startswith("claude") and d["period"]=="2025-26" else 0 if c=="none" and d["period"] in("-2014","2015-18","2019-22","2022-24") else None
    if d["kind"]!="doc" or y is None or (d["repo"],y) in seen: continue
    col,a=d["name"].split("+"); o=[];k=0
    for s in sentences(open(f"../wild/{col}/{a}.md").read()):
        o.append(s); k+=len(s.split())
        if k>=250: break
    if k>=250: seen.add((d["repo"],y)); T.append(o); Y.append(y)
Y=np.array(Y); A=CountVectorizer(analyzer=lambda s:doc(s),vocabulary=list(V)).transform(T).astype(np.float32).tocsr(); n=np.array([sum(len(s.split()) for s in t) for t in T]); a=np.asarray((A[:,J]>0)@W).ravel(); b=np.asarray(rate(A,n)[:,oJ]@oW).ravel(); auc=lambda p,q:float(np.mean([(x>q).mean()+(x==q).mean()/2 for x in p]))
print("250 words of plain sentences, sealed half: Claude",sum(Y==1),"human",sum(Y==0))
for k,s in(("new",a),("old",b)): h=s[Y==0]; print(k,"AUC",round(auc(s[Y==1],h),3),"above 20:",f"{np.mean(s[Y==1]>20):.1%} {np.mean(h>20):.1%}","caught at the human 99th percentile",f"{np.mean(s[Y==1]>np.quantile(h,.99)):.1%}")
rng=np.random.default_rng(1); fr=np.asarray((A[:,J]>0).mean(0)).ravel(); o=np.argsort(fr); g=[]
for _ in range(1000):
    q=W.copy()
    for i in range(0,len(o),25): k=o[i:i+25]; q[k]=W[rng.permutation(k)]
    z=np.asarray((A[:,J]>0)@q).ravel(); g.append(auc(z[Y==1],z[Y==0]))
print("shuffled weights: AUC median",round(np.median(g),2),"largest",round(max(g),2))
