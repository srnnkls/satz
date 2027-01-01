import pandas as pd,numpy as np
X=pd.read_pickle("slopvar.pkl"); X=X[X.w>=300].copy(); b=["coloned","dashed","negated","denied","announced","interrupted","long","longp","acting","consequence","absent"]; r=lambda c:1000*X[c].sum(axis=1)/X.w
V={"eleven":b,"+imaged":b+["imaged"],"+joined":b+["joined"],"+unchanging":b+["unchanging"],"+imaged+joined":b+["imaged","joined"],"+all three":b+["imaged","joined","unchanging"]}
hu=X.g.str.contains("human")|X.g.str.startswith("p-"); cal=X.g.isin(["fresh-humanbefore2022","dev-docs-human","dev-readme-human","dev-repo-human"])
for n,c in V.items():
    m=r(c); L=round(m[cal].quantile(.95)*2)/2
    for l in sorted({L,11.0,np.ceil(L)}):
        f=(X.score>40)&(m>=l); print(f"{n:16s} 95% of human below {m[cal].quantile(.95):5.2f} | limit {l:4.1f} human reported {int(f[hu].sum())}/{int(hu.sum())} (wording alone {int((X.score>40)[hu].sum())}) |"," ".join(f"{g.replace('test-','')}:{100*f[X.g==g].mean():.0f}" for g in("fresh-OpusFable5x","fresh-Opus4x","test-repo-opus5","test-repo-opus4","test-pr-opus5","pair-opus","pair-human")))
