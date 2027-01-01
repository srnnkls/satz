# do the grammar passages, alone and added to the eight marks, agree with readers? open half of SlopBench, Slop Index, clean-up commits
from lock import *
R2=pickle.load(open("nmarks.pkl","rb")); R1=pickle.load(open("gmarks.pkl","rb")); G=[k for k in next(iter(R2["m"].values())) if k!="w"]
for n,F_ in(("m",FM_),("si",FSI),("dp",FD)):
    d=pd.DataFrame(R2[n]).T.reindex(F_.index).fillna(0); 
    for k in G: F_[k]=1000*d[k]/F_.w
    d1=pd.DataFrame(R1[n]).T.reindex(F_.index).fillna(0)
    for a,b in(("_a","acting"),("_c","consequence"),("_b","absent")): F_[a]=1000*d1[b]/F_.w
E=[k for k in S8 if k!="denied"]+["denied2","_a","_c","_b"]
V={**{k:[k] for k in G},"eleven":S8+["_a","_c","_b"],"eleven, never":E,**{"+"+"+".join(c):E+list(c) for c in(("joined",),("imaged",),("that",),("unchanged",),("joined","imaged"),("joined","imaged","that"),("imaged","that"))}}
rg=np.random.default_rng(1); T=sb.group.unique(); by={g:x for g,x in sb.groupby("group")}; bs=[pd.concat([by[g] for g in rg.choice(T,len(T))]) for _ in range(150)]
print("essay pairs",len(sb),"tasks",len(T),"equal length",len(sn),"| index pairs of similar length",len(mn),"| commits",len(dp))
for n,c in V.items():
    d=t(FD,c).loc[dp.a].to_numpy()-t(FD,c).loc[dp.b].to_numpy(); s=t(FM_,c); b=[acc(s,q) for q in bs]
    print(f"{n:22s} essays {acc(s,sb):.3f} [{np.quantile(b,.025):.2f},{np.quantile(b,.975):.2f}] equal {acc(s,sn):.3f} | models {mod(c):.2f} pairs {acc(t(FSI,c),mn):.3f} | doc edits fewer/more {(d>1e-9).sum()}/{(d<-1e-9).sum()}")
