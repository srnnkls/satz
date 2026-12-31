import json,subprocess,os,sys; from concurrent.futures import ThreadPoolExecutor
from cand import groups,B; from lib import *
ABS='(?i)\\b(?:'+'|'.join("every everything never nothing exactly exact whole".split())+')\\b'; BR='\\([^()]*\\p{L}[^()]*\\s[^()]*\\)'; BR3='\\([^()]*\\p{L}[^()]*\\s[^()]*\\s[^()]*\\)'
EG='(?i)\\b(?:for example|for instance|e\\.g\\.|such as|suppose|imagine|say you|let.s say|consider|examples?)\\b'
R={"semi":";","abs":ABS,"br":BR,"br3":BR3}
Q="(file :prosewords (>= 1) @w) @f (group @f @w "+" ".join(f'(rate (sentence :prose #"{x}") @f @{k})' for k,x in R.items())+f' (count (sentence :prose #"{EG}") @eg) (count (heading :prose #"{EG}") @egh) (count (code :inline false) @code) (count (code :inline false :lang (not "mermaid")) @codex))'
def one(d):
    r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if not r.stdout: sys.exit(r.stderr[:600])
    return {os.path.relpath(x["f"]["address"],d):{"w":float(x["w"]),**{k:float(x.get(k) or 0) for k in [*R,"eg","egh","code","codex"]}} for x in json.loads(r.stdout)}
J=groups()
with ThreadPoolExecutor(4) as e: pickle.dump(dict(zip(J,e.map(one,J.values()))),open("rates.pkl","wb"))
A=load("rates.pkl"); A=A[A.genre.isin(["guide","readme"])&(A.w>=300)]; d=A[A.half=="dev"]
for k in R:
    qp=d[d.cls=="praised"].groupby("g")[k].quantile(.95).mean(); a,b=(d[d.cls==c][k].quantile([.9,.95]).round(1).tolist() for c in("praised","human")); print(k,"praised",a,"mean of per-project p95",round(qp,1),"human",b)
    for t in sorted({round(a[1]*2)/2,round(b[1]*2)/2}): print("   ",t,{h[0]+"-"+c:round(100*(x[k]>t).mean(),1) for (h,c),x in A.groupby(["half","cls"]) if c!="other"})
for w in(600,800): 
    x=A[A.w>=w]
    for n,f in {"sentence":lambda y:y.eg==0,"+heading":lambda y:(y.eg==0)&(y.egh==0),"+code":lambda y:(y.eg==0)&(y.egh==0)&(y.code==0)}.items(): print(w,n,{h[0]+"-"+c:round(100*f(y).mean(),1) for (h,c),y in x.groupby(["half","cls"]) if c!="other"})
