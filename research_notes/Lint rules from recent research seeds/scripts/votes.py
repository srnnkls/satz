# every candidate skeleton against the votes on 87 models, the open essay pairs and the clean-up commits
import sys,os,pickle,re,collections,numpy as np,pandas as pd,multiprocessing as mp,warnings; warnings.filterwarnings("ignore"); H=os.getcwd(); sys.path.insert(0,H); from mine import grams
S=os.environ["WORK"]+"/"
R,out,_,_,_=pickle.load(open("group.pkl","rb")); cs=set(R.index)
def clean(t):
    t=re.sub(r"(?ms)^```.*?^```","",t); t=re.sub(r"`[^`\n]*`","",t); return [s for l in t.split("\n") if not l.startswith(("#","|")) for s in re.split(r"(?<=[.!?])\s+",re.sub(r"^[\s>*\d.-]+|\*\*|\[|\]\([^)]*\)","",l)) if len(s.split())>=3]
def one(p):
    c=collections.Counter(); t=open(p,errors="replace").read(); [c.update(grams(s)&cs) for s in clean(t)]; return os.path.basename(p)[:-3],len(t.split()),c
if __name__=="__main__":
    J={n:[os.path.join(r,f) for r,_,fs in os.walk(S+"m/"+d) for f in fs if f.endswith(".md")] for n,d in(("m","text"),("si","text_si"),("dp","text_dp/0"))}
    os.chdir(S+"m"); sys.path.insert(0,S+"m"); import lock as L
    need={"m":set(L.sb.a)|set(L.sb.b),"si":set(L.FSI.index),"dp":set(L.dp.a)|set(L.dp.b)}; J={n:[p for p in v if os.path.basename(p)[:-3] in need[n]] for n,v in J.items()}; print({n:len(v) for n,v in J.items()},flush=True)
    X={}
    with mp.Pool(4) as p:
        for n,v in J.items():
            r=p.map(one,v,20); ids=[a for a,_,_ in r]; gi={g:i for i,g in enumerate(sorted(cs))}; M=np.zeros((len(r),len(gi)),np.float32)
            for i,(a,w,c) in enumerate(r):
                for g,k in c.items(): M[i,gi[g]]=1000*k/w
            X[n]=pd.DataFrame(M,index=ids,columns=sorted(cs)); X[n]=X[n][~X[n].index.duplicated()]
    from doctest import e,MM,gm; from si_fit import wc
    si=L.si[L.si.a.isin(X["si"].index)&L.si.b.isin(X["si"].index)]; mn=si[np.abs(L.GS.logw.loc[si.a].to_numpy()-L.GS.logw.loc[si.b].to_numpy())<=.15]; sb=L.sb[L.sb.a.isin(X["m"].index)&L.sb.b.isin(X["m"].index)]
    sc=e[["scenario_id","model"]].join(X["si"],how="inner"); V=sc.drop(columns=["model"]).groupby("scenario_id").transform("mean"); Z=(sc[X["si"].columns]-V).groupby(sc.model).mean(); el=-MM.crowd_elo[Z.index]; w=np.minimum(gm,100)[Z.index]
    def ac(s,q): d=s.loc[q.a].to_numpy()-s.loc[q.b].to_numpy(); ww=q.w.to_numpy() if "w" in q else np.ones(len(q)); return (np.where(d>1e-9,1.,np.where(d<-1e-9,0.,.5))*ww).sum()/ww.sum(),(np.abs(d)>1e-9).sum()
    rows={}
    for g in X["si"].columns:
        a,na=ac(X["m"][g],sb); b,nb=ac(X["si"][g],mn); rows[g]=(a,na,wc(Z[g],el,w) if Z[g].std()>0 else 0,b,nb)
    os.chdir(H); T=pd.DataFrame(rows,index="essays ne models index ni".split()).T; R=R.join(T); R.to_pickle("votes.pkl"); print(R[["essays","models","index"]].describe().round(3).to_string())
