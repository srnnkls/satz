# usage: bench.py <dir with satz.toml> <dev|test> [rule regexp]: share of files with a finding, and hits per 1,000 words, by group
import sys,subprocess,json,os,re,collections
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; cfg,half=os.path.abspath(sys.argv[1]),sys.argv[2]; pat=sys.argv[3] if len(sys.argv)>3 else "."
ORDER=["docs-human","readme-human","repo-human","wiki-human","web-human","paper-human","pr-human","repo-opus4","repo-opus5","pr-opus5","lampnf-pre","lampnf-post","lamp-pre","lamp-post"]; SAT=os.environ["SATZ"]
def run(g):
    d=f"{S}q/bench/{half}/{g}"; r=subprocess.run([SAT,"lint","--format","json",d],cwd=cfg,capture_output=True,text=True)
    if r.stderr.strip(): sys.exit(r.stderr[:600])
    words=sum(len(open(d+"/"+f).read().split()) for f in os.listdir(d)); L=json.loads(r.stdout or "[]"); L=L if isinstance(L,list) else L.get("findings") or L.get("diagnostics")
    return g,len(os.listdir(d)),words,L
if __name__=="__main__":
    with ThreadPoolExecutor(4) as e: R=list(e.map(run,ORDER))
    F=collections.defaultdict(dict)
    for g,n,w,L in R:
        c=collections.defaultdict(list)
        for x in L: c[x.get("rule") or x.get("code")].append(x.get("path") or x.get("file") or str(x)[:80])
        for k,v in c.items(): F[k][g]=(100*len(set(v))/n,1000*len(v)/w)
    print(f"{'files with a finding, %':24s}"+" ".join(f"{g.replace('human','h').replace('opus','o')[:10]:>10s}" for g in ORDER))
    for k in sorted(F):
        if re.search(pat,k): print(f"{k:24s}"+" ".join(f"{F[k].get(g,(0,0))[0]:10.1f}" for g in ORDER))
    if os.environ.get("RATE"):
        print("hits per 1,000 words")
        for k in sorted(F):
            if re.search(pat,k): print(f"{k:24s}"+" ".join(f"{F[k].get(g,(0,0))[1]:10.2f}" for g in ORDER))
