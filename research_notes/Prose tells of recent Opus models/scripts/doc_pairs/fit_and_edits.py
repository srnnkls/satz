import warnings; warnings.filterwarnings("ignore")
import pickle,sys,re,numpy as np,collections,pyarrow.parquet as pq
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfVectorizer
P,ht,held,_=pickle.load(open("../learned/vdata.pkl","rb")); x=P[(P.split=="train")&(P.v=="Claude")]; TOK=r"(?u)\b[a-zA-Z][a-zA-Z']*\b"
v=TfidfVectorizer(token_pattern=TOK,sublinear_tf=True,ngram_range=(1,2),min_df=5,max_features=60000); c=LogisticRegression(C=2,max_iter=300).fit(v.fit_transform(list(x.t)+[ht[d] for d in x.d]),np.r_[np.ones(len(x)),np.zeros(len(x))]); s=lambda t:c.decision_function(v.transform([z.replace("\u2019","'") for z in t])); lim=np.quantile(s(held),.99); pickle.dump((v,c,lim),open("claude.pkl","wb"))
R=[]; hu={}
for f in("sd_train","sd_val","sd_test"):
    for r in pq.read_table(f"../ds/{f}.parquet",columns=["doc_id","kind","model","words","style","words_changed","text"],filters=[("model","in",["claude-opus-5-5","claude-sonnet-5-5"]),("kind","in",[2,3]),("words",">=",100)]).to_pylist():
        if r["doc_id"] not in ht: R.append(r)
    ids={r["doc_id"] for r in R}
    for r in pq.read_table(f"../ds/{f}.parquet",columns=["doc_id","kind","text"],filters=[("kind","=",0),("doc_id","in",list(ids))]).to_pylist(): hu[r["doc_id"]]=r["text"]
z=s([r["text"] for r in R]); hs=dict(zip(hu,s(list(hu.values())))); G=collections.defaultdict(list)
for r,a in zip(R,z): G[(r["kind"],r["style"] or "translated and back")].append((a,hs[r["doc_id"]],r["words_changed"]))
print("Opus and Sonnet 5.5 edits of human text: n, median share of words changed, flagged, originals flagged, edits that score above their original")
for k,g in sorted(G.items()): g=np.array(g,float); print(f"  {k[1]:22s} {len(g):4d}  {np.median(g[:,2]):.2f}  {np.mean(g[:,0]>lim):.2f}  {np.mean(g[:,1]>lim):.2f}  {np.mean(g[:,0]>g[:,1]):.2f}")
