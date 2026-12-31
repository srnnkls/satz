# per document: prose words, wording score, marks per 1,000 words, counts of the grammar rules; and a hash of the text to find overlaps
import json,subprocess,os,sys,re,pickle,hashlib,collections,pandas as pd
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups; from lib import NAMED,hsh
J={g:d for g,d in groups().items() if g[:2]!="p-" or g in NAMED}; J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
for h in("dev","test"):
    for g in("web-human","wiki-human","paper-human","pr-human","pr-opus5","lampnf-pre","lampnf-post"): J[f"{h}-{g}"]=S+f"q/bench/{h}/{g}"
D=S+"gram/cfg5"; os.makedirs(D,exist_ok=True); H="acting-thing trailing-so absent-subject unmet-noun".split()
open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar","slop"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n[lint.config.slop]\nmax = -100000\nmarks = 0\nmin-words = 0\n'+"".join(f"[lint.config.{r}]\nmax = 0\nmin-words = 0\nmin-places = 1\n" for r in H))
def run(g):
    d=J[g]; w={os.path.relpath(x["f"]["address"],d):float(x["w"]) for x in json.loads(subprocess.run([B,"query","--json","--path",d,"(file :prosewords ?w) @f".replace("?w","(>= 1) @w")],capture_output=True,text=True).stdout or "[]")}
    r=subprocess.run([B,"lint","--format","json",d],cwd=D,capture_output=True,text=True); R=collections.defaultdict(collections.Counter)
    for x in json.loads(r.stdout or "[]"):
        p=os.path.relpath(os.path.join(D,x["path"]),d)
        if x["rule"]=="slop":
            m=re.search(r"wording (-?[\d.]+), above .* has (-?[\d.]+) marked",x["message"]); R[p]["score"]=float(m[1]); R[p]["marks"]=float(m[2])
        else: R[p][x["rule"]]+=1
    return [dict(g=g,f=f,w=n,h=hashlib.sha1(open(f"{d}/{f}","rb").read()).hexdigest(),**R[f]) for f,n in w.items()]
with ThreadPoolExecutor(4) as e: X=pd.DataFrame([r for v in e.map(run,J) for r in v])
X=X.fillna({c:0 for c in X.columns if c not in("score",)}); X.to_pickle(S+"gram/comb.pkl"); print(X.groupby("g").agg(n=("w","size"),noscore=("score",lambda s:s.isna().sum()),score=("score","median"),marks=("marks","median")).round(1).to_string())
