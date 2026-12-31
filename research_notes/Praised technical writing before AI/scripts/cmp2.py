import pickle,numpy as np,pandas as pd,warnings,sys; warnings.filterwarnings("ignore")
R=pickle.load(open("feat.pkl","rb")); G=pickle.load(open("genre.pkl","rb"))
D={g:pd.DataFrame(v).T for g,v in R.items()}
for g in list(D):
    try: bad=set(pickle.load(open(f"overlap_{g}.pkl","rb")))
    except Exception: bad=set()
    D[g]=D[g][~D[g].index.isin(bad)]
P=pd.DataFrame({g[2:]:d.mean() for g,d in D.items() if g[:2]=="p-" and d._w.sum()>=2000}).T
def grp(gs,kinds): return pd.concat([D[g][[G.get((g,i)) in kinds for i in D[g].index]] for g in gs])
hu,o5,o4=["dev-repo-human","fresh-humanbefore2022"],["dev-repo-opus5","fresh-OpusFable5x"],["dev-repo-opus4","fresh-Opus4x"]
X={"human guide":grp(hu,["guide"]),"human readme":grp(hu,["readme"]),"opus5 guide":grp(o5,["guide"]),"opus5 readme":grp(o5,["readme"]),"opus5 internal":grp(o5,["internal"]),"opus4 guide":grp(o4,["guide"])}
print({k:len(v) for k,v in X.items()})
T=pd.DataFrame({"praised":P.mean(),"docs-human":D["dev-docs-human"].mean(),**{k:v.mean() for k,v in X.items()}}).drop("_w")
def auc(a,b): a,b=a.dropna(),b.dropna(); r=pd.concat([a,b]).rank(); return (r[:len(a)].sum()-len(a)*(len(a)+1)/2)/(len(a)*len(b))
hg=pd.concat([X["human guide"],D["dev-docs-human"]]); T["AUC p/h"]=[auc(P[f],hg[f]) for f in T.index]; T["AUC p/o5"]=[auc(P[f],X["opus5 guide"][f]) for f in T.index]
T["k"]=(T["AUC p/o5"]-.5).abs(); print(T.sort_values("k",ascending=False).drop(columns="k").round(2).head(int(sys.argv[1]) if len(sys.argv)>1 else 60).to_string())
