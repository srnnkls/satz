# hits of acting-thing per verb: documents of 300+ words, human+praised dev vs Opus dev (4 and 5)
import json,subprocess,os,sys,collections,re
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups,B; from lib import NAMED,hsh
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
def cls(g):
    if g in NAMED: return "hum" 
    if g[:2]=="p-" : return None
    if g=="pair-human": return "phum"
    if g=="pair-opus": return "popus"
    return "hum" if "human" in g else "op5" if "pus5" in g or "Fable" in g else "op4"
def run(g):
    r=subprocess.run([B,"lint","--format","json",J[g]],cwd=S+"gram/cfg2",capture_output=True,text=True); c=collections.defaultdict(set); n=collections.Counter()
    for x in json.loads(r.stdout or "[]"):
        if x["rule"]=="acting-thing": v=re.search(r'"(\w+)"',x["message"])[1]; n[v]+=1; c[v].add(x["path"])
    w=sum(len(open(os.path.join(a,f),errors="replace").read().split()) for a,_,fs in os.walk(J[g]) for f in fs if f.endswith(".md")); return g,n,{v:len(p) for v,p in c.items()},w
T=collections.defaultdict(collections.Counter); D=collections.defaultdict(collections.Counter); W=collections.Counter()
gs=[g for g in J if cls(g)]
with ThreadPoolExecutor(4) as e:
    for g,n,d,w in e.map(run,gs): k=cls(g); T[k]+=n; D[k].update(d); W[k]+=w
print(dict(W)); V=set().union(*T.values()); r=lambda k,v:1e5*T[k][v]/W[k]
print(f"{'verb':12s} per 100k: human op4 op5 | docs human op5 | ratio op5/human | pairs h/o")
for v in sorted(V,key=lambda v:-T["op5"][v]): print(f"{v:12s} {r('hum',v):6.2f} {r('op4',v):6.2f} {r('op5',v):6.2f} | {D['hum'][v]:3d} {D['op5'][v]:3d} | {r('op5',v)/max(r('hum',v),.05):6.1f} | {T['phum'][v]}/{T['popus'][v]}")
