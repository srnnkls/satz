from fread import *
X=pd.read_pickle("X.pkl"); lw=X.logw; G3=["coloned","dashed","negated","announced","interrupted","long","longp","denied2","_a","_c","_b"]; sc=X.score if "score" in X else None
for nm,q in(("OPEN",P[(P.set=="slopbench")&~P.sealed]),("RESERVED",P[(P.set=="slopbench")&P.sealed])):
    q=q[q.a.isin(FM_.index)&q.b.isin(FM_.index)].reset_index(drop=True); eq=q[np.abs(lw.loc[q.a].to_numpy()-lw.loc[q.b].to_numpy())<=.25]; T=q.group.unique(); by={g:x for g,x in q.groupby("group")}; rg=np.random.default_rng(5)
    for n,c in(("eleven",G3),("+imaged",G3+["imaged"]),("+joined",G3+["joined"]),("imaged",["imaged"]),("joined",["joined"]),("that",["that"]),("unchanged",["unchanged"])):
        s=t(FM_,c); b=[acc(s,pd.concat([by[g] for g in rg.choice(T,len(T))])) for _ in range(200)]; f=lambda ids:100*(s.loc[ids]>=11).mean()
        print(f"{nm} {n:9s} {acc(s,q):.3f} [{np.quantile(b,.025):.2f},{np.quantile(b,.975):.2f}] n={len(q)} equal {acc(s,eq):.3f} n={len(eq)} | over 11 marks: disliked {f(q.a.unique()):.0f}% preferred {f(q.b.unique()):.0f}%")
