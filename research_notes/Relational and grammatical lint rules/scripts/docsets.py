# shares of documents with a finding on the docs-table sets, with the module's own limits
import json,subprocess,os,sys,collections
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups,B; from lib import NAMED,hsh
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"; D=S+"gram/cfg3"; os.makedirs(D,exist_ok=True); open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
def lint(d): r=subprocess.run([B,"lint","--format","json",d],cwd=D,capture_output=True,text=True); return {(x["rule"],x["path"]) for x in json.loads(r.stdout or "[]")}
R="acting-thing trailing-so absent-subject unmet-noun needless-own what-cleft verdict-opener".split(); H=set(R[:4])
def row(name,gs):
    n=0;c=collections.Counter();two=0;any_=0
    for g in gs:
        L=lint(J[g]); n+=sum(f.endswith(".md") for _,_,fs in os.walk(J[g]) for f in fs); c.update(r for r,_ in L); k=collections.Counter(p for r,p in L if r in H); two+=sum(v>=2 for v in k.values()); any_+=len(k)
    print(f"{name:14s} n={n:4d} "+" ".join(f"{r} {100*c[r]/n:.1f}" for r in R)+f" | any habit {100*any_/n:.1f} two {100*two/n:.1f}")
row("praised test",[g for g in NAMED if hsh(g)]); row("human repo",["test-repo-human"]); row("human pep/rfc",["test-docs-human"]); row("opus4 repo",["test-repo-opus4"]); row("opus5 repo",["test-repo-opus5"]); row("pair human",["pair-human"]); row("pair opus",["pair-opus"])
