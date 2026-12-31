from common import *
import os; OUT=set(os.environ.get("LEAVE_OUT","").split())  # projects whose rules turned out to be no ban
v,W=pickle.load(open("final_v2.pkl","rb")); pos={w:i for i,w in enumerate(V)}; J=[pos[a] for a in v]; ov,oW=pickle.load(open("../rule/final_0.pkl","rb"))[400]; oJ=[pos[a] for a in ov]; oW=np.array(list(map(float,oW)))
new=lambda A,m:np.asarray((A[:,J]>0)@W).ravel(); old=lambda A,m:np.asarray(rate(A,m)[:,oJ]@oW).ravel()
def table(cs,filt,lo=300):
    P=collections.defaultdict(list)
    for c in cs:
        nm,m,A=M[c]; ix={a:i for i,a in enumerate(nm)}; a,b=new(A,m),old(A,m)
        for l in open(f"../wild/{c}.jsonl"):
            r=json.loads(l)
            if r["status"]!="ok" or not r.get("since") or r["repo"] in OUT or not filt(r): continue
            for d,t in [(d["name"],d["date"]+" "+d["path"][-45:]) for d in r["docs"]]+([(r["added"]["name"],"added paragraphs")] if r["added"] else []):
                if d in ix and m[ix[d]]>=lo: P[r["repo"]].append((a[ix[d]],b[ix[d]],m[ix[d]],t))
    return P
nocred=lambda r:not any(k not in("none","other") for k in r["credits"]); 
for nm,P in(("ban",table(("banb","banc"),nocred)),("control",table(("ctl",),lambda r:True))):
    n=sum(map(len,P.values())); print(nm,"projects",len(P),"texts",n,"| texts above 20: new",sum(x[0]>20 for L in P.values() for x in L),"old",sum(x[1]>20 for L in P.values() for x in L),"| project median above 20: new",sum(np.median([x[0] for x in L])>20 for L in P.values()),"old",sum(np.median([x[1] for x in L])>20 for L in P.values()))
    if nm=="ban":
        for r,L in P.items():
            for x in L:
                if x[0]>10 or x[1]>20: print("  ",r,f"new {x[0]:.0f} old {x[1]:.0f} words {x[2]:.0f}",x[3])
