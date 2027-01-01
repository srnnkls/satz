# rates of the Gemini habits per document, and the limit that 96 of 100 human and praised documents stay below (development half)
import json,subprocess,os,hashlib,numpy as np; from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
Q='(import std/vendor/gemini) (file :prosewords (>= 300) @w) @f (group @f @w (count [(ensuring)] @e) (count [(emphasized)] @s) (count (sentence :prose (phrase "outlined")) @o))'
def q(d): return {x["f"]["address"]:{k:float(x[k]) for k in("w","e","s","o")} for x in json.loads(subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True).stdout or "[]")}
G={"human":["human"],"gemini":["gemini"],"C4":["claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"],"codex":["codex"]}
P=sorted(os.listdir(S+"praise/md"))
with ThreadPoolExecutor(4) as e:
    R=dict(zip([g for v in G.values() for g in v]+["p-"+p for p in P],e.map(q,[S+"vend/docs/"+g for v in G.values() for g in v]+[S+"praise/md/"+p for p in P])))
D={(k,s):[x for g in v for a,x in R[g].items() if h(M[f"{g}/{os.path.basename(a)[:-3]}"]["repo"])==(s=="dev")] for k,v in G.items() for s in("dev","test")}
for s in("dev","test"): D["praised",s]=[x for p in P if h(p)==(s=="dev") for x in R["p-"+p].values()]
for k in("e","s"):
    r=lambda g,s:np.array([1000*x[k]/x["w"]*(x[k]>=2) for x in D[g,s]])
    for L in(0,1,1.5,2,2.5,3,4,5): print(k,L," ".join(f"{g} {100*(r(g,'dev')>L).mean():.1f}/{100*(r(g,'test')>L).mean():.1f}" for g in("praised","human","gemini","C4","C5","C5.5","codex")))
print("outlined"," ".join(f"{g} {100*np.mean([x['o']>0 for x in D[g,'dev']]):.1f}/{100*np.mean([x['o']>0 for x in D[g,'test']]):.1f} n={len(D[g,'dev'])}+{len(D[g,'test'])}" for g in("praised","human","gemini","C4","C5","C5.5","codex")))
