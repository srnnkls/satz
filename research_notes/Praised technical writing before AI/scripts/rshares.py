# share of documents each draft rule reports, per group
import json,subprocess,os,sys,pickle,collections,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from cand import groups,B
from lib import *
W=load("cand2.pkl")[["g","f","w","genre","cls","half"]]
def lint(d):
    r=subprocess.run([B,"lint","--format","json",d],cwd="real",capture_output=True,text=True)
    if r.stderr.strip(): sys.exit(r.stderr[:500])
    return [(x["rule"],os.path.relpath(os.path.join("real",x["path"]) if not x["path"].startswith("/") else x["path"],d)) for x in json.loads(r.stdout or "[]")]
J=groups()
with ThreadPoolExecutor(4) as e: L=dict(zip(J,e.map(lint,J.values())))
pickle.dump(L,open("real.pkl","wb")); rules=sorted({r for v in L.values() for r,_ in v})
C=collections.Counter((g,f,r) for g,v in L.items() for r,f in v)
for r in rules: W[r]=[C[g,f,r] for g,f in zip(W.g,W.f)]
W.to_pickle("real_w.pkl")
A=W[(W.w>=300)&W.genre.isin(["guide","readme"])]
out={}
for h in("dev","test"):
    for c in("praised","human","opus4","opus5"):
        x=A[(A.half==h)&(A.cls==c)]; out[h,c]=pd.Series({r:100*((x[r]>0).groupby(x.g).mean().mean() if c=="praised" else (x[r]>0).mean()) for r in rules})
        out[h,c]["docs"]=len(x)
print(pd.DataFrame(out).round(1).to_string())
