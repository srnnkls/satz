from gread import *
X=pd.read_pickle("X.pkl"); lw=X.logw; G3=S8+["acting","consequence","absent"]
for nm,q in(("OPEN",P[(P.set=="slopbench")&~P.sealed]),("RESERVED",P[(P.set=="slopbench")&P.sealed])):
    q=q[q.a.isin(FM_.index)&q.b.isin(FM_.index)].reset_index(drop=True); eq=q[np.abs(lw.loc[q.a].to_numpy()-lw.loc[q.b].to_numpy())<=.25]; T=q.group.unique(); by={g:x for g,x in q.groupby("group")}; rg=np.random.default_rng(5)
    for n,c in(("eight",S8),("eleven",G3)):
        s=t(FM_,c); b=[acc(s,pd.concat([by[g] for g in rg.choice(T,len(T))])) for _ in range(300)]; print(f"{nm} {n:7s} {acc(s,q):.3f} [{np.quantile(b,.025):.2f},{np.quantile(b,.975):.2f}] n={len(q)} equal {acc(s,eq):.3f} n={len(eq)} | index {acc(t(FSI,c),mn):.3f}")
