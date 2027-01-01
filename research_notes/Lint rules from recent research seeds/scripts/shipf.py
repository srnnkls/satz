# the shipped rules with their limits at 0: findings per file, then limits per 1,000 prose words chosen on the development half
import json,subprocess,os,sys,pickle,collections,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups; from lib import *
D=S+"gram/cfg4"; os.makedirs(D,exist_ok=True); H="acting-thing trailing-so absent-subject unmet-noun joined-and unchanged-state stock-image denied-alternative".split(); R=H+["missing-that","needless-own"]
open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar","std/clarity"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n'+"".join(f"[lint.config.{r}]\nmax = 0\nmin-words = 0\n"+("min-places = 1\n" if r!="denied-alternative" else "") for r in H))
def lint(d):
    r=subprocess.run([B,"lint","--format","json",d],cwd=D,capture_output=True,text=True)
    if not r.stdout: sys.exit(r.stderr[:900])
    return [(x["rule"],os.path.relpath(os.path.join(D,x["path"]),d),x["line"]) for x in json.loads(r.stdout) if x["rule"] in R]
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
def pw(d): r=subprocess.run([B,"query","--json","--path",d,"(file :prosewords (>= 300) @w) @f"],capture_output=True,text=True); return {os.path.relpath(x["f"]["address"],d):float(x["w"]) for x in json.loads(r.stdout)}
with ThreadPoolExecutor(4) as e: L=dict(zip(J,e.map(lint,J.values()))); PW=dict(zip(J,e.map(pw,J.values())))
pickle.dump((L,PW),open(S+"gram/shipf.pkl","wb")); C=collections.Counter((g,f,r) for g,v in L.items() for r,f,_ in v)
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
print(f"{'':24s}"+"".join(f"{(a[:7]+' '+b[:1]):>10s}" for a,b in K)); print(f"{'docs':24s}"+"".join(f"{len(G[k]):10d}" for k in K)); best={}
for r in H:
    for m in np.arange(.25,8.1,.25):
        ok=lambda g,f,w,m=m:C[g,f,r]>=2 and 1000*C[g,f,r]/w>m
        if sh(K[0],ok)<=4 and sh(K[1],ok)<=4: best[r]=m; break
    print(f"{r:18s} {best[r]:5.2f} "+"".join(f"{sh(k,ok):10.1f}" for k in K))
for r in("missing-that","needless-own"): print(f"{r:18s}   any "+"".join(f"{sh(k,lambda g,f,w:C[g,f,r]>=1):10.1f}" for k in K))
new=["joined-and","unchanged-state","stock-image"]; 
for n in(1,2,3): print(f"{n}+ of the new ones      "+"".join(f"{sh(k,lambda g,f,w:sum(C[g,f,r]>=2 and 1000*C[g,f,r]/w>best[r] for r in new)+(C[g,f,'missing-that']>=1)>=n):10.1f}" for k in K))
al=["acting-thing","trailing-so","absent-subject","unmet-noun"]+new; lim={"acting-thing":.75,"trailing-so":2.25,"absent-subject":1.5,"unmet-noun":3,**{r:best[r] for r in new}}
for n in(1,2,3): print(f"{n}+ of seven habits      "+"".join(f"{sh(k,lambda g,f,w:sum(C[g,f,r]>=2 and 1000*C[g,f,r]/w>lim[r] for r in al)>=n):10.1f}" for k in K))
