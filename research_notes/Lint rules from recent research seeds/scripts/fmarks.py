# counts of the new defines as shipped, for every text of the reader-preference sources
import json,subprocess,pickle,sys,os,re
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; g=open(os.environ["REPO"]+"/crates/satz/std/grammar.md").read()
mt=re.search(r"\(rule missing-that.*?(\(sentence.*?\)) @s\)\n```",g,re.S)[1].replace(" @m","")
D=dict(joined="(joined)",unchanged="(unchanging)",imaged="(imaged)",denied2="(denied)",that=mt)
Q="(import std/clarity) (import std/grammar) (file :prosewords (>= 50) @w) @f (group @f @w "+" ".join(f"(count [{p}] @{k})" for k,p in D.items())+")"
def run(d):
    r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[:600])
    return {x["f"]["address"]:dict(w=float(x["w"]),**{k:float(x[k]) for k in D}) for x in json.loads(r.stdout or "[]")}
out={}; J=[("m",S+"m/text/"+k) for k in sorted(os.listdir(S+"m/text"))]+[("si",S+"m/text_si/"+k) for k in sorted(os.listdir(S+"m/text_si"))]+[("dp",S+"m/text_dp/0")]
with ThreadPoolExecutor(4) as e:
    for (n,d),r in zip(J,e.map(lambda j:run(j[1]),J)): out.setdefault(n,{}).update({os.path.basename(k)[:-3]:v for k,v in r.items()})
pickle.dump(out,open(S+"m/nmarks.pkl","wb")); print({n:{k:int(sum(v[k] for v in o.values())) for k in D} for n,o in out.items()})
