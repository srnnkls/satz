import numpy as np,pandas as pd,pickle,sys,os,hashlib
from scipy.optimize import minimize
from base import P,X,M,acc; from cand import f as cf; from si_fit import r as SR,X as XS,m as MM,wc
D=pickle.load(open(M+"feat_raw.pkl","rb")); E=pickle.load(open(M+"feat_raw_si.pkl","rb"))
def table(raw,ids,base): return pd.concat([pd.DataFrame({i:cf(raw[i]) for i in ids}).T.add_prefix("c_"),base.loc[ids]],axis=1).astype(float)
sb=P[(P.set=="slopbench")&~P.sealed].reset_index(drop=True)
e=SR[SR.domain=="essay"]
if not os.path.exists("tab.pkl"): pickle.dump((table(D,sorted(set(sb.a)|set(sb.b)),X),table(E,list(e.index),XS)),open("tab.pkl","wb"))
FB,FS=pickle.load(open("tab.pkl","rb"))
# pairs of essays on one task by two models whose votes differ clearly; label noise is averaged out over many pairs
rng=np.random.default_rng(0); el=MM.crowd_elo; gm=MM.crowd_games; R=[]
for sc,g in e.groupby("scenario_id"):
    i=g.index.to_numpy(); 
    for a,b in rng.choice(i,(1200,2)):
        ma,mb=e.model[a],e.model[b]; d=el[ma]-el[mb]
        if abs(d)>=50 and min(gm[ma],gm[mb])>=20: R.append((a,b,ma,mb,min(1.,abs(d)/120)) if d<0 else (b,a,mb,ma,min(1.,abs(d)/120)))
si=pd.DataFrame(R,columns=["a","b","ma","mb","w"]); si["la"]=si.ma.map(MM.lab); si["lb"]=si.mb.map(MM.lab); CAP=FB.quantile(.95).clip(lower=FS.quantile(.95))+1e-9; SC=pd.concat([FB,FS]).std()+1e-9
prep=lambda F,c:pd.DataFrame(np.minimum(F[c].to_numpy(),CAP[c].to_numpy())/SC[c].to_numpy(),index=F.index,columns=c)
def fit(parts,c,l2=.02,l1=.0,pos=True):
    A=[]; W=[]
    for F,q in parts: d=prep(F,c).loc[q.a].to_numpy()-prep(F,c).loc[q.b].to_numpy(); A.append(d); W.append(q.w.to_numpy()/q.w.sum()/len(parts))
    A=np.vstack(A); W=np.concatenate(W)
    def o(w): z=A@w; p=1/(1+np.exp(z)); return (W*np.logaddexp(0,-z)).sum()+l2*(w**2).sum()+l1*np.abs(w).sum(), -(A.T@(W*p))+2*l2*w+l1*np.sign(w)
    return minimize(o,np.full(len(c),.05),jac=True,bounds=[(0,None) if pos else (None,None)]*len(c),method="L-BFGS-B").x
def ev(F,q,c,w): return acc(pd.Series(prep(F,c).to_numpy()@w,index=F.index),q)
POINT=["c_colon_any","c_neg_2","c_deny_then_say","c_post_not","c_dash_any","c_abstract_head","c_personif","c_no_x","c_short_after_long","c_rather_than","c_which_tail","c_so_clause","para150","long40","interrupted","packed","c_semi_any","bracket","score"]
def cv(c,**k):
    g=sb.group.map({x:i%5 for i,x in enumerate(sorted(sb.group.unique()))}); labs=sorted(set(si.la)|set(si.lb)); lf={l:i%5 for i,l in enumerate(sorted(labs,key=lambda l:hashlib.sha1(str(l).encode()).hexdigest()))}; o=[];n=[];s=[]
    for i in range(5):
        tr=si[(si.la.map(lf)!=i)&(si.lb.map(lf)!=i)]; te=si[(si.la.map(lf)==i)|(si.lb.map(lf)==i)]; w=fit([(FB,sb[g!=i]),(FS,tr)],c,**k); t=sb[g==i]; o.append(ev(FB,t,c,w)*t.w.sum()); n.append(t.w.sum()); s.append((ev(FS,te,c,w),len(te)))
    return sum(o)/sum(n),sum(a*b for a,b in s)/sum(b for _,b in s)
if __name__=="__main__":
    print("pairs",len(sb),len(si)); one=lambda c:(ev(FB,sb,[c],np.ones(1)),ev(FS,si,[c],np.ones(1)))
    for c in("score","logw","packed","c_colon_any","c_neg_2","para150"): print(f"{c:18s} alone  slopbench {one(c)[0]:.3f}  models {one(c)[1]:.3f}")
    print("pointable, non-negative   cv slopbench %.3f  models %.3f"%cv(POINT)); print("  without the word score  cv slopbench %.3f  models %.3f"%cv(POINT[:-1]))
    allc=[c for c in FB if c not in("logw",)]; print("all features, free signs  cv slopbench %.3f  models %.3f"%cv(allc,pos=False,l2=.05))
    for l1 in(0,.005,.01,.02,.03): w=fit([(FB,sb),(FS,si)],POINT,l1=l1); print(l1,"cv %.3f %.3f"%cv(POINT,l1=l1),{c.replace("c_",""):round(x,2) for c,x in sorted(zip(POINT,w),key=lambda z:-z[1]) if x>.01})
