# how much of a habit belongs to one vendor: rate per 1,000 words by lab, same tasks for all 87 models
from fread import *; import three as T3
from three import MM,e
F=FSI.join(pd.DataFrame(pickle.load(open("nmarks.pkl","rb"))["si"]).T[["joined","unchanged","imaged","denied2","that"]].div(FSI.w,axis=0)*1000,rsuffix="_n") if "imaged" not in FSI else FSI
G=pd.read_pickle("gmarks.pkl") if False else None
H=[c for c in["coloned","dashed","negated","denied2","announced","interrupted","long","longp","semi","packed","_a","_c","_b","joined","unchanged","imaged","that"] if c in F]
x=e[["model","scenario_id"]].join(F[H],how="inner"); print(len(x),x.scenario_id.nunique())
x["lab"]=x.model.map(MM.lab); print(x.groupby("lab").model.nunique().sort_values(ascending=False).head(14).to_dict())
m=x.groupby(["lab","model"])[H].mean(); big=[l for l,n in x.groupby("lab").model.nunique().items() if n>=3]
pd.set_option("display.width",250); print(m.loc[big].groupby("lab").mean().round(2).T.to_string())
a=m.loc[big]; 
for h in H:
    v=a[h]; g=v.groupby("lab").mean(); ss=((v-v.mean())**2).sum(); bet=sum((v.loc[l]-v.mean()).mean()**2*len(v.loc[l]) for l in big); print(f"{h:12s} share of the difference between models that the vendor explains {100*bet/ss:.0f}%  top {g.idxmax()} x{g.max()/g.median():.1f} of the median vendor")
