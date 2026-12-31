import sys,re
from phrases import *
import numpy as np,pandas as pd,hashlib,subprocess,os,json
S=os.environ["WORK"]+"/"; half=sys.argv[1]; ev=lambda t:int(hashlib.sha1(t.encode()).hexdigest(),16)%2==0
p=pd.read_parquet(S+"m/sb/data/human_preferences/test.parquet"); q=p[p.task_id.map(lambda t:ev(t)==(half=="dev"))].reset_index(drop=True); d=f"{S}praise/rd/sq_{half}/"; os.makedirs(d,exist_ok=True); q.to_pickle(d+"sb_dev.pkl")
A=open(S+"mine_edits/sb1.py").read(); A=A[A.index("ex=[c for"):]; A="import pandas as pd,re\nq=pd.read_pickle('sb_dev.pkl')\n"+A; C=open(S+"mine_edits/sb3.py").read(); C=C[:C.index("print(len(S)")]
for n,c in(("a.py",A),("b.py",C)):
    open(d+n,"w").write(c); r=subprocess.run([sys.executable,n],cwd=d,capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[-600:])
T=pd.read_pickle(d+"sent.pkl"); T["text"]=T.sent.str.strip()
src=open(os.environ["REPO"]+"/crates/satz/std/clarity.md").read(); R={}
for n in("coloned","dashed","negated","denied","interrupted"):
    b=src[src.index(f"(define ({n})"):]; b=b[:b.index("\n(rule")]; L=re.findall(r'(not )?#"(.*?)"\)',b,re.S) or re.findall(r'(not )?#"(.*?)"',b,re.S); R[n]=[(bool(a),x) for a,x in re.findall(r'(not )?#"((?:[^"]|"(?=\S*\\))*?)"',b,re.S)]
R["announced"]=[(False,rx(tables(os.environ["REPO"]+"/crates/satz/std/clarity.md"),"remarks").pattern)]
def flag(pt): return pt if pt.startswith("(?i)") or "(?i:" in pt else pt
R["semicoloned"]=[(False,";")]; R["bracketed"]=[(False,r"\([^()]*[A-Za-z][^()]*\s[^()]*\s[^()]*\)")]; R["absolute"]=[(False,r"(?i)\b(?:every|everything|never|nothing|exactly|exact|whole)\b")]
M=pd.DataFrame({n:[all(bool(re.search(flag(x),s))!=neg for neg,x in L) for s in T.text] for n,L in R.items()},index=T.index); M["long"]=T.text.str.split().str.len()>40
q1=T.nc>0; good=T.pref&~q1&(T.npr==0)&~T.text.isin(set(T.text[q1])); a=T[q1].drop_duplicates("text").index; b=T[good].drop_duplicates("text").index; k=M.sum(axis=1); ts=np.array(sorted(T.task.unique())); rg=np.random.default_rng(1)
print(half,"tasks",len(ts),"sentences quoted as bad",len(a),"unquoted in preferred essays",len(b))
def row(n,z):
    x,y=z[a].groupby(T.task[a]).agg(["sum","size"]).reindex(ts).fillna(0).to_numpy(float),z[b].groupby(T.task[b]).agg(["sum","size"]).reindex(ts).fillna(0).to_numpy(float); bs=[]
    for _ in range(500): j=rg.integers(0,len(ts),len(ts)); u,v=x[j].sum(0),y[j].sum(0); bs.append((u[0]/u[1])/max((v[0]+.5)/v[1],1e-9))
    print(f"{n:16s} quoted {z[a].mean():.3f}  unquoted {z[b].mean():.3f}  ratio {z[a].mean()/max(z[b].mean(),1e-9):.2f} [{np.quantile(bs,.025):.2f}, {np.quantile(bs,.975):.2f}]")
for c in M: row(c,M[c])
row("any mark",k>=1); row("two or more",k>=2); row("three or more",k>=3)
