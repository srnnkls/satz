import os
# how the readers' marks depend on similarity to the sentence before, by bin, within strata of both lengths
import pickle,re,collections,numpy as np,pandas as pd,sys
S=os.environ["WORK"]+"/"; from parse import clean; from rel import emb,cont
R=[]
for h in("dev","test"):
    T=pd.read_pickle(S+f"praise/rd/sq_{h}/sent.pkl"); T["t"]=T.sent.str.strip(); T["q"]=T.nc>0
    T["items"]=T["items"].map(lambda x:tuple(x) if x else ()); T["cr"]=T.cr.map(lambda x:tuple(x) if x else ())
    lab=T.groupby(["eid","para","pos","t"]).agg(q=("q","max"),w=("words","max"),n=("n","max"),it=("items","sum"),cr=("cr","sum")).reset_index(); E=emb([clean(x) for x in lab.t])
    for i in range(1,len(lab)):
        a,b=lab.iloc[i-1],lab.iloc[i]
        if a.eid==b.eid and a.para==b.para and b.pos==a.pos+1: R.append((h,b.q,b.w,a.w,float(E[i]@E[i-1]),b.pos==b.n-1,b.it,b.cr,a.t,b.t,a.q))
D=pd.DataFrame(R,columns="h q w pw cos last it cr a b aq".split()); D["bin"]=pd.cut(D.cos,[-1,.05,.1,.15,.2,.3,.4,.5,1]); print(D.groupby("bin").agg(n=("q","size"),quoted=("q","mean"),w=("w","mean"),pw=("pw","mean")).round(3))
D["ws"]=pd.cut(D.w,[0,8,14,20,26,99]).astype(str); D["low"]=D.cos<.05; print(D.groupby(["ws","h","low"]).q.agg(["mean","size"]).round(3).to_string())
c=collections.Counter(x for r in D[(D.cos<.05)&D.q].itertuples() for x in set(r.cr)); c2=collections.Counter(x for r in D[(D.cos>=.05)&D.q].itertuples() for x in set(r.cr)); n1,n2=((D.cos<.05)&D.q).sum(),((D.cos>=.05)&D.q).sum()
print("criteria, share of quoted: low vs rest",[(x,round(c[x]/n1,2),round(c2[x]/n2,2)) for x,_ in (c+c2).most_common(12)])
for r in D[(D.cos<.05)&D.q].sample(16,random_state=2).itertuples(): print(f" {r.cos:.2f} {set(r.cr)}\n   A {r.a[:170]}\n   B {r.b[:170]}")
