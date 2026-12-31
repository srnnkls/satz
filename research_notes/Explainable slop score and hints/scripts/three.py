from doctest import *; from cand2 import f as f2
from scipy.stats import norm
def tab(raw,ids): return pd.DataFrame({i:f2(raw[i]) for i in ids}).T.astype(float)
if not os.path.exists("tab2.pkl"): pickle.dump((tab(D,list(FB.index)),tab(E,list(FS.index)),tab(RD,list(FD.index))),open("tab2.pkl","wb"))
GB,GS,GD=pickle.load(open("tab2.pkl","rb"))
for g,F in((GB,FB),(GS,FS),(GD,FD)): g["logw"]=F.logw; g["score"]=F.score
import fit as FM
for c in GB:
    FM.CAP[c]=max(GB[c].quantile(.95),GS[c].quantile(.95),GD[c].quantile(.95))+1e-9; FM.SC[c]=pd.concat([GB[c],GS[c],GD[c]]).std()+1e-9
sn,mn=near(GB,sb,.25),near(GS,si)
def zs(c):
    # model votes: weighted correlation of model means; essays: share won at equal length; docs: edits down against up
    d=GD[c].loc[dp.a].to_numpy()-GD[c].loc[dp.b].to_numpy(); dn,up=(d>1e-9).sum(),(d<-1e-9).sum(); x=(GS[c]-GS[c].groupby(e.scenario_id).transform("mean")).groupby(e.model).mean(); return dict(essays=ev(GB,sb,[c],np.ones(1)),essays_eq=ev(GB,sn,[c],np.ones(1)),models=wc(x,-MM.crowd_elo[x.index],np.minimum(gm,100)[x.index]) if x.std()>0 else 0,down=dn,up=up,docs_z=(dn-up)/np.sqrt(max(1,dn+up)),per1000=GD[c].loc[dp.a].mean())
if __name__=="__main__":
    T=pd.DataFrame({c:zs(c) for c in GB if c not in("logw",)}).T; T["all3"]=(T.essays>.55)&(T.models>.05)&(T.docs_z>1); T["m"]=(T.essays-.5)*4+T.models*4+T.docs_z/2; print(T.sort_values(["all3","m"],ascending=False).round(2).to_string())
