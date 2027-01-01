# does slop gain from the new habits? score from comb.pkl, marks counted again with the current modules
import json,subprocess,os,sys,pickle,collections,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; sys.path.insert(0,S+"praise"); cwd=os.getcwd(); os.chdir(S+"praise"); from cand import groups; J=groups(); os.chdir(cwd); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
for h in("dev","test"):
    for k in os.listdir(S+f"q/bench/{h}"): J.setdefault(f"{h}-{k}",S+f"q/bench/{h}/{k}")
C=pd.read_pickle("comb.pkl"); E="coloned dashed negated denied announced interrupted".split()
Q="(import std/clarity) (import std/grammar) (file :prosewords (>= 1) @w) @f (group @f @w "+" ".join(f"(count [({k})] @{k})" for k in E+["acting","consequence","absent","joined","imaged","unchanging"])+" (count (sentence :prosewords (> 40)) @long) (count (paragraph :prosewords (> 150)) @longp))"
def run(g):
    r=subprocess.run([B,"query","--json","--path",J[g],Q],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[:500])
    return [dict(g=g,f=os.path.relpath(x["f"]["address"],J[g]),**{k:float(v) for k,v in x.items() if k!="f"}) for x in json.loads(r.stdout or "[]")]
gs=[g for g in C.g.unique() if g in J]; print(len(gs),"groups; missing",[g for g in C.g.unique() if g not in J])
with ThreadPoolExecutor(4) as e: M=pd.DataFrame([x for r in e.map(run,gs) for x in r])
X=C[["g","f","h","score","marks"]].merge(M,on=["g","f"]); b8=E+["long","longp"]; b11=b8+["acting","consequence","absent"]; X["old"]=1000*X[b11].sum(axis=1)/X.w; X.to_pickle("slopvar.pkl"); print(len(C),len(X),"corr of marks",np.corrcoef(X.marks,1000*X[b8].sum(axis=1)/X.w)[0,1].round(3))
