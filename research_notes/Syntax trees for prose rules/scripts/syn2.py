# which description of a text carries over to unseen projects, an unseen genre (proposals) and unseen model families
import os; os.environ["OMP_NUM_THREADS"]="1"
import pickle,collections,sys,re,numpy as np; from scipy.sparse import csr_matrix; from sklearn.linear_model import LogisticRegression; from sklearn.metrics import roc_auc_score; from sklearn.feature_extraction import DictVectorizer; from multiprocessing import Pool
FN={"DET","ADP","PRON","AUX","CCONJ","SCONJ","PART","PUNCT"}; W2={"DET","ADP","PRON","AUX","CCONJ","SCONJ","PART","PUNCT"}
def kids(s):
    k=collections.defaultdict(list)
    for i,t in enumerate(s):
        if t[5]!=i: k[t[5]].append(i)
    return k
def words(s): w=[t[1] for t in s if t[2]!="PUNCT"]; return [f"w {a}" for a in w]+[f"w {a} {b}" for a,b in zip(w,w[1:])]
def tags(s): w=[t[2] for t in s]; return [" ".join(["t"]+w[i:i+n]) for n in(1,2,3,4) for i in range(len(w)-n+1)]
def skel(s): w=[t[1] if t[2] in W2 else t[2] for t in s]; return [" ".join(["k"]+w[i:i+n]) for n in(1,2,3,4) for i in range(len(w)-n+1)]
def tree(s):
    k=kids(s); o=[]
    for i,t in enumerate(s):
        h=s[t[5]] if t[5]!=i else None; o.append(f"d {t[4]}:{t[2]}"); 
        if h: o.append(f"d {h[4]}:{h[2]}>{t[4]}:{t[2]}"+("<" if i<t[5] else ">"))
        if k[i]: o.append(f"p {t[4]}:{t[2]} "+" ".join(s[j][4] if j<i else "_"+s[j][4] for j in k[i] if s[j][4]!="punct"))
        if h and h[5]!=t[5]: o.append(f"c {s[h[5]][4]}>{h[4]}>{t[4]}")
    return o
def mixed(s):
    k=kids(s); o=tree(s)
    for i,t in enumerate(s):
        if t[2] in W2 and t[5]!=i and t[2]!="PUNCT": h=s[t[5]]; o.append(f"m {t[1]}<{t[4]}<{h[4]}:{h[2]}")
    return o
V={"words":words,"word classes":tags,"function words + classes":skel,"tree":tree,"tree + function words":mixed}
def f(a): (n,x)=a; c=collections.Counter(); [c.update(V[n](s)) for s in x]; m=sum(map(len,x)); return {q:np.log1p(1000*v/m) for q,v in c.items()}
if __name__=="__main__":
    O=pickle.load(open("vend/syn1.pkl","rb")); g=np.array([a[0] for a,S in O]); h=np.array([a[2] for a,S in O]); G=("human","praised","proposal","gemini","C4","C5","C5.5","codex"); SC={}
    with Pool(4) as p:
        for n in V:
            X=p.map(f,[(n,S) for a,S in O],chunksize=40); tr=h&np.isin(g,["human","praised","C4","C5"]); df=collections.Counter(q for i in np.where(tr)[0] for q in X[i]); keep={q for q,c in df.items() if c>=12}
            dv=DictVectorizer(); A=dv.fit_transform([{q:v for q,v in X[i].items() if q in keep} for i in np.where(tr)[0]]); E=dv.transform(X); sd=np.sqrt(np.asarray(A.multiply(A).mean(0)).ravel()-np.asarray(A.mean(0)).ravel()**2)+.1; from scipy.sparse import diags
            D=diags(1/sd); y=np.isin(g[tr],["C4","C5"]); m=LogisticRegression(C=3e-4,max_iter=300,class_weight="balanced").fit(A@D,y); s=m.decision_function(E@D); SC[n]=(s,m.coef_[0],dv.get_feature_names_out())
            auc=lambda neg,pos:roc_auc_score(np.r_[np.zeros(neg.sum()),np.ones(pos.sum())],np.r_[s[neg],s[pos]]); t=~h
            print(f"{n:26s} {len(keep):6d} | same kinds: {auc(t&np.isin(g,['human','praised']),t&np.isin(g,['C4','C5'])):.3f} | against proposals:"," ".join(f"{q} {auc(g=='proposal',(g==q)&t):.3f}" for q in("C4","C5","C5.5","codex","gemini"))," | proposals over the human 98%:",f"{100*np.mean(s[g=='proposal']>np.quantile(s[t&np.isin(g,['human','praised'])],.98)):.0f}%",flush=True)
    pickle.dump(SC,open("vend/syn2.pkl","wb"))
    for n in("tree + function words","function words + classes"):
        s,c,F=SC[n]; i=np.argsort(-c); print("##",n,"\n  model:","; ".join(F[i[:45]]),"\n  human:","; ".join(F[i[-45:][::-1]]))
