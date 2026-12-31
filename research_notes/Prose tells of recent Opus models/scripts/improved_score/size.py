from dom import *
header(); w=weights(MIX["claude .7"]); e=extra(.5,w.sum()); art=np.array([bool(re.search(r"\bhttps?\b|\bwww\b|^x$|\bcom\b",v)) for v in V]); import fit; fit.clean=clean&~art; import pres; pres.clean=fit.clean
FR=globals(); 
_l=fit.lean
def lean2(*a,**k): ok,sg=_l(*a,**k); return ok&~art,sg
pres.lean=lean2; keep={}
for N,c1 in((1500,.0005),(1000,.0007),(800,.001),(600,.001)):
    o=pres.fitp(w,need=3,occ=4,sizes=(N,),C0=.0005,C1=c1,extra=e[:4],show=False,name=str(N))[N]; J,W=o[:2]; a=np.abs(W); mk=lambda q,J=J:(lambda A,m:np.asarray(B(A)[:,J]@q).ravel()); keep[N]=(J,W)
    report(mk(W),f"{len(J)} real weights")
    for D in(3,5):
        q=np.sign(W)*np.clip(np.round(a/np.median(a)*D/2),1,D); report(mk(q),f"{len(J)} integers to {D}")
    report(mk(q),f"{len(J)} to 5, 100-300 words",100,300)
pickle.dump(keep,open("cand.pkl","wb"))
