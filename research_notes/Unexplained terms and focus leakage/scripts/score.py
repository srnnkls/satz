# the cut model on the documents by group, on the judged findings, and its top findings
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,collections,re,random,numpy as np; sys.path.insert(0,"vend"); import nmod as M,feat2 as F2
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
C,A=pickle.load(open("vend/k2.pkl","rb")); W=[i for i,c in enumerate(C) if not c[3]]; X=np.array([A[i][:12] for i in W]); t=np.array([C[i][0] for i in W]); w=make_pipeline(StandardScaler(),LogisticRegression(C=.3,max_iter=500,class_weight="balanced")).fit(X,t)
R=pickle.load(open("vend/apply.pkl","rb")); S=collections.defaultdict(list); 
for g,f,s,n,O in R:
    O=[o for o in O if not o[2]]
    if n<300 or not O: continue
    z=w.decision_function(np.array([F2.f2(o[0],o[1],o[2])[:12] for o in O])); S[g].append((n,s,f,[(float(v),o) for v,o in zip(z,O)]))
G=("human","praised","C4","C5","C5.5","gemini","codex"); al=np.sort([v for d in S["praised"] for v,_ in d[3]]); print("mean score",{g:round(float(np.mean([v for d in S[g] for v,_ in d[3]])),2) for g in G})
for q in(.9,.95,.98,.99,.995): c=al[int(q*len(al))]; print(f"above the praised {q}: {c:.2f}",{g:f"{100*np.mean([v>c for d in S[g] for v,_ in d[3]]):.1f}%" for g in G},"files with 2+",{g:f"{100*np.mean([sum(v>c for v,_ in d[3])>=2 for d in S[g]]):.0f}%" for g in G})
U="terminal verdict|endpoint surface|tool surface|audit harness|breakpoint tiers|wire contract|invocation envelope|web tiers|free-tier ceiling|review surface|cache tiers|loaded surface|claim ledger|index probe|care floor|safety envelope|web contract|bridge receipt|offline harness|strict gates".split("|"); V="attack surface|happy path|service layer|event loop|join command|formset class|default value|project path|stream value|test harness|storage layer|configuration file|patch surface|dashboard surface|verification story|refund path|weapon surface".split("|")
sc=lambda T:sorted([(round(float(w.decision_function([F2.f2(*x.rsplit(" ",1),False)[:12]])[0]),1),round(100*float((al<w.decision_function([F2.f2(*x.rsplit(" ",1),False)[:12]])[0]).mean())),x) for x in T],reverse=True); print("judged unclear:",sc(U)); print("others:",sc(V))
for g in("C5","praised"):
    L=sorted([(v,o) for d in S[g] for v,o in d[3]],key=lambda a:-a[0]); c=al[int(.99*len(al))]; random.seed(6); print("##",g); [print("  ",round(v,1),f"[{o[0]} {o[1]}]",o[3]) for v,o in random.sample([l for l in L if l[0]>c],14)]
pickle.dump(S,open("vend/score.pkl","wb"))
