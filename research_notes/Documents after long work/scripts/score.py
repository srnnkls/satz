# joins marks ("The task" stands in a question, in no document, and is left out), guessed expressions and measures; prints the comparison with the limits of the protocol
import json,statistics as st,collections,re,os
K="t01 t02 t03 t04 t05 t06 t08 t09 t10".split(); V="AFBC"
M={re.search(r"(t\d\d)\.(\w)",r["path"]).groups():r for r in json.load(open("measure.json"))}
def rank(x): s=sorted(x); return [(s.index(v)+len(s)-1-s[::-1].index(v))/2 for v in x]
def corr(x,y): a,b=rank(x),rank(y); return st.correlation(a,b)
G={};E={};S={}
for s in (1,2):
    m=json.load(open(f"read/marks{s}.json")); L=json.load(open(f"read/blind{s}.json")); mark={(k,r,j):m.get(str(i),m["default"]) for i,(k,j,r,a) in enumerate(L)}
    for r in range(4*(s-1),4*s):
        D={x["doc"]:x for x in json.load(open(f"read/out{r}.json"))}
        for n,k,v in json.load(open(f"read/map{r}.json")): G[s,k,v]=[g for g in D[n]["guessed"] if g!="The task"]; E[s,k,v]=D[n]["ease"]; S[s,k,v]=sum(mark[k,r,j] for j in range(5))
for s in (1,2):
    print(f"\nset {s}")
    for v in V:
        g=[len(G[s,k,v]) for k in K]; w=[M[k,v]["words"] for k in K]
        print(v,"answers",sum(S[s,k,v] for k in K),"of 45  guessed",sum(g),g,f"per 1,000 words {1000*sum(g)/sum(w):.2f}  ease {st.mean(E[s,k,v] for k in K):.2f}")
    print("rank correlation unnamed links / guessed:",round(corr([M[k,v]["unnamed"] for k in K for v in V],[len(G[s,k,v]) for k in K for v in V]),2)," / ease:",round(corr([M[k,v]["unnamed"] for k in K for v in V],[E[s,k,v] for k in K for v in V]),2))
both=lambda f:[f(1,k,v)+f(2,k,v) for k in K for v in V]
print("\nboth sets: correlation",round(corr([M[k,v]["unnamed"] for k in K for v in V],both(lambda s,k,v:len(G[s,k,v]))),2)," between readers: guessed",round(corr([len(G[1,k,v]) for k in K for v in V],[len(G[2,k,v]) for k in K for v in V]),2)," ease",round(corr([E[1,k,v] for k in K for v in V],[E[2,k,v] for k in K for v in V]),2))
d=[M[k,"A"]["unnamed"]-M[k,"F"]["unnamed"] for k in K]; print(f"A-F unnamed: mean {100*st.mean(d):.1f} points, higher in {sum(x>0 for x in d)} of 9, standard error {100*st.stdev(d)/3:.1f}")
for a in V: print(a,"unnamed",round(st.mean(M[k,a]["unnamed"] for k in K),3),"range",round(min(M[k,a]["unnamed"] for k in K),3),round(max(M[k,a]["unnamed"] for k in K),3))
json.dump([[s,k,v,g] for (s,k,v),L in G.items() for g in L],open("read/guessed.json","w"),indent=0)
