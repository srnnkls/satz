# reads scored.json and the two document folders written by ../repo_docs/score.py and collect.py
# Form only: how well do layout and length separate the groups, and what does the wording score add?
import json,re,numpy as np,warnings; warnings.filterwarnings("ignore")
from sklearn.ensemble import GradientBoostingClassifier as GB
from sklearn.linear_model import LogisticRegression as LR
from sklearn.model_selection import cross_val_predict,StratifiedKFold
from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline
D=json.load(open("scored.json")); auc=lambda p,q:float(np.mean([(x>q).mean()+(x==q).mean()/2 for x in p]))
def feats(t):
    fm=bool(re.match(r"---\n",t)); t=re.sub(r"(?s)\A---\n.*?\n---\n","",t); L=t.split("\n"); code=len(re.findall(r"(?m)^\s*```",t))//2; nt=re.sub(r"(?s)```.*?(```|$)","",t); w=max(len(nt.split()),1); k=1000/w
    li=[l for l in nt.split("\n") if re.match(r"\s*([-*+]|\d+\.)\s",l)]; ps=[p for p in re.split(r"\n\s*\n",nt) if p.strip() and not re.match(r"\s*([-*+#|>]|\d+\.|<)",p)]
    sen=[s for p in ps for s in re.split(r"(?<=[.!?])\s+",p) if len(s.split())>2]; sl=[len(s.split()) for s in sen] or [0]; pl=[len(p.split()) for p in ps] or [0]
    wrap=[len(l) for l in nt.split("\n") if len(l)>30] or [0]
    return dict(words=np.log(w),heads=k*len(re.findall(r"(?m)^#+ ",nt)),h1=len(re.findall(r"(?m)^# ",nt)),lists=k*len(li),table=k*len(re.findall(r"(?m)^\s*\|",nt)),code=k*code,inline=k*len(re.findall(r"`[^`\n]+`",nt)),bold=k*len(re.findall(r"\*\*[^*\n]+\*\*",nt)),links=k*len(re.findall(r"\]\(",nt)),images=k*len(re.findall(r"!\[|<img",nt)),html=k*len(re.findall(r"<[a-z]",nt)),quote=k*len(re.findall(r"(?m)^>",nt)),paras=k*len(ps),plen=np.mean(pl),slen=np.mean(sl),slensd=np.std(sl),wrap=np.median(wrap),wrapmax=np.log1p(max(wrap)),front=fm,num=k*len(re.findall(r"\d+",nt)),caps=k*len(re.findall(r"\b[A-Z]{2,}\b",nt)),paren=k*nt.count("("),colon=k*nt.count(":"),semi=k*nt.count(";"),dash=k*len(re.findall("—|--",nt)),excl=k*nt.count("!"),emoji=k*len(re.findall(r"[\U0001F300-\U0001FAFF✅❌⚠]",nt)))
F=[];Y=[];S=[];P=[]
for g,y in(("ai",1),("human",0)):
    for r in D[g]: F.append(feats(open(f"wild-{g}/{r[0]['name']}.md").read())); Y.append(y); S.append(r[0]["score"]); P.append(r[0]["path"])
N=list(F[0]); X=np.array([[float(f[n]) for n in N] for f in F]); Y=np.array(Y); S=np.array(S); cv=StratifiedKFold(10,shuffle=True,random_state=1)
p=(cross_val_predict(GB(random_state=1,subsample=.7),X,Y,cv=cv,method="predict_proba")[:,1]+cross_val_predict(make_pipeline(StandardScaler(),LR(C=.3)),X,Y,cv=cv,method="predict_proba")[:,1])/2
print("form only, cross-validated AUC",round(auc(p[Y==1],p[Y==0]),3),"caught at 1% false alarms",round(np.mean(p[Y==1]>np.quantile(p[Y==0],.99)),2)); print("wording score AUC",round(auc(S[Y==1],S[Y==0]),3))
one=sorted(((auc(X[Y==1][:,i],X[Y==0][:,i]),n) for i,n in enumerate(N)),key=lambda a:-abs(a[0]-.5)); print("single form features:",", ".join(f"{n} {a:.2f}" for a,n in one[:12]))
from scipy.stats import spearmanr
print("score against form propensity inside a group: Claude",round(spearmanr(S[Y==1],p[Y==1])[0],2),"human",round(spearmanr(S[Y==0],p[Y==0])[0],2))
print("\nby form propensity (0 = looks human in form, 1 = looks like Claude in form)")
for a,b in((0,.2),(.2,.4),(.4,.6),(.6,.8),(.8,1.01)):
    m=(p>=a)&(p<b); A=S[m&(Y==1)]; H=S[m&(Y==0)]; print(f"  {a}-{min(b,1)}: Claude {len(A)} above 20: {np.sum(A>20)} median {np.median(A) if len(A) else float('nan'):.0f} | human {len(H)} above 20: {np.sum(H>20)} median {np.median(H) if len(H) else float('nan'):.0f}")
# pairs matched on form propensity, each document used once
lo=np.log(p/(1-p)); ai=list(np.where(Y==1)[0]); hu=list(np.where(Y==0)[0]); prs=[]
c=sorted(((abs(lo[i]-lo[j]),i,j) for i in ai for j in hu)); ui=set(); uj=set()
for d,i,j in c:
    if d>.2*lo.std(): break
    if i not in ui and j not in uj: ui.add(i); uj.add(j); prs.append((i,j))
i,j=np.array(prs).T; print(f"\nmatched pairs {len(prs)}: form AUC {auc(p[i],p[j]):.3f}, score AUC {auc(S[i],S[j]):.3f}, Claude above 20 {np.sum(S[i]>20)}, human above 20 {np.sum(S[j]>20)}, Claude higher in {np.sum(S[i]>S[j])}")
from sklearn.linear_model import RidgeCV
Xs=StandardScaler().fit_transform(X); r2=[]
for g in(1,0):
    q=cross_val_predict(RidgeCV(np.logspace(-1,4,12)),Xs[Y==g],S[Y==g],cv=10); r2.append(1-((S[Y==g]-q)**2).mean()/S[Y==g].var())
print("share of score variance form explains inside a group: Claude %.2f, human %.2f"%tuple(r2)); hr=RidgeCV(np.logspace(-1,4,12)).fit(Xs[Y==0],S[Y==0]); print("Claude's documents, score predicted from form by the human group's relation: median",round(np.median(hr.predict(Xs[Y==1]))),"actual",round(np.median(S[Y==1])))
