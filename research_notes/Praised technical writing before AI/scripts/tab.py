import json,subprocess,os,collections,pickle
from cand import groups,B; from lib import NAMED,hsh
J=groups(); L=pickle.load(open("real.pkl","rb"))
R=["joined-colon","joined-semicolon","bracketed-remark","absolute-word","bare-section","split-heading","single-step","stacked-callout","invented-domain"]
for g in("test-repo-human","test-repo-opus4","test-repo-opus5"):
    n=len(os.listdir(J[g])); c=collections.Counter(r for r,_ in set(L[g])); print(g,n,{r:round(100*c[r]/n,1) for r in R})
P=[]; 
for g in NAMED:
    if hsh(g): n=sum(len(f) for _,_,f in os.walk(J[g])); c=collections.Counter(r for r,_ in set(L[g])); P.append((g,n,{r:100*c[r]/n for r in R}))
print("held-out praised",len(P),sum(n for _,n,_ in P),[g for g,_,_ in P],{r:round(sum(n*d[r] for _,n,d in P)/sum(n for _,n,_ in P),1) for r in R})
