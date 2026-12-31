# hits of draft rules per file in all groups, pairs and SlopBench sentences; prints rates and the share of guides over a limit
import json,subprocess,os,sys,pickle,collections,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ.get("SATZ",os.environ["SATZ"]); sys.path.insert(0,S+"praise")
MOD=os.path.abspath(sys.argv[1]); OUT=sys.argv[2]; os.chdir(S+"praise")
from cand import groups
from lib import *
MODN="drafts"; D=S+"gram/cfg"; os.makedirs(D+"/.satz/lint",exist_ok=True)
import re
t=open(MOD).read(); head,body=t.split("# Drafts",1); rules_=re.findall(r"(?m)^\(rule ([\w-]+) .*$",body); lines=[l for l in body.splitlines() if l.startswith("(rule ")]
open(D+"/.satz/lint/drafts.md","w").write(head+"# Drafts\n\n"+"\n\n".join(f"## {r}\n\nDraft.\n\n```sq\n{l}\n```" for r,l in zip(rules_,lines))+"\n")
open(D+"/satz.toml","w").write('[lint]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
def lint(d):
    r=subprocess.run([B,"lint","--format","json",d],cwd=S+"gram/cfg",capture_output=True,text=True)
    if r.stderr.strip(): sys.exit(r.stderr[:900])
    return [(x["rule"],os.path.relpath(os.path.join(S+"gram/cfg",x["path"]),d),x["line"]) for x in json.loads(r.stdout or "[]")]
J=groups(); J={k:v for k,v in J.items() if "readme-human" not in k or 1}; J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
if not os.path.isdir(S+"gram/sb"):
    for h in("dev","test"):
        T=pd.read_pickle(S+f"praise/rd/sq_{h}/sent.pkl"); T["t"]=T.sent.str.strip().str.replace("\n"," "); T["q"]=T.nc>0; L=T.groupby("t").agg(q=("q","max"),w=("words","max")).reset_index()
        for i in range(0,len(L),200): os.makedirs(S+f"gram/sb/{h}",exist_ok=True); open(S+f"gram/sb/{h}/{i//200:03d}.md","w").write("\n\n".join(L.t[i:i+200])+"\n")
        L.to_pickle(S+f"gram/sb_{h}.pkl")
J["sb-dev"]=S+"gram/sb/dev"; J["sb-test"]=S+"gram/sb/test"
with ThreadPoolExecutor(4) as e: L=dict(zip(J,e.map(lint,J.values())))
pickle.dump(L,open(S+f"gram/{OUT}","wb")); rules=sorted({r for v in L.values() for r,_,_ in v})
W=load("cand2.pkl")[["g","f","w","genre","cls","half"]]; C=collections.Counter((g,f,r) for g,v in L.items() for r,f,_ in v)
A=W[(W.w>=300)&W.genre.isin(["guide","readme"])].copy()
for r in rules: A[r]=[C[g,f,r] for g,f in zip(A.g,A.f)]
K=[("praised","dev"),("human","dev"),("praised","test"),("human","test"),("opus4","test"),("opus5","dev"),("opus5","test")]; sel={k:A[(A.cls==k[0])&(A.half==k[1])] for k in K}
def pw(g):
    d={}; 
    for f in os.listdir(J[g]): d[f]=len(open(f"{J[g]}/{f}",errors="replace").read().split())
    return d
PW={g:pw(g) for g in("pair-human","pair-opus")}
def share(x,r,m): 
    h=(x[r]>=2)&(1000*x[r]/x.w>m); return 100*(h.groupby(x.g).mean().mean() if x.cls.iloc[0]=="praised" else h.mean())
SB=pd.concat([pd.read_pickle(S+f"gram/sb_{h}.pkl").assign(h=h) for h in("dev","test")]).reset_index(drop=True); off={"dev":0,"test":(SB.h=="dev").sum()}
print("per 1,000 words, share of guides over the limit; readers: share of quoted among hits / length-matched rest")
for r in rules:
    rate=[1000*(x[r].sum()/x.w.sum() if c!="praised" else (x.groupby("g")[r].sum()/x.groupby("g").w.sum()).mean()) for (c,_),x in sel.items()]
    best=next((m for m in np.arange(0,12,.25) if share(sel["human","dev"],r,m)<=4 and share(sel["praised","dev"],r,m)<=4),12)
    p=[1000*sum(C[g,f,r] for f in PW[g])/sum(PW[g].values()) for g in PW]; ps=[sum(C[g,f,r]>=2 and 1000*C[g,f,r]/w>best for f,w in PW[g].items() if w>=300) for g in PW]
    ix=[off[h]+int(f[:3])*200+(l-1)//2 for h in("dev","test") for rr,f,l in L["sb-"+h] if rr==r]; H=SB.loc[sorted(set(ix))]; R=SB.drop(H.index); b=lambda x:(x.w//6).clip(upper=6); m=R.q.groupby(b(R)).mean()
    print(f"{r:14s} rate "+" ".join(f"{c[0][:2]}{h[0]}:{v:.2f}" for (c,h),v in zip(K,rate))+f" | max {best:.2f}: "+" ".join(f"{c[0][:2]}{h[0]} {share(sel[c,h],r,best):.0f}%" for c,h in K)+f" | pairs h/o rate {p[0]:.2f}/{p[1]:.2f} docs {ps[0]}/{ps[1]} | readers n={len(H)} {100*H.q.mean():.1f}% vs {100*b(H).map(m).mean():.1f}%")
