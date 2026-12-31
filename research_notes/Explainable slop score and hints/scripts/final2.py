from final1 import *; import sys
from fit import table,acc
import three as T3, fit as FM; from fit2 import near,ev,fitc
from three import D,E,RD,GB as B0,GS as S0,GD as D0,sb,si,dp,zs,e
if not os.path.exists("f1.pkl"):
    from multiprocessing import Pool; R=pickle.load(open("base2.pkl","rb"))
    with Pool(4) as pool:
        g=lambda raw,ids:pd.DataFrame(dict(zip(ids,pool.map(ff,[dict(w=raw[i]["w"],s=raw[i]["s"],p=raw[i]["p"]) for i in ids],64)))).T.astype(float)
        I=[(k,p,d) for k,F in R.items() for p,d in F.items()]; L=[dict(o,group=k,score=d["score"],w=d["w"],path=p) for (k,p,d),o in zip(I,pool.map(ff,[d for _,_,d in I],64))]; G3=[g(D,list(B0.index)),g(E,list(S0.index)),g(RD,list(D0.index))]
    pickle.dump((*G3,pd.DataFrame(L)),open("f1.pkl","wb"))
GB,GS,GD,H=pickle.load(open("f1.pkl","rb"))
for a,b in((GB,B0),(GS,S0),(GD,D0)): a["logw"]=b.logw; a["score"]=b.score
for c in CO: FM.CAP[c]=max(x[c].quantile(.95) for x in(GB,GS,GD))+1e-9; FM.SC[c]=pd.concat([GB[c],GS[c],GD[c]]).std()+1e-9
T3.GB,T3.GS,T3.GD=GB,GS,GD; T3.sn,T3.mn=near(GB,sb,.25),near(GS,si); H["g"]=H.group.str.replace("^(dev|test)-","",regex=True)
if __name__=="__main__":
    T=pd.DataFrame({c:zs(c) for c in CO}).T; m=H.groupby("g")[CO].mean(); T["old_human"]=m.loc["fresh-humanbefore2022"]; T["docs_human"]=m.loc["docs-human"]; T["readme"]=m.loc["readme-human"]; T["opus4"]=m.loc["fresh-Opus4x"]; T["opus5"]=m.loc["fresh-OpusFable5x"]; print(T.round(2).to_string())
