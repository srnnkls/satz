import json,subprocess,sys,os,numpy as np,pickle
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; half=sys.argv[1]
G=["docs-human","repo-human","readme-human","pr-human","web-human","wiki-human","paper-human","repo-opus4","repo-opus5","pr-opus5","lampnf-pre","lampnf-post"]
D="packed interrupted packed-items packed-cells tailed additive bare unnamed hedged".split()
Q="(import std/clarity) (file :prosewords (>= 100) @w) @f (group @f @w "+" ".join(f"(count [({d})] @{d})" for d in D)+")"
def run(g):
    d=f"{S}q/bench/{half}/{g}"; r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[:900])
    M={x["f"]["address"]:x for x in json.loads(r.stdout)}
    s=json.loads(subprocess.run([B,"lint","--format","json","--values",d],cwd=S+"q/sc",capture_output=True,text=True).stdout or "[]")
    P={x["path"]:float(next(v for k,v in x["values"].items() if "score" in k)) for x in s if x["rule"]=="ai-wording"}
    return g,[(p,P.get(p,0.),float(x["w"]),[float(x[k]) for k in D]) for p,x in M.items()]
if __name__=="__main__":
    with ThreadPoolExecutor(4) as e: R=dict(e.map(run,G))
    pickle.dump((D,R),open(S+f"q/joint_{half}.pkl","wb")); K=len(D[:6])
    print("group           n  score>40 | packed marks/1000w: median p90 p95 | all marks: median p90 p95 | corr(score,packed)")
    for g,L in R.items():
        s=np.array([x[1] for x in L]); w=np.array([x[2] for x in L]); c=np.array([x[3] for x in L]); a=1000*c.sum(1)/w; b=1000*c.sum(1)/w; q=lambda v:" ".join(f"{np.quantile(v,z):6.1f}" for z in(.5,.9,.95))
        print(f"{g:13s}{len(L):4d}  {100*(s>40).mean():5.1f}%  | {q(a)} | {q(b)} | {np.corrcoef(s,a)[0,1]:.2f}   both(>40 & packed>=2): {100*((s>40)&(a>=2)).mean():5.1f}%  only score {100*((s>40)&(a<2)).mean():5.1f}%  only marks(>=4) {100*((s<=40)&(a>=4)).mean():5.1f}%")
