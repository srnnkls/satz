# how often readers quoted a sentence with a finding, against other sentences of the same length; by half of SlopBench
import json,subprocess,os,re,numpy as np,pandas as pd
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; D=S+"gram/cfg8"; os.makedirs(D,exist_ok=True); H="acting-thing trailing-so absent-subject unmet-noun joined-and unchanged-state stock-image denied-alternative".split(); R=H+["missing-that","needless-own"]
open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar","std/clarity"]\n'+"".join(f"[lint.config.{r}]\nmax = 0\nmin-words = 0\n"+("min-places = 1\n" if r!="denied-alternative" else "") for r in H)); rg=np.random.default_rng(1)
for h in("dev","test"):
    T=pd.read_pickle(S+f"gram/sb_{h}.pkl").reset_index(drop=True); b=(T.w//6).clip(upper=6); X=json.loads(subprocess.run([B,"lint","--format","json",S+f"gram/sb/{h}"],cwd=D,capture_output=True,text=True).stdout)
    for r in R:
        ix=sorted({int(os.path.basename(x["path"])[:3])*200+(x["line"]-1)//2 for x in X if x["rule"]==r}); m=pd.Series(False,index=T.index); m[ix]=True; base=T.q[~m].groupby(b[~m]).mean(); f=lambda i:T.q[i].mean()/b[i].map(base).mean(); bs=[f(rg.choice(ix,len(ix))) for _ in range(300)]
        print(f"{h} {r:18s} n={len(ix):4d} quoted {100*T.q[ix].mean():.1f}% others {100*b[ix].map(base).mean():.1f}% x{f(ix):.2f} [{np.quantile(bs,.025):.2f},{np.quantile(bs,.975):.2f}]")
