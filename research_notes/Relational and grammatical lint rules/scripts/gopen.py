from gread import *
X=pd.read_pickle("X.pkl"); sc=X.score.reindex(FM_.index); G3=S8+["acting","consequence","absent"]
for nm,q in(("OPEN",P[(P.set=="slopbench")&~P.sealed]),("RESERVED",P[(P.set=="slopbench")&P.sealed])):
    q=q[q.a.isin(FM_.index)&q.b.isin(FM_.index)]; print(nm,len(q))
    for n,c,L in(("eight>=10",S8,10),("three>=11",G3,11),("four>=12",S8+G[:4],12)):
        s=t(FM_,c); y=((sc>40)&(s>=L)).astype(float); print(f"  {n:10s} rate agrees {acc(s,q):.3f} | yes/no {acc(y,q):.3f} | reports rejected {y.loc[q.a].mean():.2f} preferred {y.loc[q.b].mean():.2f}")
