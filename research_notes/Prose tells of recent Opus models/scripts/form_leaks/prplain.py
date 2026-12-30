# first 120 words of plain sentences of each pull request description of ../rule_run
import os,json,sys,subprocess as sp,numpy as np,random
sys.path.insert(0,"."); from neutral import sentences
auc=lambda p,q:float(np.mean([(x>q).mean()+(x==q).mean()/2 for x in p])); S={}
for g in("pr-human","pr-opus5","pr-opus5.5","pr-opus5.6"):
    d=f"../run/corpus/{g}"; fs=sorted(os.listdir(d)); random.seed(1); random.shuffle(fs); os.makedirs("prplain/"+g,exist_ok=True)
    for f in fs[:9306]:
        s=sentences(open(f"{d}/{f}").read()); o=[]; k=0
        for x in s:
            o.append(x); k+=len(x.split())
            if k>=120: open(f"prplain/{g}/{f}","w").write(" ".join(o)+"\n"); break
    S[g]=np.array([x["values"]["@score"] for x in json.loads(sp.run(["../target/release/satz","lint","--config","neu.toml","--format","json","--values",f"prplain/{g}/"],capture_output=True,text=True).stdout)])
h=S["pr-human"]; T=np.quantile(h,.99); print("first 120 words of plain sentences; human",len(h),"99th percentile",round(T),"above 20:",round(np.mean(h>20),3))
for g in S: print(g,len(S[g]),"median",round(np.median(S[g])),"AUC",round(auc(S[g],h),3) if g!="pr-human" else "","caught at 1%",round(np.mean(S[g]>T),2))
