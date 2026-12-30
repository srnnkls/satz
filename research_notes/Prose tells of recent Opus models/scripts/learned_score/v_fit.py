# usage: v_fit.py <vendor|all> [N]   N: keep only the N strongest words and pairs
import warnings; warnings.filterwarnings("ignore")
import sys,pickle,glob,re,numpy as np,scipy.sparse as sp
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfVectorizer,CountVectorizer
k=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 0; P,ht,held,ess=pickle.load(open("vdata.pkl","rb")); prs=pickle.load(open("prs.pkl","rb")); nq=lambda t:t.replace("\u2019","'"); TOK=r"(?u)\b[a-zA-Z][a-zA-Z']*\b"
rd=lambda g:[nq(re.sub(r"```.*?(```|$)"," ",open(f,encoding="utf-8").read(),flags=re.S)) for f in sorted(glob.glob(f"../run/corpus/{g}/*.md"))]
x=P[P.split=="train"]; x=x if k=="all" else x[x.v==k]
X=list(x.t)+[ht[d] for d in x.d]; y=np.r_[np.ones(len(x)),np.zeros(len(x))]
if not N:
    v=TfidfVectorizer(token_pattern=TOK,sublinear_tf=True,ngram_range=(1,2),min_df=5 if k!="all" else 12,max_features=60000); c=LogisticRegression(C=2,max_iter=300).fit(v.fit_transform(X),y); s=lambda t:c.decision_function(v.transform(t))
else:
    tk=re.compile(TOK); cnt=lambda T:np.array([len(tk.findall(t)) for t in T]); f=lambda A,n:sp.csr_matrix(sp.diags(1000/np.maximum(n,1))@A.astype(np.float32)).sqrt()
    v=CountVectorizer(token_pattern=TOK,ngram_range=(1,2),min_df=40,max_features=20000); B=f(v.fit_transform(X),cnt(X)); c0=LogisticRegression(C=.05,max_iter=300).fit(B,y); sd=np.sqrt(np.asarray(B.power(2).mean(0)).ravel()-np.asarray(B.mean(0)).ravel()**2)
    ix=np.argsort(-np.abs(c0.coef_[0])*sd)[:N]; c=LogisticRegression(C=1,max_iter=500).fit(B[:,ix],y); s=lambda t:c.decision_function(f(v.transform(t),cnt(t))[:,ix])
lim=np.quantile(s(held),.99); out={}
for m,q in P[P.split=="test"].groupby("m"): out["U "+m]=(np.mean(s(list(q.t))>lim),len(q))
for m,t in ess.items(): out["E "+m]=(np.mean(s(t)>lim),len(t))
hp=s(rd("pr-human")); lp=np.quantile(hp,.99); o5=s(rd("pr-opus5.5"))
rfc=[" ".join(w[300:500]) for w in (t.split() for t in rd("doc-rfcs")) if len(w)>=500]; out["Z PR human"]=(np.mean(hp>lim),len(hp)); out["Z RFC passages, human"]=(np.mean(s(rfc)>lim),len(rfc))
out["P PR Opus 5.5"]=(np.mean(o5>lim),len(o5),np.mean(o5>lp))
for n,t in prs.items(): z=s([nq(a) for a in t]); out["P PR "+n]=(np.mean(z>lim),len(z),np.mean(z>lp))
o=np.argsort(c.coef_[0]); w=np.array(v.get_feature_names_out()); w=w[ix] if N else w
pickle.dump((out,list(w[o[::-1][:40]]),list(w[o[:40]])),open(f"vfit_{k}_{N}.pkl","wb"))
