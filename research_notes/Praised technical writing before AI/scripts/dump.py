import json,subprocess,pickle,re,sys,os,collections
from concurrent.futures import ThreadPoolExecutor
import os; S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
G={"p-"+n:S+"praise/md/"+n for n in sorted(os.listdir(S+"praise/md"))}
G.update({"fresh-"+g:S+"q/fresh/"+g for g in("OpusFable5x","Opus4x","humanbefore2022")}); G.update({h+"-"+g:S+f"q/bench/{h}/{g}" for h in("dev","test") for g in("docs-human","repo-human","readme-human","repo-opus4","repo-opus5")})
only=sys.argv[1:]
if only: G={k:v for k,v in G.items() if k in only}
Q1="[(sentence :node ?n :prose ?p) (paragraph :node ?n :prose ?p) (heading :node ?n :prose ?p)] @s"
Q2="[(item :node ?n) (code :node ?n) (table :node ?n) (list :node ?n) (quote :node ?n)] @s"
def one(kv):
    g,d=kv; F=collections.defaultdict(list)
    for q in(Q1,Q2):
        r=subprocess.run([B,"query","--json","--path",d,q],capture_output=True,text=True)
        if not r.stdout: print(g,r.stderr[:200]); continue
        for x in json.loads(r.stdout):
            s=x["s"]; k=re.match(re.escape(d)+r"/(.*?\.md)(?:#|$)",s["address"])[1] if s["address"].startswith(d) else s["address"]
            F[k].append((q is Q1,int(x["?n"]),s["type"],s["lines"][0],s["lines"][1],s["text"],s.get("attrs",{}),x.get("?p","")))
    for k in F: F[k].sort(key=lambda t:(t[3],t[0]*0,t[1]))
    pickle.dump(dict(F),open(S+f"praise/dump/{g}.pkl","wb")); return g,len(F),sum(len(v) for v in F.values())
os.makedirs(S+"praise/dump",exist_ok=True)
with ThreadPoolExecutor(4) as e:
    for r in e.map(one,G.items()): print(*r,end=" | ")
