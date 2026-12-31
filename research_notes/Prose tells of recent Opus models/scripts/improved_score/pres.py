# presence model: each word counts once per text. log-length enters the fit so that weights don't absorb length
from common import *
from fit import weights,MIX,lean,gs,clean,B
import sys
def fitp(mix="claude .6",need=7,occ=6,sizes=(800,),C0=.003,C1=.01,extra=None,show=True,name="",hi_n=1e9):
    w=weights(MIX[mix]) if isinstance(mix,str) else mix; P=B(X); ok,sg=lean(P,w,(),need,occ); ids=np.where(ok)[0]; sg=sg[ok]; P=P[:,ok]; nn=n; yy=y; ww=w
    if extra: XE,nE,yE,wE=extra; P=sp.vstack([P,B(XE)[:,ok]]).tocsr(); nn=np.r_[n,nE]; yy=np.r_[y,yE]; ww=np.r_[w,wE]
    u=ww/ww.sum(); mu=P.T@u; sd=np.sqrt(np.maximum(mu-mu**2,1e-9)); L=sp.csr_matrix(np.c_[nn/1000,np.log(np.maximum(nn,50)/300)]); Z=(P@sp.diags(1/sd)).tocsr(); tr=(ww>0)&(nn>=100); idx=np.arange(P.shape[1]); out={}
    print(f"## {name} {mix if isinstance(mix,str) else ''} need {need} occ {occ}: candidates {len(ids)}",flush=True)
    for N in sizes:
        f=lambda C:LogisticRegression(C=C,max_iter=300).fit(sp.hstack([Z[tr][:,idx],L[tr]]).tocsr(),yy[tr],sample_weight=ww[tr])
        c=f(C0).coef_[0][:-2]; good=c*sg[idx]>0; idx=idx[np.argsort(-np.abs(c)*good)[:min(N,good.sum())]]; m=f(C1); c=m.coef_[0][:-2]; good=c*sg[idx]>0; idx=idx[good]; W=c[good]/sd[idx]; k=10/np.abs(W).max(); W=W*k; J=ids[idx]
        raw=lambda A,m,J=J,W=W:np.asarray(B(A)[:,J]@W).ravel(); out[N]=(J,W,raw,m.coef_[0][-2:]*k)
        if show: report(raw,f"{len(idx)} entries")
    return out
if __name__=="__main__":
    header(); o=fitp(sizes=(1500,800,400,250))
    for N in(800,):
        J,W,raw,lc=o[N]; print("length terms",lc)
        for g in HUM+["repo opus 5.5","repo opus 4.6","essay-gpt-6.2-sol"]:
            print(g.ljust(26),end=" ")
            for lo,hi in((100,200),(200,300),(300,500),(500,1000),(1000,2000),(2000,5000),(5000,1e6)):
                A,m=cut(g,lo,hi); s=raw(A,m) if len(m) else np.array([np.nan]); print(f"{lo}: n{len(m):4d} med {np.median(s):5.0f} q99 {np.quantile(s,.99) if len(m)>30 else np.nan:5.0f}",end=" | ")
            print()
        hdr=[("r=0",lambda A,m:raw(A,m)),("per 1000 words",lambda A,m:raw(A,m)/(m/1000)),("/sqrt n",lambda A,m:raw(A,m)/np.sqrt(m/1000)),("/(n+500)",lambda A,m:raw(A,m)/((m+500)/1000)),("/(n+2000)",lambda A,m:raw(A,m)/((m+2000)/1000))]
        for k,f in hdr: report(f,"800, "+k)
