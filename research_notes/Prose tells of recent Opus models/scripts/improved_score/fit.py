from common import *
import sys
FR=set("s t d ll re ve m o don isn doesn didn wasn weren won couldn wouldn shouldn hasn haven hadn aren ain".split()); bad=lambda v:bool(re.search(r"\d|_",v)) or any(x in FR or (len(x)==1 and x not in "ai") for x in v.split())
clean=np.array([not bad(v) for v in V]); gs=np.unique(genre)
def prep(tr,R): return R
def weights(mix):
    w=np.zeros(len(y))
    for f,s in mix.items():
        for g in gs:
            k=(fam==f)&(genre==g); 
            if k.sum(): 
                q=np.where(np.isin(model[k],["claude-opus-5-5","claude-sonnet-5-5","gpt-6.1-sol","gpt-6.1-terra"]),3.,1.); w[k]=s*q/q.sum()
    for g in gs: k=(fam=="human")&(genre==g); w[k]=w[(fam!="human")&(genre==g)].sum()/k.sum()
    return w*len(y)/w.sum()
MIX={"claude .6":{"claude":.6,"gpt":.15,"gemini":.15,"deepseek":.05,"qwen":.03,"grok":.02},"claude only":{"claude":1},"all":{"claude":.4,"gpt":.2,"gemini":.2,"deepseek":.1,"qwen":.05,"grok":.03,"gemma":.02}}
def lean(R,w,fams,need,occ=9):
    S=np.zeros((len(gs),R.shape[1])); O=np.zeros((len(gs),R.shape[1]))
    for i,g in enumerate(gs):
        a=(genre==g)&(y==1)&(w>0); b=(genre==g)&(y==0); wa=w[a]/w[a].sum(); S[i]=np.sign(R[a].T@wa-np.asarray(R[b].mean(0)).ravel()); O[i]=np.maximum(np.asarray((R[a]>0).mean(0)).ravel(),np.asarray((R[b]>0).mean(0)).ravel())>=.01
    ok=(np.abs(S.sum(0))>=need)&(O.sum(0)>=occ)&clean; sg=np.sign(S.sum(0))
    for f in fams:
        d=np.zeros(R.shape[1])
        for g in gs: a=(genre==g)&(fam==f); b=(genre==g)&(y==0); d+=np.sign(np.asarray(R[a].mean(0)).ravel()-np.asarray(R[b].mean(0)).ravel())
        ok&=d*sg>=0
    return ok,sg
B=lambda R:(R>0).astype(np.float32).tocsr()
TR={"rate":lambda R:R,"sqrt":lambda R:R.sqrt(),"cap":lambda R:R.minimum(sp.csr_matrix(([],([],[])),shape=R.shape)) }
def fit(mix="all",need=8,occ=9,fams=(),sizes=(400,),tf="rate",C0=.003,C1=.01,lo=300,show=True,pre=""):
    R=rate(X,n); w=weights(MIX[mix]); ok,sg=lean(R,w,fams,need,occ); R=TR[tf](R)[:,ok]; vv=V[ok]; sg=sg[ok]; u=w/w.sum(); mu=R.T@u; sd=np.sqrt(np.maximum(R.power(2).T@u-mu**2,1e-9)); Z=R@sp.diags(1/sd); tr=(w>0)&(n>=100); ids=np.where(ok)[0]; out={}; idx=np.arange(len(vv)); print(f"## {pre}{mix} need {need} occ {occ} {fams} {tf}: candidates {len(vv)}",flush=True)
    for N in sizes:
        c=LogisticRegression(C=C0,max_iter=200).fit(Z[tr][:,idx],y[tr],sample_weight=w[tr]).coef_[0]; good=c*sg[idx]>0; idx=idx[np.argsort(-np.abs(c)*good)[:min(N,good.sum())]]
        c=LogisticRegression(C=C1,max_iter=300).fit(Z[tr][:,idx],y[tr],sample_weight=w[tr]).coef_[0]; good=c*sg[idx]>0; idx,c=idx[good],c[good]; W=c/sd[idx]; W=W/np.abs(W).max()*10; J=ids[idx]
        sc=lambda A,m,J=J,W=W:np.asarray(TR[tf](rate(A,m)[:,J])@W).ravel(); out[N]=(J,W,sc)
        if show: report(sc,f"{len(idx)} entries")
    return out

def pres(p):
    global rate_
    def f(A,m): return (sp.diags((300/np.maximum(m,1))**p)@B(A)).tocsr()
    return f
if __name__=="__main__":
    header(); a=sys.argv[1]
    if a=="1": fit("claude .6",8,sizes=(800,400),tf="sqrt"); fit("claude .6",7,occ=6,sizes=(3000,1500,800,400),tf="sqrt")
    if a=="2": fit("all",5,occ=5,sizes=(3000,1500),tf="sqrt"); fit("claude .6",7,occ=6,sizes=(3000,1500,800,400),tf="rate")
    if a=="3":
        for p in(0,.5,1): rate=pres(p); fit("claude .6",7,occ=6,sizes=(1500,800,400),tf="rate",pre=f"presence, length power {p}: ")
