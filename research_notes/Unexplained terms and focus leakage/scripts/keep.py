# which noun Y in "X Y" did an editor cut, among all such pairs in the passage; and where did they add one
import os; os.environ["OMP_NUM_THREADS"]="1"
import pickle,sys,re,collections,random,warnings; warnings.filterwarnings("ignore"); sys.argv=sys.argv
import numpy as np; sys.path.insert(0,"vend"); import nmod as M
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
DT=set("the a an its your this each every any our their my no another".split())
def pairs(T):
    # places i with a noun at i after a word at i-1, inside a phrase that a determiner opened, and a boundary after
    for i in range(1,len(T)):
        y=T[i]; x=T[i-1]; z=T[i+1].lower() if i+1<len(T) else "."
        if not re.fullmatch(r"[a-z][a-z-]+",y) or not M.isn(y) or (z not in M.Z and re.match(r"[a-z`]",z)): continue
        c=x.startswith("`"); xx=x.strip("`").strip()
        if not c and (not re.fullmatch(r"[A-Za-z][A-Za-z-]+",xx) or xx.lower() in M.FN or xx.lower().endswith("ly")): continue
        if not any(w.lower() in DT for w in T[max(0,i-4):i-1]): continue
        yield i,xx,y,c
def heads(T):
    # places i where a word or code stands alone after a determiner, with a boundary after
    for i in range(1,len(T)):
        x=T[i]; z=T[i+1].lower() if i+1<len(T) else "."
        if T[i-1].lower() not in DT and not(i>1 and T[i-2].lower() in DT): continue
        if z not in M.Z and re.match(r"[a-z`]",z): continue
        c=x.startswith("`"); xx=x.strip("`").strip()
        if not c and (not re.fullmatch(r"[a-z][a-z-]+",xx) or xx in M.FN): continue
        yield i,xx,c
def cases(path):
    R=pickle.load(open(path,"rb")); C=[]; seen=set()
    for q,(d,h,A,B,E) in enumerate(R):
        cut={i for k,i in E if k=="-"}
        if not cut: continue
        P=list(pairs(A)); 
        if not any(i in cut for i,*_ in P): continue
        for i,x,y,c in P:
            key=(d,x.lower(),y,i in cut)
            if key in seen: continue
            seen.add(key); C.append((int(i in cut),x,y,c,d,q," ".join(A[max(0,i-10):i+5])))
    return C
def report(C,F,names):
    t=np.array([c[0] for c in C]); g=np.array([c[4] for c in C]); gy=np.array([M.sing(c[2]) for c in C]); w=make_pipeline(StandardScaler(),LogisticRegression(C=.3,max_iter=500,class_weight="balanced")); out=[]
    for G in(g,gy):
        for m in(w,HistGradientBoostingClassifier(max_depth=3,learning_rate=.05,max_iter=100,min_samples_leaf=40)): out.append(cross_val_predict(m,F,t,groups=G,cv=GroupKFold(8),method="predict_proba")[:,1])
    r=[roc_auc_score(t,s) for s in out]; print(f"n={len(C)} cut {t.sum()} | AUC unseen project: linear {r[0]:.3f} trees {r[1]:.3f} | unseen noun: linear {r[2]:.3f} trees {r[3]:.3f}"); w.fit(F,t); print("  "," ".join(f"{a}={c:+.2f}({roc_auc_score(t,F[:,i]):.2f})" for i,(a,c) in enumerate(zip(names,w[-1].coef_[0])))); return w,out
if __name__=="__main__":
    C=cases(sys.argv[1]); F=np.array([M.feat(c[1],c[2],c[3]) for c in C]); print(len({c[4] for c in C}),"projects",len({c[5] for c in C}),"passages")
    for nm,I in(("all",list(range(len(C)))),("words",[i for i,c in enumerate(C) if not c[3]]),("code",[i for i,c in enumerate(C) if c[3]])):
        if len({C[i][0] for i in I})>1 and len({C[i][4] for i in I})>=8: print(nm,end=": "); report([C[i] for i in I],F[I],M.NAMES)
