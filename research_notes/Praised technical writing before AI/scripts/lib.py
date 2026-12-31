import pickle,numpy as np,pandas as pd,hashlib,warnings; warnings.filterwarnings("ignore")
NAMED={'p-'+n for n in open('praised.txt').read().split()}
GEN=pickle.load(open("genre.pkl","rb")); hsh=lambda n:int(hashlib.sha1(n.encode()).hexdigest(),16)%2
def load(f):
    R=pickle.load(open(f,"rb")); D={}
    for g,v in R.items():
        d=pd.DataFrame(v).T; d=d.reset_index(names="f"); d["g"]=g; d["genre"]=[GEN.get((g,x),"guide" if "docs" in g or g[:2]=="p-" else "readme") for x in d.f]
        try: d=d[~d.f.isin(set(pickle.load(open(f"overlap_{g}.pkl","rb"))))]
        except FileNotFoundError: pass
        D[g]=d
    A=pd.concat(D.values()); A["cls"]=A.g.map(lambda g:"praised" if g in NAMED else "other" if g[:2]=="p-" else "human" if "human" in g else "opus5" if "pus5" in g or "Fable" in g else "opus4"); A["half"]=[("test" if hsh(g) else "dev") if g[:2]=="p-" else ("test" if g[:4]=="test" else "dev") for g in A.g]; return A
def table(A,rate,min_w=300,genres=("guide","readme"),half="dev"):
    A=A[(A.w>=min_w)&A.genre.isin(genres)&(A.half==half)].copy(); A["r"]=rate(A); out={}
    p=A[A.cls=="praised"]; out["praised"]=p.r.groupby(p.g).mean().mean()
    for c in("human","opus4","opus5"): out[c]=A.r[A.cls==c].mean()
    return out
