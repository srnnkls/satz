# do the grammar passages, alone and added to the eight marks, agree with readers? open half of SlopBench, Slop Index, clean-up commits
from lock import *
R2=pickle.load(open("gmarks.pkl","rb")); G=["acting","consequence","absent","unmet","own","cleft","verdict"]
for n,F_ in(("m",FM_),("si",FSI),("dp",FD)):
    d=pd.DataFrame(R2[n]).T.reindex(F_.index).fillna(0); 
    for k in G: F_[k]=1000*d[k]/F_.w
V={**{k:[k] for k in G},"eight":S8,"eight+acting":S8+["acting"],"eight+conseq":S8+["consequence"],"eight+absent":S8+["absent"],"eight+unmet":S8+["unmet"],"eight+act+cons":S8+G[:2],"eight+act+cons+abs":S8+G[:3],"eight+four":S8+G[:4],"eight+cleft+verdict":S8+G[5:],"eight+act+cons+cl+ve":S8+["acting","consequence","cleft","verdict"],"eight+all but unmet":S8+["acting","consequence","absent","own","cleft","verdict"],"eight+seven":S8+G,"six (no unmet)":["acting","consequence","absent","own","cleft","verdict"]}
rg=np.random.default_rng(1); T=sb.group.unique(); by={g:x for g,x in sb.groupby("group")}; bs=[pd.concat([by[g] for g in rg.choice(T,len(T))]) for _ in range(150)]
print("essay pairs",len(sb),"tasks",len(T),"equal length",len(sn),"| index pairs of similar length",len(mn),"| commits",len(dp))
for n,c in V.items():
    d=t(FD,c).loc[dp.a].to_numpy()-t(FD,c).loc[dp.b].to_numpy(); s=t(FM_,c); b=[acc(s,q) for q in bs]
    print(f"{n:22s} essays {acc(s,sb):.3f} [{np.quantile(b,.025):.2f},{np.quantile(b,.975):.2f}] equal {acc(s,sn):.3f} | models {mod(c):.2f} pairs {acc(t(FSI,c),mn):.3f} | doc edits fewer/more {(d>1e-9).sum()}/{(d<-1e-9).sum()}")
