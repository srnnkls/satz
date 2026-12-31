import sys,os,json,subprocess,shutil,numpy as np,pandas as pd,warnings; warnings.filterwarnings("ignore")
S=os.environ["WORK"]+"/"; O=S+"r_measures/out/"; W=S+"q/votes/"; rng=np.random.default_rng(0)
se=pd.concat([pd.read_pickle(O+f"se_{s}.pkl").assign(s=s) for s in("softwareengineering","cs","security","writers")],ignore_index=True); se["g"]=se.s+se.y_grp.astype(str); se["y"]=se.y_score
hs=pd.read_pickle(O+"helpsteer2.pkl"); hs["g"]=hs.y_grp; hs["y"]=hs.y_helpfulness
def run(name,d):
    D=W+name+"/"
    if not os.path.isdir(D):
        os.makedirs(D)
        for i,t in enumerate(d.text): open(f"{D}{i}.md","w").write(str(t))
    ids=sorted(os.listdir(D)); hits={}
    procs=[subprocess.Popen([os.environ["SATZ"],"lint","--format","json"]+[f"{D}{x}" for x in ids[k::4]],cwd=S+"praise/rd/c4",stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True) for k in range(4)]
    for p in procs:
        for x in json.loads(p.communicate()[0]): hits.setdefault(x["rule"],{}).setdefault(int(os.path.basename(x["path"])[:-3]),0); hits[x["rule"]][int(os.path.basename(x["path"])[:-3])]+=1
    return hits
def pair(d,fl,y):
    G=d.assign(fl=fl); G=G[G.groupby("g").fl.transform("nunique")==2]; per=[]
    for _,g in G.groupby("g"):
        A=g[g.fl]; B=g[~g.fl]; w=n=0
        for wa,ya in zip(np.log(A.words),A[y]):
            for wb,yb in zip(np.log(B.words),B[y]):
                if abs(wa-wb)<=.25 and ya!=yb: n+=1; w+=ya<yb
        if n: per.append(w/n)
    p=np.array(per)
    if len(p)<30: return f"n={len(p):5d}  too few"
    b=p[rng.integers(0,len(p),(1000,len(p)))].mean(1); return f"n={len(p):5d}  {p.mean():.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}]"
for name,d,ys in(("votes",se,["y"]),("llm",hs,["y_helpfulness","y_coherence"])):
    d=d.reset_index(drop=True); h=run(name,d); ok=d.words>=100
    for y in ys:
        print("##",name,y,int(ok.sum()))
        for r in sorted(h):
            fl=pd.Series(d.index.isin(list(h[r])),index=d.index); print(f"  {r:22s} {100*fl[ok].mean():5.1f}%  {pair(d[ok],fl[ok],y)}")
