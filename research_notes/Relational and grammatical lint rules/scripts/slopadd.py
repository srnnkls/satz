# what two grammar habits add to slop, on the held-out sets of the docs tables
import json,subprocess,os,sys,collections
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups,B; from lib import NAMED,hsh
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"; D=S+"gram/cfg4"; os.makedirs(D,exist_ok=True); open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar","slop"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
H={"acting-thing","trailing-so","absent-subject","unmet-noun"}
for name,gs in [("praised",[g for g in NAMED if hsh(g)])]+[(g,[g]) for g in("test-repo-human","test-docs-human","test-repo-opus4","test-repo-opus5","pair-human","pair-opus")]:
    n=a=b=c=0
    for g in gs:
        r=subprocess.run([B,"lint","--format","json",J[g]],cwd=D,capture_output=True,text=True); P=collections.defaultdict(set); [P[x["path"]].add(x["rule"]) for x in json.loads(r.stdout or "[]")]
        n+=sum(f.endswith(".md") for _,_,fs in os.walk(J[g]) for f in fs); s={p for p,v in P.items() if "slop" in v}; t={p for p,v in P.items() if len(v&H)>=2}; a+=len(s); b+=len(t); c+=len(s|t)
    print(f"{name:16s} n={n} slop {100*a/n:.1f} two habits {100*b/n:.1f} either {100*c/n:.1f}")
