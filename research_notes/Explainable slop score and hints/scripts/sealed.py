import sys; half=sys.argv[1]
from lock import *; from base import P; import subprocess,json,os
q=P[(P.set=="slopbench")&(P.sealed==(half=="sealed"))].reset_index(drop=True); q=q[q.a.isin(FM_.index)&q.b.isin(FM_.index)].reset_index(drop=True); X=pd.read_pickle("X.pkl"); lw=X.logw; sc=X.score
v={"old rule's marks":t(FM_,["packed","interrupted"]),"new marks":t(FM_,S8),"wording score":sc,"length":lw}
n8=t(FM_,S8); old=pd.read_pickle("oldmarks.pkl") if os.path.exists("oldmarks.pkl") else None
v["old rule, yes or no"]=((sc>40)&(X.packed+X.interrupted+X.item60+X.cell25+X.additive>=2)).astype(float); v["new rule, yes or no"]=((sc>40)&(n8.reindex(sc.index).fillna(0)>=10)).astype(float)
rg=np.random.default_rng(5); T=q.group.unique(); by={g:x for g,x in q.groupby("group")}
eq=q[np.abs(lw.loc[q.a].to_numpy()-lw.loc[q.b].to_numpy())<=.25]; print(half,"pairs",len(q),"tasks",len(T),"pairs of equal length",len(eq))
for n,s in v.items():
    b=[acc(s,pd.concat([by[g] for g in rg.choice(T,len(T))])) for _ in range(400)]; print(f"{n:22s} agrees with readers {acc(s,q):.3f} [{np.quantile(b,.025):.2f}, {np.quantile(b,.975):.2f}]  equal length {acc(s,eq):.3f}")
print("reported by the new rule: rejected",round(v["new rule, yes or no"].loc[q.a].mean(),2),"preferred",round(v["new rule, yes or no"].loc[q.b].mean(),2),"| old rule: rejected",round(v["old rule, yes or no"].loc[q.a].mean(),2),"preferred",round(v["old rule, yes or no"].loc[q.b].mean(),2))
print("marks per 1,000 words, median: rejected",round(n8.loc[q.a].median(),1),"preferred",round(n8.loc[q.b].median(),1))
