import subprocess,json,os,collections
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
from concurrent.futures import ThreadPoolExecutor
def run(d):
    n=len(json.loads(subprocess.run([B,"query","--json","--path",d,"(file :prosewords (>= 300)) @f"],capture_output=True,text=True).stdout or "[]")); a=len(json.loads(subprocess.run([B,"query","--json","--path",d,"(file :prosewords (>= 100)) @f"],capture_output=True,text=True).stdout or "[]"))
    L=json.loads(subprocess.run([B,"lint","--format","json",d],cwd=S+"m/tb",capture_output=True,text=True).stdout or "[]"); return a,n,collections.Counter(r for r,_ in {(x["rule"],x["path"]) for x in L})
J={"fresh "+g:S+"q/fresh/"+g for g in os.listdir(S+"q/fresh")}; J.update({f"{h} {g}":S+f"q/bench/{h}/{g}" for h in("dev","test") for g in("docs-human","readme-human","repo-human","web-human","wiki-human","paper-human","pr-human")})
H=["joined-colon","joined-dash","stacked-negation","denied-alternative","announced-claim","interrupted-sentence","long-sentence","long-paragraph"]
with ThreadPoolExecutor(4) as e:
    for k,(a,n,c) in zip(J,e.map(run,J.values())): print(f"{k:24s} files 100+ {a:4d} 300+ {n:4d} slop {c['slop']:4d} ({100*c['slop']/a:.1f}% / {100*c['slop']/max(1,n):.1f}%)  ",{h:f"{100*c[h]/n:.0f}%" for h in H})
