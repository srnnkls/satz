import collections,pickle,pandas as pd; from lib import *
W=pd.read_pickle("real_w.pkl"); W=W[W.g.isin(NAMED)]; R=["bare-section","split-heading","single-step","stacked-callout","invented-domain"]
R=[r for r in R if r in W]; print(len(W),(W.w>=300).sum()); 
for r in R: print(r,"all pages",round(100*(W[r]>0).mean(),1),"mean over projects",round(100*(W[r]>0).groupby(W.g).mean().mean(),1),"held-out",round(100*(W[W.half=="test"][r]>0).mean(),1))
print(W.groupby("g").size().to_dict())
