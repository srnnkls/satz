# counts of the std/grammar passages for every text of the reader-preference sources
import json,subprocess,pickle,sys,os
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
g=open(os.environ["REPO"]+"/crates/satz/std/grammar.md").read(); import re
rx=lambda r:re.search(r'\(rule '+r+r'\b.*?(#"(?:[^"\\]|\\.)*")',g,re.S)[1]
D=dict(acting="(acting)",consequence="(consequence)",absent="(absent)",unmet="(unmet ?noun)",own="(sentence :prose "+rx("needless-own")+")",cleft="(sentence :prose "+rx("what-cleft")+")",verdict="(sentence :prose "+rx("verdict-opener")+")")
Q="(import std/grammar) (file :prosewords (>= 50) @w) @f (group @f @w "+" ".join(f"(count [{p}] @{k})" for k,p in D.items())+")"
def run(d):
    r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[:600])
    return {x["f"]["address"]:dict(w=float(x["w"]),**{k:float(x[k]) for k in D}) for x in json.loads(r.stdout or "[]")}
out={}; J=[("m",S+"m/text/"+k) for k in sorted(os.listdir(S+"m/text"))]+[("si",S+"m/text_si/"+k) for k in sorted(os.listdir(S+"m/text_si"))]+[("dp",S+"m/text_dp/0")]
with ThreadPoolExecutor(4) as e:
    for (n,d),r in zip(J,e.map(lambda j:run(j[1]),J)): out.setdefault(n,{}).update({os.path.basename(k)[:-3]:v for k,v in r.items()})
pickle.dump(out,open(S+"m/gmarks.pkl","wb")); print({k:len(v) for k,v in out.items()},{n:{k:sum(v[k] for v in o.values()) for k in D} for n,o in out.items()})
