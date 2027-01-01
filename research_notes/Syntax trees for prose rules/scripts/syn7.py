# the pairs without those where Opus copied the original (runs of 8 words); by kind of text
import sys,io,contextlib,numpy as np; sys.path.insert(0,"vend")
with contextlib.redirect_stdout(io.StringIO()): import syn4 as Q, syn6 as Z
from scipy.stats import wilcoxon
ty={k:v for k,v in __import__("json").load(open("more/briefs.json")) and {b["id"]:b["type"] for b in __import__("json").load(open("more/briefs.json"))}.items()}
H,O=Z.docs("pair-human"),Z.docs("pair-opus"); co=[]
for d in sorted(set(H)&set(O)):
    a=[t[0].lower() for s in H[d] for t in s]; b=[t[0].lower() for s in O[d] for t in s]; G={tuple(a[i:i+8]) for i in range(len(a)-7)}; c=np.zeros(len(b),bool)
    for i in range(len(b)-7):
        if tuple(b[i:i+8]) in G: c[i:i+8]=True
    if c.mean()<=.1: co.append(d)
print(len(co),"pairs without copied text")
f=Q.SK["all"]; x=[Q.ix(Q.A[d],f) for d in co]; y=[Q.ix(Q.B[d],f) for d in co]; print("unnamed links: human",round(np.mean(x),3),"Opus",round(np.mean(y),3),"Opus higher in",sum(b>a for a,b in zip(x,y)),"p",round(wilcoxon(x,y).pvalue,4))
x=[Z.comp(H[d])[0] for d in co]; y=[Z.comp(O[d])[0] for d in co]; print("made-up pairs: human",round(np.mean(x),2),"Opus",round(np.mean(y),2),"Opus higher in",sum(b>a for a,b in zip(x,y)),"p",round(wilcoxon(x,y).pvalue,3))
for t in sorted({ty[d] for d in co}): D=[d for d in co if ty[d]==t]; print("  ",t,len(D),"links",round(np.mean([Q.ix(Q.A[d],f) for d in D]),3),round(np.mean([Q.ix(Q.B[d],f) for d in D]),3),"pairs",round(np.mean([Z.comp(H[d])[0] for d in D]),1),round(np.mean([Z.comp(O[d])[0] for d in D]),1))
