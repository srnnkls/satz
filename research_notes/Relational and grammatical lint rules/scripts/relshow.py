import pickle,numpy as np,collections
R=pickle.load(open("rel.pkl","rb")); K={"human":[g for g in R if "human" in g],"praised":[g for g in R if g[:2]=="p-"],"opus4":[g for g in R if "pus4" in g],"o5 dev":["dev-repo-opus5","fresh-OpusFable5x"],"o5 test":["test-repo-opus5"]}
V=lambda k,m:np.array([v for g in K[k] for d in R[g].values() for v,_ in d.get(m,[])])
for m,ts in {"adj-cos":(.6,.7,.8,.85),"adj-new":(-1,),"last-first-cos":(.6,.7,.8),"last-max-cos":(.7,.8),"item-item-max":(.7,.8,.9),"para-earlier-max":(.8,.9),"end-begin-cos":(.6,.8),"heading-first-cos":(.5,.7),"neg-then-pos":(.5,),"short-last":(.5,),"bare-last":(.5,),"heading-unused":(.5,),"heading-parroted":(.5,)}.items():
    print(f"{m:18s}",*[f"{k}: n={len(V(k,m)):5d} mean={V(k,m).mean():.3f} "+" ".join(f">{t}:{100*(V(k,m)>t).mean():.1f}%" for t in ts)+" |" for k in K])
