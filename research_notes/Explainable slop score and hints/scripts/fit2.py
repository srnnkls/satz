from fit import *; import collections
W=lambda F,q:(F.logw.loc[q.a].to_numpy()-F.logw.loc[q.b].to_numpy())
def fitc(parts,c,l2=.02,l1=.01):   # length is a control: fitted with any sign, then left out of the score
    A=[];w=[]
    for F,q in parts: A.append(np.c_[prep(F,c).loc[q.a].to_numpy()-prep(F,c).loc[q.b].to_numpy(),W(F,q)*2]); w.append(q.w.to_numpy()/q.w.sum()/len(parts))
    A=np.vstack(A); w=np.concatenate(w); k=len(c)
    def o(v): z=A@v; p=1/(1+np.exp(z)); r=np.r_[np.ones(k),0]; return (w*np.logaddexp(0,-z)).sum()+l2*(r*v**2).sum()+l1*(r*np.abs(v)).sum(), -(A.T@(w*p))+2*l2*r*v+l1*r*np.sign(v)
    return minimize(o,np.full(k+1,.05),jac=True,bounds=[(0,None)]*k+[(None,None)],method="L-BFGS-B").x[:k]
near=lambda F,q,t=.15:q[np.abs(W(F,q))<=t]
if __name__=="__main__":
    sn,mn=near(FB,sb,.25),near(FS,si); print("equal length: slopbench",len(sn),"models",len(mn))
    r=lambda c,w:"  all %.3f %.3f | equal length %.3f %.3f"%(ev(FB,sb,c,w),ev(FS,si,c,w),ev(FB,sn,c,w),ev(FS,mn,c,w))
    for c in("score","packed","c_colon_any","c_neg_2","c_deny_then_say","c_post_not","c_dash_any","c_no_x","para150","long40","c_personif","c_abstract_head","c_semi_any","c_short_after_long","bracket"): print(f"{c:18s}",r([c],np.ones(1)))
    FE=[c for c in POINT if c!="score"]
    # stability: random halves of tasks and of labs
    rg=np.random.default_rng(1); cnt=collections.Counter(); ws=[]; tk=np.array(sorted(sb.group.unique())); lb=np.array(sorted(set(si.la)|set(si.lb)))
    for i in range(60):
        t=set(rg.choice(tk,len(tk)//2,replace=False)); l=set(rg.choice(lb,len(lb)//2,replace=False)); w=fitc([(FB,sb[sb.group.isin(t)]),(FS,si[si.la.isin(l)&si.lb.isin(l)])],FE,l1=.02); ws.append(w)
        for c,x in zip(FE,w): cnt[c]+=x>.03
    print("kept in how many of 60 half fits:",{c.replace("c_",""):(n,round(float(np.mean([w[FE.index(c)] for w in ws])),2)) for c,n in cnt.most_common()})
    for nm,c in(("pointable",FE),("pointable+score",FE+["score"])):
        w=fitc([(FB,sb),(FS,si)],c); print(nm,r(c,w))
        g=sb.group.map({x:i%5 for i,x in enumerate(sorted(sb.group.unique()))}); lf={l:i%5 for i,l in enumerate(sorted(lb,key=lambda l:hashlib.sha1(str(l).encode()).hexdigest()))}; a=[];b=[]
        for i in range(5):
            tr=si[(si.la.map(lf)!=i)&(si.lb.map(lf)!=i)]; te=near(FS,si[(si.la.map(lf)==i)|(si.lb.map(lf)==i)]); w=fitc([(FB,sb[g!=i]),(FS,tr)],c); t=near(FB,sb[g==i],.25); a.append((ev(FB,t,c,w)*t.w.sum() if len(t) else 0,t.w.sum())); b.append((ev(FS,te,c,w)*len(te),len(te)))
        print("   cross-validated, equal length: slopbench %.3f models %.3f"%tuple(sum(x for x,_ in z)/sum(y for _,y in z) for z in(a,b)))
