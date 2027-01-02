import pickle,collections,numpy as np,sys,re
C=pickle.load(open("kept.pkl","rb")); R,L=pickle.load(open("feat.pkl","rb")); rng=np.random.default_rng(1)
F=[k for k in next(iter(R.values()))[0] if k not in("words",)]
def rows(c,which):
    "sentences of one case: (is it the commented one, features)"
    o=[]
    for u,f in zip(c["U"],R[c["id"]]):
        if f["words"]<5 or not u["new"]: continue
        t=u.get("exact") if c.get("found") else u["target"]
        if u["target"] and not t: continue
        o.append((bool(t),f,u))
    return o
def val(f,k): return f[k] if k in("meanz","depth","maxdist","noverb") else 100*f[k]/f["words"]
def val2(f,k): return f["unnamed"]/max(1,f["unnamed"]+f["named"]) if k=="share" else f["syll"]/f["words"] if k=="syll" else f["words"] if k=="len" else val(f,k)
def paired(cs,k,lo=.7,hi=1/.7):
    "how often the commented sentence has more of k than a sentence of about the same length in the same document (ties count half)"
    w=[]
    for c in cs:
        r=rows(c,0); T=[f for t,f,u in r if t]; X=[f for t,f,u in r if not t]; z=[]
        for a in T:
            for b in X:
                if k=="len" or lo<=b["words"]/a["words"]<=hi: x,y=val2(a,k),val2(b,k); z.append(1.0 if x>y else .5 if x==y else 0.0)
        if z: w.append(np.mean(z))
    w=np.array(w); return w
if __name__=="__main__":
    K=[c for c in C if c["kind"]!="other"]; O=[c for c in C if c["kind"]=="other"]; T=[c for c in K if c["kind"]=="T"]; S=[c for c in K if c["kind"]=="S"]
    print(f"{'measure':10} {'stuck':>7} {'term':>7} {'sent.':>7} {'other comments':>15}   (share of same-length sentences of the same document that have less of it; 50 = no difference)")
    out=[]
    for k in ["len","share"]+F:
        a,b,d,e=(paired(x,k) for x in (K,T,S,O)); se=np.sqrt(a.var()/len(a)+e.var()/len(e)); out.append((abs(a.mean()-e.mean())/se,f"{k:10} {100*a.mean():7.0f} {100*b.mean():7.0f} {100*d.mean():7.0f} {100*e.mean():15.0f}   z against other comments {(a.mean()-e.mean())/se:+.1f}  z against 50 {(a.mean()-.5)/(a.std()/np.sqrt(len(a))):+.1f}  n {len(a)}/{len(e)}"))
    for z,l in sorted(out,reverse=True): print(l)
