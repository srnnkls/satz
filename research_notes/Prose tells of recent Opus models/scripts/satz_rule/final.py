# linear score: sum of weight * (sentences holding the word per 1,000 prose words). usage: fit.py <cap or 0>
import warnings; warnings.filterwarnings("ignore")
import sys,pickle,re,numpy as np,scipy.sparse as sp
from sklearn.linear_model import LogisticRegression
X,n,V,model,genre,M,names=pickle.load(open("feat.pkl","rb")); K=int(sys.argv[1]); k=len(model); y=np.r_[np.ones(k),np.zeros(k)]; model=np.array(model); genre=np.array(genre); gg=np.r_[genre,genre]
rate=lambda C,n:sp.diags(1000/np.maximum(n,1))@C
def cap(R):
    if K: R=R.tocsr(copy=True); R.data=np.minimum(R.data,K)
    return R
R=rate(X,n).tocsr(); w=np.where(np.r_[model,model]=="claude-haiku-5-5",1,3.0)
# words that lean the same way in most genres, and occur in all of them
S=np.zeros(len(V)); O=np.zeros(len(V)); gs=np.unique(genre)
for g in gs:
    a=(gg==g)&(y==1); b=(gg==g)&(y==0); ma=np.asarray((R[a]>0).mean(0)).ravel(); mb=np.asarray((R[b]>0).mean(0)).ravel(); S+=np.sign(np.asarray(R[a].mean(0)).ravel()-np.asarray(R[b].mean(0)).ravel()); O+=np.maximum(ma,mb)>=.01
FR=set("s t d ll re ve m o don isn doesn didn wasn weren won couldn wouldn shouldn hasn haven hadn aren ain".split())
class B:
    def search(self,v): return bool(re.search(r"\d|_",v)) or any(x in FR or (len(x)==1 and x not in "ai") for x in v.split())
bad=B(); ok=np.array([abs(s)>=len(gs)-3 and o>=len(gs)-2 and not bad.search(v) for s,o,v in zip(S,O,V)])
R=cap(R)[:,ok]; V=V[ok]; sgn=np.sign(S[ok]); Mr={g:(cap(rate(C,m).tocsr())[:,ok],m) for g,(C,m) in M.items()}
print("cap",K,"candidates",len(V)); sd=np.sqrt(np.maximum(np.asarray(R.power(2).mean(0)).ravel()-np.asarray(R.mean(0)).ravel()**2,1e-9)); Z=R@sp.diags(1/sd); tr=n>=100
auc=lambda p,h:(lambda h:np.mean((np.searchsorted(h,p,"left")+np.searchsorted(h,p,"right"))/2/len(h)))(np.sort(h))
idx=np.arange(len(V)); out={}
for N in(1200,600,400,300):
    c=LogisticRegression(C=.003,max_iter=200).fit(Z[tr][:,idx],y[tr],sample_weight=w[tr]).coef_[0]; good=c*sgn[idx]>0; o=np.argsort(-np.abs(c)*good)[:N]; idx=idx[o]
    c=LogisticRegression(C=.01,max_iter=300).fit(Z[tr][:,idx],y[tr],sample_weight=w[tr]).coef_[0]; good=c*sgn[idx]>0; idx,c=idx[good],c[good]; W=c/sd[idx]; W=W/np.abs(W).max()*10; W=np.round(W,1); keep=np.abs(W)>=.1; idx,W=idx[keep],W[keep]; out[N]=(V[idx],W)
    s={g:np.asarray(A[:,idx]@W).ravel() for g,(A,m) in Mr.items()}
    for F in(100,200,300):
        q=lambda g:s[g][Mr[g][1]>=F]; L={g:np.quantile(q(g),.99) for g in("held","docs-human","pr-human")}; T=max(L.values())
        r=lambda g:f"{np.mean(q(g)>T):.2f}/{np.mean(q(g)>L['held']):.2f}"
        print(f"N {len(idx):4d} floor {F}: p99 articles {L['held']:.0f} docs {L['docs-human']:.0f} PR {L['pr-human']:.0f} | caught at the loosest/at articles' limit: Opus docs {r('pairs-opus')}  PR5 {r('pr-opus5')} PR5.5 {r('pr-opus5.5')} PR5.6 {r('pr-opus5.6')} | essays Op5.5 {r('essay-claude-opus-5.5')} Fable {r('essay-claude-fable-5.2')} GPT6.2 {r('essay-gpt-6.2-sol')} Neon {r('essay-gemini-4-neon')} DS {r('essay-deepseek-v4.1-flash-1017')} | human PR above articles' {np.mean(q('pr-human')>L['held']):.3f} own originals {np.mean(q('pairs-human')>T):.2f}")
pickle.dump(out,open(f"final_{K}.pkl","wb")); v,W=out[300]; o=np.argsort(-W); print("AI:",", ".join(f"{v[i]} {W[i]}" for i in o[:60])); print("human:",", ".join(f"{v[i]} {W[i]}" for i in o[::-1][:50]))
