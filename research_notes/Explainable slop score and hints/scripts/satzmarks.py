# marks as satz counts them, for every text of every source
import json,subprocess,re,pickle,sys,os
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
D=dict(coloned="(coloned)",dashed="(dashed)",negated="(negated)",denied="(denied)",announced="(announced)",interrupted="(interrupted)",long="(sentence :prosewords (> 40))",longp="(paragraph :prosewords (> 150))",packed="(packed)",semi='(sentence :prose #"; ")')
Q="(import std/clarity) (file :prosewords (>= 50) @w) @f (group @f @w "+" ".join(f"(count [{p}] @{k})" for k,p in D.items())+")"
def run(d):
    r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[:600])
    return {x["f"]["address"]:dict(w=float(x["w"]),**{k:float(x[k]) for k in D}) for x in json.loads(r.stdout or "[]")}
if __name__=="__main__":
    out={}; J=[("m",S+"m/text/"+k) for k in sorted(os.listdir(S+"m/text"))]+[("si",S+"m/text_si/"+k) for k in sorted(os.listdir(S+"m/text_si"))]+[("dp",S+"m/text_dp/0")]+[("fresh-"+g,S+"q/fresh/"+g) for g in os.listdir(S+"q/fresh")]+[(g,S+f"q/bench/{h}/{g}") for h in("dev","test") for g in("docs-human","readme-human","repo-human","web-human","wiki-human","paper-human","pr-human","pr-opus5","repo-opus4","repo-opus5")]
    with ThreadPoolExecutor(4) as e:
        for (n,d),r in zip(J,e.map(lambda j:run(j[1]),J)): out.setdefault(n,{}).update({(os.path.basename(k)[:-3] if n in("m","si","dp") else k):v for k,v in r.items()})
    pickle.dump(out,open(S+"m/satzmarks.pkl","wb")); print({k:len(v) for k,v in out.items()})
