import os,pandas as pd; S=os.environ["WORK"]+"/"; X=pd.read_pickle(S+"gram/comb.pkl"); X=X[X.w>=300]; H="acting-thing trailing-so absent-subject unmet-noun".split()
R=pd.DataFrame({h:1000*X[h]/X.w for h in H}).assign(marks=X.marks,g=X.g); print(R[R.g.str.contains("^dev|fresh")].groupby("g").mean().round(2).to_string())
r=lambda c:1000*X[c].sum(axis=1)/X.w; a,b=X.marks+r(H[:3]),X.marks+r(H)
for g in("dev-web-human","dev-wiki-human","dev-paper-human","dev-lampnf-pre","dev-lampnf-post"): s=X.g==g; print(g,"n",s.sum(),"eight>=10",round(100*(X.marks[s]>=10).mean(),1),"three>=11",round(100*(a[s]>=11).mean(),1),"four>=12",round(100*(b[s]>=12).mean(),1))
