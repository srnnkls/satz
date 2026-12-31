import os,sys,numpy as np,pandas as pd; S=os.environ["WORK"]+"/"
X=pd.read_pickle(S+"gram/comb.pkl"); X=X[X.w>=300].copy(); H="acting-thing trailing-so absent-subject unmet-noun".split(); r=lambda c:1000*X[c].sum(axis=1)/X.w
X["eight"]=X.marks; X["eight+three"]=X.marks+r(H[:3]); X["eight+four"]=X.marks+r(H)
A={"set as before (2022 or earlier, proposals, READMEs, dev)":X.g.isin(["fresh-humanbefore2022","dev-docs-human","dev-readme-human","dev-repo-human"]),"same, both halves":X.g.isin(["fresh-humanbefore2022"]+[h+"-"+k for h in("dev","test") for k in("docs-human","readme-human","repo-human")]),"praised":X.g.str.startswith("p-")}
for n,s in A.items(): print(f"{n:58s} n={s.sum():5d} 95% below:",{m:round(X[s][m].quantile(.95),1) for m in("eight","eight+three","eight+four")}," share over 10/12/13:",{m:[round(100*(X[s][m]>=L).mean(),1) for L in(10,12,13)] for m in("eight","eight+three","eight+four")})
if len(sys.argv)>1:
    for g in("fresh-OpusFable5x","fresh-Opus4x","fresh-humanbefore2022","test-repo-opus5","test-repo-opus4","test-pr-opus5","pair-opus","pair-human"):
        x=X[X.g==g]; print(f"{g:24s} {len(x):4d} "+" ".join(f"{m}>={L}: {100*((x.score>40)&(x[m]>=L)).mean():.1f}" for m,L in(("eight",10),("eight+three",11),("eight+three",12),("eight+four",12),("eight+four",13))))
    hu=X[X.g.str.contains("human")|X.g.str.startswith("p-")]; print("all human and praised files",len(hu),"score>40:",int((hu.score>40).sum()),"reported eight+four>=12:",int(((hu.score>40)&(hu["eight+four"]>=12)).sum()),"eight>=10:",int(((hu.score>40)&(hu.eight>=10)).sum()))
