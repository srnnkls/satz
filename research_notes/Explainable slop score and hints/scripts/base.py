import os
import pandas as pd,numpy as np,hashlib
M=os.environ["WORK"]+"/m/"; X=pd.read_pickle(M+"X.pkl"); P=pd.read_pickle(M+"pairs.pkl"); P=P[P.a.isin(X.index)&P.b.isin(X.index)].reset_index(drop=True)
ev=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
P["sealed"]=(P.set=="slopbench")&~P.group.map(ev); P["close"]=(P.na/P.nb).between(.8,1.25); P["tr"]=P.group.map(lambda g:int(hashlib.sha1(("t"+g).encode()).hexdigest(),16)%5!=0)
S={}
for s in("slopbench","lamp","hs3-edit","hs3-pref","arena"):
    q=P[(P.set==s)&~P.sealed]
    if s=="hs3-pref": q=q[q.writing==True]
    if s!="slopbench": q=q[q.close]
    S[s]=q
def acc(v,q,w=None):
    d=v.loc[q.a].to_numpy()-v.loc[q.b].to_numpy(); w=q.w.to_numpy() if w is None else w; h=np.where(d>1e-9,1.,np.where(d<-1e-9,0.,.5)); return (h*w).sum()/w.sum()
if __name__=="__main__":
    marks=X.packed+X.interrupted+X.item60+X.cell25+X.additive; Y=X.assign(marks=marks,slop_rule=((X.score>40)&(marks>=2)).astype(float),length=X.logw)
    print("pairs",{s:len(q) for s,q in S.items()}); T=pd.DataFrame({s:{c:acc(Y[c],q) for c in Y} for s,q in S.items()}); T["mean"]=T.mean(axis=1)
    print("share of pairs in which the worse text has more of it (.5 = no use)"); print(T.loc[["slop_rule","marks","score","length"]].round(3).to_string()); T=T.drop(["slop_rule","marks"]); T["agree"]=(np.sign(T[list(S)]-.5).sum(axis=1)); print(T.sort_values("slopbench",ascending=False).round(2).to_string())
