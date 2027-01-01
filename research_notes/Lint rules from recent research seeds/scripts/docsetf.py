# shares of documents with a finding on the sets of the docs tables, with the limits as shipped
import json,subprocess,os,sys,collections
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups; from lib import NAMED,hsh
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"; D=S+"gram/cfg7"; os.makedirs(D,exist_ok=True); open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar","std/clarity","slop"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
def lint(d): r=subprocess.run([B,"lint","--format","json",d],cwd=D,capture_output=True,text=True); return {(x["rule"],x["path"]) for x in json.loads(r.stdout or "[]")}
R="acting-thing trailing-so absent-subject unmet-noun joined-and unchanged-state needless-own what-cleft verdict-opener missing-that stock-image denied-alternative slop".split(); H=set(R[:6])|{"stock-image"}
def row(name,gs):
    n=0;c=collections.Counter();k2=collections.Counter()
    for g in gs:
        L=lint(J[g]); n+=sum(f.endswith(".md") for _,_,fs in os.walk(J[g]) for f in fs); c.update(r for r,_ in L); k=collections.Counter(p for r,p in L if r in H-{"stock-image"}); [k2.update([i]) for v in k.values() for i in(1,2,3) if v>=i]
    return f"{name:14s} n={n:4d} "+" ".join(f"{r} {100*c[r]/n:.1f}" for r in R)+f" | habits of std/grammar: one {100*k2[1]/n:.1f} two {100*k2[2]/n:.1f} three {100*k2[3]/n:.1f}"
Q=[("praised test",[g for g in NAMED if hsh(g)]),("human repo",["test-repo-human"]),("human pep/rfc",["test-docs-human"]),("opus4 repo",["test-repo-opus4"]),("opus5 repo",["test-repo-opus5"]),("pair human",["pair-human"]),("pair opus",["pair-opus"])]
with ThreadPoolExecutor(4) as e: print("\n".join(e.map(lambda q:row(*q),Q)))
