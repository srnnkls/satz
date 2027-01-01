import os,pickle,re,collections,math,sys,numpy as np; sys.path.insert(0,"vend")
from sklearn.metrics import roc_auc_score
R=pickle.load(open("vend/gen1.pkl","rb")); t=open(os.environ["REPO"]+"/crates/satz/std/terms.md").read(); tab=lambda n:set(re.search(rf"(?m)^  {n}: \[(.*)\]$",t)[1].split(", "))
AB=tab("abstract"); ES=tab("established"); PL=tab("plain"); G=["human","praised","gemini","C4","C5","C5.5","codex"]
D=dict(d=0,w=1,x=2,y=3,pos=4,xb=5,yb=6,pb=7,pa=8,use=9,cx=10,cy=11)
def ok(o): return o[2] not in PL and f"{o[2]} {o[3]}" not in ES
def sg(y): return y[:-1] if y.endswith("s") and not y.endswith("ss") else y
def dens(P,uniq=True):
    V=[]
    for g,f,s,n,O in R:
        L=[o for o in O if P(o)]; c=len({(o[2],o[3]) for o in L}) if uniq else len(L); V.append(1000*c/n)
    return np.array(V)
g_=np.array([r[0] for r in R]); h_=np.array([r[2] for r in R])
def show(name,P):
    v=dens(P); hu=np.isin(g_,["human"]); au={g:roc_auc_score(np.r_[np.zeros(hu.sum()),np.ones((g_==g).sum())],np.r_[v[hu],v[g_==g]]) for g in G[1:]}
    # threshold: 3% of human and praised files (each) on one half
    c=max(np.quantile(v[hu&h_],.97),np.quantile(v[(g_=="praised")&h_],.97)); r={g:100*np.mean(v[(g_==g)&~h_]>c) for g in G}
    print(f"{name:52s} mean "+" ".join(f"{g} {v[g_==g].mean():.2f}" for g in G)); print(f"{'':10s}AUC vs human "+" ".join(f"{g} {a:.2f}" for g,a in au.items())+f" | other half above {c:.2f}: "+" ".join(f"{g} {x:.0f}%" for g,x in r.items()))
new=lambda o:o[9]==0 and ok(o)
the=lambda o:o[0]=="the"
print("== lists"); show("34 nouns, nobody uses the pair",lambda o:new(o) and o[3] in AB)
show("all nouns, nobody uses the pair",new)
show("all nouns but the 34, nobody uses the pair",lambda o:new(o) and o[3] not in AB)
print("== unresolved reference, no list")
show("the X Y, unused, pair not met before",lambda o:new(o) and the(o) and o[7]==0)
show("  and Y not met before",lambda o:new(o) and the(o) and not o[6])
show("  and neither X nor Y met before",lambda o:new(o) and the(o) and not o[6] and not o[5])
show("  pair not met, X and Y both met",lambda o:new(o) and the(o) and o[7]==0 and o[5] and o[6])
show("unused pair that returns 2+ times (private word)",lambda o:new(o) and o[7]==0 and o[8]>=2)
show("unused pair used once and never again",lambda o:new(o) and o[7]==0 and o[8]==0)
print("== concrete head, abstract first word (metaphor), no list")
for a,b in((3,4),(3.5,4),(3,4.5),(3.5,4.5)): show(f"unused, X rated <{a}, Y rated >{b}",lambda o:new(o) and o[10] and o[11] and o[10]<a and o[11]>b)
show("  the same without the 34 nouns (3.5, 4)",lambda o:new(o) and o[10] and o[11] and o[10]<3.5 and o[11]>4 and o[3] not in AB)
show("abstract noun rated <2.5, unused",lambda o:new(o) and o[11] and o[11]<2.5)
# transfer of a learned list: learn on C5 half A, test on others half B
def lst(src,k,half=True):
    a=collections.Counter(); b=collections.Counter(); na=nb=0
    for (g,f,s,n,O) in R:
        if s!=half: continue
        Y={sg(o[3]) for o in O if new(o)}
        if g in src: a.update(Y); na+=1
        elif g in("human","praised"): b.update(Y); nb+=1
    sc={y:math.log((a[y]+.5)/na)-math.log((b[y]+1)/nb) for y in a if a[y]>=max(4,.01*na)}
    return sorted(sc,key=lambda y:-sc[y]*math.sqrt(a[y]))[:k]
print("== lists learned by the computer on one half")
for src in(["C4"],["C5"],["C5.5"],["gemini"]):
    L=lst(src,34); S=set(L); print(src," ".join(L)); show(f"  top 34 from {src[0]}",lambda o:new(o) and sg(o[3]) in S)
