# plain sentences only, fixed runs of words, shuffled weights, word subsets; feats.py and final_0.pkl come from ../satz_rule
import json,re,os,sys,subprocess as sp,pickle,numpy as np
sys.path.insert(0,"."); sys.path.insert(0,"../rule"); from neutral import neutral,sentences; from feats import grams,APO
D=json.load(open("scored.json")); auc=lambda p,q:float(np.mean([(x>q).mean()+(x==q).mean()/2 for x in p])); T={}
for g in D:
    os.makedirs(f"neu-{g}",exist_ok=True)
    for r in D[g]:
        t=open(f"wild-{g}/{r[0]['name']}.md").read(); T[r[0]["name"]]=(g,t); n=neutral(t,250)
        if n: open(f"neu-{g}/{r[0]['name']}.md","w").write(n)
open("neu.toml","w").write(open("ai.toml").read().replace("max = -100000","max = -100000\nmin-words = 100")); S={}
for g in D: S[g]={os.path.basename(d["path"])[:-3]:d["values"]["@score"] for d in json.loads(sp.run(["../target/release/satz","lint","--config","neu.toml","--format","json","--values",f"neu-{g}/"],capture_output=True,text=True).stdout)}
a,h=(np.array(list(S[g].values())) for g in("ai","human")); print(f"250 words of plain sentences: Claude {len(a)}, human {len(h)}; medians {np.median(a):.0f} {np.median(h):.0f}; AUC {auc(a,h):.3f}; above 20: {np.mean(a>20):.3f} {np.mean(h>20):.3f}; caught at the human 99th percentile ({np.quantile(h,.99):.0f}): {np.mean(a>np.quantile(h,.99)):.2f}")
# what form is left in the plain sentences: length of sentences and words
from sklearn.linear_model import LogisticRegression as LR; from sklearn.model_selection import cross_val_predict; from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline
def f2(p): t=open(p).read(); s=re.split(r"(?<=\.)\s+",t); l=[len(x.split()) for x in s if x.strip()]; w=t.split(); return [np.mean(l),np.std(l),t.count(",")/len(w),np.mean([len(x) for x in w]),t.count("Foo")/len(w),sum(x[0].isupper() for x in w)/len(w),sum(any(c.isdigit() for c in x) for x in w)/len(w),t.count("-")/len(w),t.count("'")/len(w)]
nm=[(g,n) for g in S for n in S[g]]; X=np.array([f2(f"neu-{g}/{n}.md") for g,n in nm]); Y=np.array([g=="ai" for g,_ in nm]); p=cross_val_predict(make_pipeline(StandardScaler(),LR()),X,Y,cv=10,method="predict_proba")[:,1]; print("form left in them, AUC",round(auc(p[Y],p[~Y]),3))
# same text cut into runs of 20 words, so that sentence length plays no part; then weights shuffled among words of similar frequency
v,W=pickle.load(open("../rule/final_0.pkl","rb"))[400]; W=np.array(list(map(float,W))); pos={x:i for i,x in enumerate(v)}; C=np.zeros((len(nm),len(v)))
for i,(g,n) in enumerate(nm):
    w=" ".join(sentences(T[n][1])).split()[:240]; w=[re.sub(r"[.,:]+$","",x) for x in w]
    for j in range(0,240,20):
        for x in grams(" ".join(w[j:j+20])):
            if x in pos: C[i,pos[x]]+=1000/240
s=C@W; print(f"twelve runs of 20 words: AUC {auc(s[Y],s[~Y]):.3f}, medians {np.median(s[Y]):.0f} {np.median(s[~Y]):.0f}")
fr=C.mean(0); o=np.argsort(fr); rng=np.random.default_rng(1); A=[]
for _ in range(2000):
    q=W.copy()
    for b in range(0,len(o),20): k=o[b:b+20]; q[k]=W[rng.permutation(k)]
    z=C@q; A.append((np.median(z[Y])-np.median(z[~Y]),auc(z[Y],z[~Y])))
A=np.array(A); print(f"shuffled weights, 2,000 times: gap median {np.median(A[:,0]):.0f}, 95% range {np.quantile(A[:,0],.025):.0f} to {np.quantile(A[:,0],.975):.0f}, largest {A[:,0].max():.0f}; AUC median {np.median(A[:,1]):.2f}, largest {A[:,1].max():.2f}; real gap {np.median(s[Y])-np.median(s[~Y]):.0f}")
# words tied to a document type among human texts: drop those that differ most between human READMEs and other human documents
rd={r[0]["name"] for r in D["human"] if os.path.basename(r[0]["path"]).lower().startswith("readme")}; R=np.array([n in rd for _,n in nm]); hum=~Y; d=(C[hum&R].mean(0)-C[hum&~R].mean(0))/(C[hum].std(0)+1e-9); keep=np.abs(d)<np.quantile(np.abs(d),.5); z=C[:,keep]@W[keep]; print(f"without the half of the words that vary most by human document type: AUC {auc(z[Y],z[~Y]):.3f}")
func=set("the a an and or of to in on at by for from with that this these those it its is are was were be been as than but not no if so all every each same own who whose what which how when where whether through over within before until without across onto toward rather never still once most".split()); keep=np.array([all(t in func for t in x.split()) for x in v]); z=C[:,keep]@W[keep]; print(f"function words only ({keep.sum()}): AUC {auc(z[Y],z[~Y]):.3f}")
