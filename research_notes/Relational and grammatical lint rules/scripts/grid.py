# limits per 1,000 prose words, at least two places, files of 300 prose words or more; chosen on the dev half
import pickle,collections,sys,os,json,subprocess,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from lib import *; from cand import groups,B
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
def pw(d): r=subprocess.run([B,"query","--json","--path",d,"(file :prosewords (>= 300) @w) @f"],capture_output=True,text=True); return {os.path.relpath(x["f"]["address"],d):float(x["w"]) for x in json.loads(r.stdout)}
with ThreadPoolExecutor(4) as e: PW=dict(zip(J,e.map(pw,J.values())))
L=pickle.load(open(S+"gram/ship4.pkl","rb")); C=collections.Counter((g,f,r) for g,v in L.items() for r,f,_ in v)
def cls(g):
    if g in NAMED: return "praised","test" if hsh(g) else "dev"
    if g[:4]=="pair": return g,""
    if g[:2]=="p-": return None,None
    return ("human" if "human" in g else "opus5" if "pus5" in g or "Fable" in g else "opus4"),"test" if g[:4]=="test" else "dev"
G=collections.defaultdict(list)
for g in J:
    c,h=cls(g)
    if c: G[c,h]+=[(g,f,w) for f,w in PW[g].items()]
K=[("praised","dev"),("human","dev"),("opus4","dev"),("opus5","dev"),("praised","test"),("human","test"),("opus4","test"),("opus5","test"),("pair-human",""),("pair-opus","")]
def sh(k,ok):
    x=G[k]
    if k[0]=="praised": 
        d=collections.defaultdict(list); [d[g].append(ok(g,f,w)) for g,f,w in x]; return 100*np.mean([np.mean(v) for v in d.values()])
    return 100*np.mean([ok(g,f,w) for g,f,w in x])
print(f"{'':24s}"+"".join(f"{(a[:7]+' '+b[:1]):>10s}" for a,b in K)); print(f"{'docs':24s}"+"".join(f"{len(G[k]):10d}" for k in K))
best={}
for r in"acting-thing trailing-so absent-subject unmet-noun".split():
    for m in np.arange(.5,5.1,.25):
        ok=lambda g,f,w,m=m:C[g,f,r]>=2 and 1000*C[g,f,r]/w>m
        if sh(K[0],ok)<=4 and sh(K[1],ok)<=4: best[r]=m; break
    print(f"{r:16s} {best[r]:5.2f}  "+"".join(f"{sh(k,ok):10.1f}" for k in K))
for r in"needless-own what-cleft verdict-opener".split(): print(f"{r:24s}"+"".join(f"{sh(k,lambda g,f,w:C[g,f,r]>0):10.1f}" for k in K))
n=lambda g,f,w:sum(C[g,f,r]>=2 and 1000*C[g,f,r]/w>m for r,m in best.items())
for t in(1,2): print(f"{'habits >= '+str(t):24s}"+"".join(f"{sh(k,lambda g,f,w:n(g,f,w)>=t):10.1f}" for k in K))
