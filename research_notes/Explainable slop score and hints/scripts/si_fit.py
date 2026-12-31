import os
import pandas as pd,numpy as np; from scipy.stats import spearmanr
M=os.environ["WORK"]+"/m/"; X=pd.read_pickle(M+"X_si.pkl"); r=pd.read_pickle(M+"si_rows.pkl").set_index("id"); r=r[r.index.isin(X.index)]; X=X.loc[r.index]; m=pd.read_parquet(M+"si/data/models.parquet").set_index("model")
# same task for all models: take each text against the task's mean, then average by model
def table(dom):
    k=r.domain.isin(dom); Z=X[k].copy(); Z=(Z-Z.groupby(r.scenario_id[k]).transform("mean"))/Z.std().replace(0,1); return Z.groupby(r.model[k]).mean()
A=table(["essay"]); B=table(["email","slack","social"]); y=-m.crowd_elo; w=m.crowd_games
def wc(a,b,w): 
    a=a.rank();b=b.rank(); am=np.average(a,weights=w); bm=np.average(b,weights=w); return ((a-am)*(b-bm)*w).sum()/np.sqrt(((a-am)**2*w).sum()*((b-bm)**2*w).sum())
W=np.minimum(w,100); T=pd.DataFrame({"essays":{c:wc(A[c],y[A.index],W[A.index]) for c in X},"short":{c:wc(B[c],y[B.index],W[B.index]) for c in X}}); T["m"]=T.mean(axis=1)
if __name__=="__main__": print("models",len(A),"games",int(w.sum()/2)); print("weighted rank correlation with 'feels more like slop'; |r|>.21 is p<.05")
T=T.sort_values("m")
if __name__=="__main__": print(pd.concat([T.tail(24)[::-1],T.head(18)]).round(2).to_string())
if __name__=="__main__": print("site's own mechanical score",round(wc(m.mech_overall,y,W),2))
