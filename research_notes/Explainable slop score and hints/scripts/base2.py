import os
import json,subprocess,pickle,re,sys,collections
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
G={"fresh-"+g:S+"q/fresh/"+g for g in __import__("os").listdir(S+"q/fresh")}; G.update({h+"-"+g:S+f"q/bench/{h}/{g}" for h in("dev","test") for g in("docs-human","repo-human","readme-human","web-human","paper-human","wiki-human","pr-human","pr-opus5","repo-opus4","repo-opus5")})
def q(d,p): r=subprocess.run([B,"query","--json","--path",d,p],capture_output=True,text=True); return json.loads(r.stdout or "[]")
def one(kv):
    g,d=kv; F={}
    for r in q(d,"(file :node ?n :node ?n :prosewords (>= 100) @w) @s"): F[r["s"]["address"]]=dict(s=[],p=[],big=[],w=float(r["w"]))
    key=lambda a:re.match(r"(.*?\.md)",a).group(1)
    for r in q(d,"(sentence :node ?n :node ?n :prose /.+/ @p :prosewords /.+/ @w) @s"):
        k=key(r["s"]["address"])
        if k in F: F[k]["s"].append((r["p"],float(r["w"])))
    for r in q(d,"(paragraph :node ?n :node ?n :prosewords /.+/ @w) @s"):
        k=key(r["s"]["address"])
        if k in F: F[k]["p"].append(float(r["w"]))
    P={x["path"]:float(next(v for k,v in x["values"].items() if "score" in k)) for x in json.loads(subprocess.run([B,"lint","--format","json","--values",d],cwd=S+"q/sc",capture_output=True,text=True).stdout or "[]") if x["rule"]=="ai-wording"}
    for k in F: F[k]["score"]=P.get(k,0.)
    return g,F
with ThreadPoolExecutor(6) as e: R=dict(e.map(one,G.items()))
pickle.dump(R,open(S+"m/base2.pkl","wb")); print({g:(len(F),sum(v["score"]>0 for v in F.values())) for g,F in R.items()})
