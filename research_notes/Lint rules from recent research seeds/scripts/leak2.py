# images chosen from the documents alone (no reader quotes): do readers of the reserved half still object, and does slop still gain?
from fread import *
import re,os
t_=open("../gram/meta.py").read(); IT=[x for x in re.split(r"\|(?![^()]*\))",re.search(r'L="""(.*?)"""',t_,re.S)[1])]
D=pickle.load(open("../skel/dev.pkl","rb")); G={}
for k,v in D.items(): G.setdefault("hp" if k[0] in("praised","human") else k[0],[]).append(" \n".join(x for _,x in v).lower())
W={g:sum(len(x.split()) for x in v) for g,v in G.items()}; rx=lambda x:re.compile(r"\b(?:"+x.rstrip()+r")"+("" if x.endswith(" ") else r"\b"),re.I)
def lift(x): r=rx(x); w={g:1e5*sum(len(r.findall(y)) for y in v)/W[g] for g,v in G.items()}; return (w["o5"]+w["o4"])/2/(w["hp"]+.1),w["o5"]+w["o4"]
LF={x:lift(x) for x in IT}; X=pd.read_pickle("X.pkl"); lw=X.logw; G3=["coloned","dashed","negated","announced","interrupted","long","longp","denied2","_a","_c","_b"]
sb={h:pd.read_pickle(f"../gram/sb_{h}.pkl") for h in("dev","test")}; files={f:open(p).read() for p in [os.path.join(d,f) for d,_,fs in os.walk("text") for f in fs] for f in [os.path.basename(p)[:-3]]}
for m0 in(3,5,8):
    K=[x for x in IT if LF[x][0]>=m0 and LF[x][1]>=1]; R=re.compile("|".join(rx(x).pattern for x in K),re.I); o=[]
    for h,d in sb.items():
        b=(d.w//6).clip(upper=6); m=d.t.map(lambda s:bool(R.search(s))); base=d.q[~m].groupby(b[~m]).mean(); o.append(f"{h} n={int(m.sum())} {100*d.q[m].mean():.1f}% vs {100*b[m].map(base).mean():.1f}%")
    F=FM_.copy(); F["im"]=[1000*len(R.findall(files.get(i,"")))/F.w[i] for i in F.index]
    for nm,q in(("open",P[(P.set=="slopbench")&~P.sealed]),("reserved",P[(P.set=="slopbench")&P.sealed])):
        q=q[q.a.isin(F.index)&q.b.isin(F.index)]; eq=q[np.abs(lw.loc[q.a].to_numpy()-lw.loc[q.b].to_numpy())<=.25]; o.append(f"{nm}: eleven {acc(t(F,G3),q):.3f}/{acc(t(F,G3),eq):.3f} with images {acc(t(F,G3+['im']),q):.3f}/{acc(t(F,G3+['im']),eq):.3f} images alone {acc(F.im,q):.3f}")
    print("lift >=",m0,len(K),"of",len(IT),"|"," | ".join(o))
