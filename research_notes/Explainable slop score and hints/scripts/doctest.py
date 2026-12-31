from fit2 import *; import json
K=json.load(open("docpairs.json")); XD=pd.read_pickle("X_dp.pkl"); RD=pickle.load(open("feat_raw_dp.pkl","rb")); FD=table(RD,list(XD.index),XD)
dp=pd.DataFrame([dict(a=f"{2*i:016x}",b=f"{2*i+1:016x}",repo=x["repo"],msg=x["msg"],na=x["na"],nb=x["nb"]) for i,x in enumerate(K)]); dp=dp[dp.a.isin(FD.index)&dp.b.isin(FD.index)]; dp=dp[(FD.w if "w" in FD else np.exp(FD.logw)).loc[dp.a].to_numpy()>=50]; dp["w"]=1/dp.groupby("repo").repo.transform("size")
if __name__=="__main__":
    print(len(dp),dp.repo.nunique()); w=fitc([(FB,sb),(FS,si)],[c for c in POINT if c!="score"]); print("model: before is worse in",round(ev(FD,dp,[c for c in POINT if c!="score"],w),3))
    def occ(c): d=FD[c].loc[dp.a].to_numpy()-FD[c].loc[dp.b].to_numpy(); return (d>0).sum(),(d<0).sum(),FD[c].loc[dp.a].mean(),FD[c].loc[dp.b].mean()
    T=pd.DataFrame({c:(ev(FD,dp,[c],np.ones(1)),)+occ(c) for c in FD},index=["before_worse","down","up","mean_before","mean_after"]).T; T["n"]=T.down+T.up; T["z"]=(T.down-T.up)/np.sqrt(T.n.clip(lower=1)); T=T.sort_values("z",ascending=False); print(pd.concat([T.head(30),T.tail(16)]).round(2).to_string())
