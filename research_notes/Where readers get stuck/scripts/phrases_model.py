import pandas as pd,numpy as np,warnings; warnings.filterwarnings("ignore")
from sklearn.ensemble import HistGradientBoostingClassifier as G
from sklearn.linear_model import LogisticRegression; from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.metrics import roc_auc_score
A=pd.read_pickle("phr.pkl"); A["pairlog"]=np.log10(A.pair.clip(lower=0)+1)*(A.n>1); A["adjnew"]=A.adj*A.new; A["compnew"]=A.comp*A.new; A["adjno"]=A.adj*A.nopair; A["one"]=(A.n==1).astype(int); A["three"]=(A.n>=3).astype(int)
F=["one","three","pairlog","nopair","the","bare","new","headnew","repeat","zmin","zhead","unk","su","adj","part","comp","acr","cap","hyph","quoted","linked","expl","subj","pobj","obj","first","abst","adjnew","compnew","adjno"]
def within(s): # does the asked phrase rank above the others of its line / document?
    a=[];b=[]
    for _,g in A.assign(s=s).groupby("case"):
        q=g[g.asked].s; 
        for v,x in((a,g[g.target&~g.asked].s),(b,g[~g.target].s)):
            if len(x) and len(q): v.append(np.mean([np.mean((i>x)+.5*(i==x)) for i in q]))
    return np.mean(a),np.mean(b),len(a),len(b)
for nm,m in(("logistic",make_pipeline(StandardScaler(),LogisticRegression(C=.05,class_weight="balanced",max_iter=2000))),("trees",G(max_depth=3,max_iter=80,learning_rate=.05,min_samples_leaf=30))):
    s=cross_val_predict(m,A[F],A.asked,groups=A.repo,cv=GroupKFold(8),method="predict_proba")[:,1]; w=within(s); print(f"{nm}: on unseen repositories it ranks the phrase asked about above another one of the same line {100*w[0]:.0f}% of the time (n {w[2]}), of the same document {100*w[1]:.0f}% (n {w[3]}); 50 = guessing")
m=make_pipeline(StandardScaler(),LogisticRegression(C=.05,class_weight="balanced",max_iter=2000)).fit(A[F],A.asked); print(sorted(zip(np.round(m[-1].coef_[0],2),F),key=lambda x:-abs(x[0]))[:12])
q=A[A.asked]; print("asked:", "; ".join(q.text.sample(90,random_state=2)))
