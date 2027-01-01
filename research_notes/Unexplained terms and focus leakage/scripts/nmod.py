# a model of when human editors cut or add the noun Y in "X Y"
import pickle,glob,collections,re,math,sys,random
import os; os.environ["OMP_NUM_THREADS"]="1"
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
FN=set("the a an and or but of in on at to for from with by as is are was were be been being have has had that which who whom when where while if not it he she they you we i his her their its this these those will would can could may might must shall should also than then into onto over under between through during after before until since because so such only very more most some any all both each other no will do does did don't just now here there how what why us me them one two first again once back up down out off together still already yet too always never often usually either instead however about above below like as".split())
def load():
    try: return pickle.load(open("nn/sum.pkl","rb"))
    except FileNotFoundError: pass
    h=collections.Counter(); p=collections.Counter(); m=collections.Counter(); u=collections.Counter(); k=collections.Counter(); n=0
    for f in glob.glob("nn/*.pkl"):
        a=pickle.load(open(f,"rb")); n+=a[0]; h.update(a[1]); p.update(a[2]); m.update(a[3]); u.update(a[4]); k.update(a[5])
    X=collections.Counter(); Y=collections.Counter(); XD=collections.Counter(); YD=collections.Counter(); KN=collections.Counter(); KA=collections.Counter()
    for (x,y),c in p.items():
        if y not in FN: X[x]+=c; Y[y]+=c; XD[x]+=1; YD[y]+=1
    for (t,y,a),c in k.items():
        if a in FN: continue
        y1=y[:-1] if t=="such" and y.endswith("s") else y; (KA if t=="isa" else KN)[y1]+=c
    isa=collections.Counter()
    for (t,y,a),c in k.items(): isa[a,y[:-1] if t=="such" and y.endswith("s") else y]+=c
    r=(n,h,{q:c for q,c in p.items() if c>1},m,u,X,Y,XD,YD,KN,KA,{q:c for q,c in isa.items() if c>1}); pickle.dump(r,open("nn/sum.pkl","wb")); return r
n,h,p,m,u,X,Y,XD,YD,KN,KA,ISA=load(); hs=sum(h.values())+sum(Y.values())
sing=lambda w:w[:-3]+"y" if w.endswith("ies") and len(w)>4 else w[:-2] if w.endswith(("sses","ches","shes","xes")) else w if w.endswith(("ss","us","is")) else w[:-1] if w.endswith("s") else w
L=lambda a:math.log(a)
NAMES=["X stands alone","Y names a kind","Y is a class (X is a Y)","Y after many words","Y given X","X Y in use","X is a Y","Y common","X common","X is code","X in no corpus","Y plural","Y stands alone"]
def feat(x,y,code):
    x=x.lower(); y=y.lower(); ys=sing(y); a=h[x]; b=X[x]; yy=Y[y]+(Y[ys] if ys!=y else 0); pr=p.get((x,y),0)+(p.get((x,ys),0) if ys!=y else 0); hy=h[ys]+h[y]
    return [0 if code else L((a+1)/(b+1)),L((KN[ys]+1)/(hy+yy+200)),L((KA[ys]+1)/(hy+yy+200)),L((YD[ys]+1)/(yy+50)),L((pr+.5)/(a+b+20)),L(pr+1),L(1+ISA.get((x,ys),0)),L(yy+hy+1),0 if code else L(a+b+1),float(code),float(not code and a+b<5),float(y!=ys),L((hy+1)/(yy+1))]
ADV=set("itself themselves himself directly available needed due behind based whatsoever anymore closer alone anyway otherwise elsewhere else ago involved shown given used made built sent left found run set".split())-{"set","run"}
isn=lambda y:y not in FN and y not in ADV and h[y]>=30 and h[y]/(4*u[y]+1)>.03 and not y.endswith("ly") and not (y.endswith(("ed","ing")) and h[y]/(4*u[y]+1)<.1)
Z=set("is are was were has have had can cannot could will would does do did must should may might but so then if when because before after while until and or to in on at with by from for of that which as into than not you we it i".split())
def edits():
    R=[]
    for f in("hist/e3.pkl","hist2/e3.pkl"):
        try: R+=pickle.load(open(f,"rb"))
        except FileNotFoundError: print("missing",f)
    seen=set(); O=[]
    for k,x,y,z,pre,d,hh,a,b in R:
        code=x.startswith("`"); xx=x.strip("`").strip()
        if not isn(y) or (z.lower() not in Z and re.match(r"[A-Za-z`]",z)): continue
        if not code and (not re.fullmatch(r"[A-Za-z][A-Za-z-]+",xx) or xx.lower() in FN or xx.lower().endswith("ly")): continue
        if (k,xx.lower(),y,d) in seen: continue
        seen.add((k,xx.lower(),y,d)); O.append((k,xx,y,code,d,pre,z,hh,a,b))
    return O
if __name__=="__main__":
    O=edits(); DT=set("the a an its your this each every any that our their my one no another".split()); print(n,"posts;",len(O),"edits",collections.Counter((o[0],"code" if o[3] else "word") for o in O),"projects",len({o[4] for o in O}),"nouns",len({o[2] for o in O}))
    for nm,S in(("all",O),("after a determiner",[o for o in O if any(w.lower() in DT for w in o[5][-3:])]),("word",[o for o in O if not o[3]]),("code",[o for o in O if o[3]])):
        F=np.array([feat(o[1],o[2],o[3]) for o in S]); t=np.array([o[0]=="-" for o in S]).astype(int); g=np.array([o[4] for o in S]); gy=np.array([sing(o[2]) for o in S]); w=make_pipeline(StandardScaler(),LogisticRegression(C=.3,max_iter=500)); r=[]
        for G in(g,gy):
            for M in(w,HistGradientBoostingClassifier(max_depth=3,learning_rate=.05,max_iter=80,min_samples_leaf=40)): r.append(roc_auc_score(t,cross_val_predict(M,F,t,groups=G,cv=GroupKFold(8),method="predict_proba")[:,1]))
        print(f"{nm}: n={len(S)} cut {t.mean():.2f} | AUC unseen project: linear {r[0]:.3f} trees {r[1]:.3f} | unseen noun: linear {r[2]:.3f} trees {r[3]:.3f}")
        w.fit(F,t); print("   "," ".join(f"{a}={c:+.2f}({roc_auc_score(t,F[:,i]):.2f})" for i,(a,c) in enumerate(zip(NAMES,w[-1].coef_[0]))))
