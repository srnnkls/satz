import pickle,sys,re,numpy as np,pandas as pd; from base import P,acc,M; import three as T3; from three import sb,si,dp,e,MM,gm,wc,GB,GS,GD
R=pickle.load(open("satzmarks.pkl","rb")); K=["coloned","dashed","negated","denied","announced","interrupted","long","longp","packed","semi"]
def F(n): d=pd.DataFrame(R[n]).T; d[K]=d[K].div(d.w,axis=0)*1000; return d
FM_,FSI,FD=F("m"),F("si"),F("dp"); HX={n:F(n) for n in R if n not in("m","si","dp")}
dp=dp[dp.a.isin(FD.index)&dp.b.isin(FD.index)]; si=si[si.a.isin(FSI.index)&si.b.isin(FSI.index)]; mn=si[np.abs(GS.logw.loc[si.a].to_numpy()-GS.logw.loc[si.b].to_numpy())<=.15]; sn=sb[np.abs(GB.logw.loc[sb.a].to_numpy()-GB.logw.loc[sb.b].to_numpy())<=.25]
S8=["coloned","dashed","negated","denied","announced","interrupted","long","longp"]; OLD=["packed","interrupted"]
V={"old: packed+interrupted":OLD,"eight":S8,"eight+packed":S8+["packed"],"eight+semi":S8+["semi"],**{"without "+k:[x for x in S8 if x!=k] for k in S8}}
t=lambda F,c:F[c].sum(axis=1)
def mod(c): x=e.join(t(FSI,c).rename("v"),how="inner"); v=x.v-x.groupby("scenario_id").v.transform("mean"); x=v.groupby(x.model).mean(); return wc(x,-MM.crowd_elo[x.index],np.minimum(gm,100)[x.index])
if __name__=="__main__":
    hd=pd.concat([HX[k] for k in("fresh-humanbefore2022","docs-human","readme-human","repo-human")]); hd=hd[hd.w>=300]; o5=HX["fresh-OpusFable5x"]; o4=HX["fresh-Opus4x"]
    for n,c in V.items():
        d=t(FD,c).loc[dp.a].to_numpy()-t(FD,c).loc[dp.b].to_numpy(); L=t(hd,c).quantile(.95); print(f"{n:24s} essays {acc(t(FM_,c),sb):.3f} equal length {acc(t(FM_,c),sn):.3f} | models {mod(c):.2f} pairs {acc(t(FSI,c),mn):.3f} | doc edits fewer/more {(d>1e-9).sum()}/{(d<-1e-9).sum()} | 95% of human docs below {L:.1f}: opus5 {(t(o5,c)>L).mean():.2f} opus4 {(t(o4,c)>L).mean():.2f}")
