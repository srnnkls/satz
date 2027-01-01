# findings per 1,000 words under each profile, on the half of the repositories that chose no rule
import json,subprocess,os,hashlib,collections,numpy as np; from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
V={"human":["human"],"Claude 4.x":["claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"Claude 5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"Claude 5.5":["claude-opus-5.5","claude-opus-5.6","claude-sonnet-5.5","claude-sonnet-5.6","claude-haiku-5.5","claude-fable-5.2"],"Gemini":["gemini"],"Codex":["codex"]}
def w(g): return {os.path.basename(x["f"]["address"]):float(x["w"]) for x in json.loads(subprocess.run([B,"query","--json","--path",S+"vend/docs/"+g,"(file :prosewords (>= 300) @w) @f"],capture_output=True,text=True).stdout)}
GS=[g for v in V.values() for g in v]
with ThreadPoolExecutor(4) as e: W=dict(zip(GS,e.map(w,GS)))
DIS='disable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n'
def run(a):
    p,g=a; d=S+"vend/cfgp-"+p; os.makedirs(d,exist_ok=True); open(d+"/satz.toml","w").write(f'[lint]\nenable = ["std/profile/{p}"]\n'+DIS); L=json.loads(subprocess.run([B,"lint","--format","json",S+"vend/docs/"+g],cwd=d,capture_output=True,text=True).stdout or "[]")
    return a,collections.Counter((x["rule"],os.path.basename(x["path"])) for x in L)
PR=["claude-5","claude-5.5","gemini"]
with ThreadPoolExecutor(4) as e: R=dict(e.map(run,[(p,g) for p in PR for g in GS]))
for p in PR:
    o=[]
    for v,G in V.items():
        n=[];k=[]
        for g in G:
            c=collections.Counter(); r=collections.defaultdict(set)
            for (rule,f),m in R[p,g].items(): c[f]+=m; r[f].add(rule)
            for f,x in W[g].items():
                if not h(M[f"{g}/{f[:-3]}"]["repo"]): n.append(1000*c[f]/x); k.append(len(r[f]))
        o.append(f"{v} {np.median(n):.0f} ({np.median(k):.0f} rules, n={len(n)})")
    print(f"{p:10s} median findings per 1,000 words, median rules per file: "+" | ".join(o))
