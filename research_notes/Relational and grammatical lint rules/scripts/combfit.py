import os,sys,numpy as np,pandas as pd; S=os.environ["WORK"]+"/"
X=pd.read_pickle(S+"gram/comb.pkl"); X=X[X.w>=300].copy(); H="acting-thing trailing-so absent-subject unmet-noun".split(); P="needless-own what-cleft verdict-opener".split(); LIM={"acting-thing":.75,"trailing-so":2.25,"absent-subject":1.5,"unmet-noun":3}
seen=set(X[X.g.str.startswith("fresh")].h); print("fresh files also in dev/test sets:",X[X.g.str.match("(dev|test)-repo")].h.isin(seen).groupby(X.g).sum().to_dict())
hab=sum(((X[h]>=2)&(1000*X[h]/X.w>LIM[h])).astype(int) for h in H); r=lambda c:1000*X[c].sum(axis=1)/X.w
X["hab"]=hab; X["m4"]=X.marks+r(H); X["m7"]=X.marks+r(H+P); X["mno"]=X.marks+r([h for h in H if h!="unmet-noun"]); X["m3"]=X.marks+r(["acting-thing","trailing-so"]); X["g7"]=r(H+P)
def c(g):
    if g[:2]=="p-": return "praised"
    if g[:4]=="pair": return g
    if g[:6]=="fresh-": return {"OpusFable5x":"o5 fresh","Opus4x":"o4 fresh","humanbefore2022":"hum fresh"}[g[6:]]
    h="d" if g[:3]=="dev" else "t"; k=g.split("-",1)[1]
    return {"repo-opus5":"o5 ","repo-opus4":"o4 ","repo-human":"hum ","pr-opus5":"pr5 ","lampnf-pre":"lampP ","lampnf-post":"lampE "}.get(k,"hum2 ")+h
X["c"]=X.g.map(c); K=["hum fresh","hum d","hum2 d","praised","pair-human","o4 fresh","o5 fresh","o4 d","o5 d","pr5 d","pair-opus"]+(["hum t","hum2 t","o4 t","o5 t","pr5 t"] if len(sys.argv)>1 else [])
print("n",{k:int((X.c==k).sum()) for k in K}); hu=X[X.c.isin(["hum fresh","hum d","hum2 d"])]
print("95% of human documents stay below:",{m:round(hu[m].quantile(.95),1) for m in("marks","m4","m7","mno","m3","g7")},"praised:",{m:round(X[X.c=="praised"][m].quantile(.95),1) for m in("marks","m4","m7","mno","m3")})
g=X.score>40; V={"wording only":g,"now: marks>=10":g&(X.marks>=10),"or two habits":g&((X.marks>=10)|(X.hab>=2)),"or one habit":g&((X.marks>=10)|(X.hab>=1))}
for m in("m4","m7","mno","m3"):
    for L in(10,12,hu[m].quantile(.95)): V[f"{m}>={L:.1f}"]=g&(X[m]>=L)
V["no gate: marks>=10"]=X.marks>=10; V["no gate: two habits"]=X.hab>=2
print(f"{'':22s}"+"".join(f"{k:>11s}" for k in K))
for n,v in V.items(): print(f"{n:22s}"+"".join(f"{100*v[X.c==k].mean():11.1f}" for k in K))
