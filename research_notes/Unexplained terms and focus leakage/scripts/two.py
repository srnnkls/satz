# the model with two numbers: does the first word stand alone, is the pair in use; then the nouns it finds in the documents
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,collections,re,math,numpy as np; sys.path.insert(0,"vend"); import nmod as M,feat2 as F2,warnings; warnings.filterwarnings("ignore")
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.metrics import roc_auc_score
C,A=pickle.load(open("vend/k2.pkl","rb")); W=[i for i,c in enumerate(C) if not c[3]]; X=np.array([A[i] for i in W]); t=np.array([C[i][0] for i in W]); g=np.array([C[i][4] for i in W]); gy=np.array([M.sing(C[i][2]) for i in W])
for nm,co in(("alone",[0]),("in use",[1]),("both",[0,1]),("both + plural",[0,1,6])):
    m=LogisticRegression(class_weight="balanced").fit(X[:,co],t); print(nm,"unseen project %.3f unseen noun %.3f"%tuple(roc_auc_score(t,cross_val_predict(LogisticRegression(class_weight="balanced"),X[:,co],t,groups=G,cv=GroupKFold(8),method="predict_proba")[:,1]) for G in(g,gy)),"weights",np.round(m.coef_[0],2),round(float(m.intercept_[0]),2))
al=X[:,0]; us=np.exp(X[:,1])-1
print("share cut by cell (word alone / pair in use):")
for a,b in((-9,-1),(-1,0),(0,1),(1,9)): print(f"  alone {a}..{b}:"," ".join(f"use {lo}-{hi}: {t[(al>=a)&(al<b)&(us>=lo)&(us<hi)].mean():.2f} (n={((al>=a)&(al<b)&(us>=lo)&(us<hi)).sum()})" for lo,hi in((0,1),(1,10),(10,100),(100,1e9))))
al1=lambda x:F2.f2(x,"surface",False)[0]; print({x:round(al1(x),1) for x in "endpoint refund credit tool operator dashboard join formset default happy attack service project vector stream care index web strict offline verification review cache claim".split()})
R=pickle.load(open("vend/apply.pkl","rb")); cnt=collections.defaultdict(lambda:collections.defaultdict(set)); N=collections.Counter(); ex=collections.defaultdict(list)
for gr,f,s,n,O in R:
    if n<300: continue
    N[gr,s]+=1
    for x,y,c,ctx in O:
        if c or not M.isn(y): continue
        v=F2.f2(x,y,False)
        if v[0]>0 and v[1]<math.log(4): cnt[M.sing(y)][gr,s].add(f); ex[M.sing(y)].append((gr,x+" "+y))
pickle.dump((dict(N),{k:dict(v) for k,v in cnt.items()},dict(ex)),open("vend/two.pkl","wb"))
AI=("C4","C5","C5.5"); rate=lambda y,G,s:sum(len(cnt[y].get((q,s),())) for q in G)/sum(N[q,s] for q in G); L=[]
for y in cnt:
    a=rate(y,AI,True); b=rate(y,("human","praised"),True); k=sum(len(cnt[y].get((q,True),())) for q in AI)
    if k>=4 and a>6*b: L.append((y,k,a,b,rate(y,AI,False),rate(y,("human","praised"),False)))
L.sort(key=lambda r:-r[2]); print(len(L),"nouns found on one half (share of files: models, people | other half)"); print("; ".join(f"{y} {100*a:.1f}/{100*b:.1f} | {100*c:.1f}/{100*d:.1f}" for y,k,a,b,c,d in L)); print("sum files other half",)
