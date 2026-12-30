# usage: formban.py <project to leave out>... : form model from the first set, applied to texts of the ban projects and their date-matched controls
import json,os,re,sys,numpy as np,subprocess as sp
src=open("form.py").read(); exec(src[:src.index('print("form only')])
from scipy.stats import fisher_exact,mannwhitneyu
g=GB(random_state=1,subsample=.7).fit(X,Y); l=make_pipeline(StandardScaler(),LR(C=.3)).fit(X,Y); cut=np.quantile(p[Y==0],.98)
def sat(d): 
    o=sp.run(["../target/release/satz","lint","--config","neu.toml","--format","json","--values",d+"/"],capture_output=True,text=True).stdout; return {os.path.basename(x["path"])[:-3]:x["values"]["@score"] for x in json.loads(o or "[]")}
def load(cols):
    out=[]
    for c in cols:
        Sx=sat(c)
        for li in open(c+".jsonl"):
            r=json.loads(li)
            if r["status"]!="ok" or r["repo"] in sys.argv[1:] or not r.get("since"): continue
            if c!="ctl" and any(k not in("none","other") for k in r["credits"]): continue
            for n in [d["name"] for d in r["docs"]]+([r["added"]["name"]] if r["added"] else []):
                t=open(f"{c}/{n}.md").read()
                if n in Sx and len(t.split())>=300: out.append((r["repo"],Sx[n],t))
    f=np.array([[float(feats(t)[n]) for n in N] for _,_,t in out]); pr=(g.predict_proba(f)[:,1]+l.predict_proba(f)[:,1])/2; return [(a,b,q) for (a,b,_),q in zip(out,pr)]
B=load(["banb","banc"]); C=load(["ctl"])
for nm,L in(("ban",B),("control",C)):
    s=np.array([x[1] for x in L]); q=np.array([x[2] for x in L]); m={}; [m.setdefault(x[0],[]).append(x[1]) for x in L]; v=np.array([np.median(a) for a in m.values()])
    print(nm,"texts",len(L),"projects",len(v),"| score median",round(np.median(s)),"above 20:",np.sum(s>20),f"{np.mean(s>20):.0%}","| form looks like Claude (>.5):",np.sum(q>.5),f"{np.mean(q>.5):.0%}","of those above 20:",np.sum(s[q>.5]>20),"| form below .5:",np.sum(q<=.5),"above 20:",np.sum(s[q<=.5]>20),"| project median above 20:",np.sum(v>20),"/",len(v)); globals()["v_"+nm]=v
a,b=v_ban,v_control; print("projects: fisher p %.2g"%fisher_exact([[np.sum(a>20),np.sum(a<=20)],[np.sum(b>20),np.sum(b<=20)]])[1],"rank test p %.2g"%mannwhitneyu(a,b)[1],"AUC %.2f"%auc(b,a))
print("form propensity AUC control over ban %.2f, score AUC %.2f (texts)"%(auc(np.array([x[2] for x in C]),np.array([x[2] for x in B])),auc(np.array([x[1] for x in C]),np.array([x[1] for x in B]))))
