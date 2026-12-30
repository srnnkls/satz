# same number of pairs, different Claude authors: Haiku only vs Opus+Sonnet; plus all Opus+Sonnet added to the Haiku set
import sys,collections,warnings; warnings.filterwarnings("ignore")
from docs_common import *
import pyarrow.parquet as pq
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfVectorizer
TOK=r"(?u)\b[a-zA-Z][a-zA-Z']*\b"; P,ht,held,ess=pickle.load(open("../learned/vdata.pkl","rb")); rng=np.random.default_rng(3)
R=[]; hu={}
for f in("sd_train","sd_val","sd_test"):
    q=pq.read_table(f"../ds/{f}.parquet",columns=["doc_id","dataset_id","model","text"],filters=[("model","in",["claude-opus-5-5","claude-sonnet-5-5","claude-haiku-5-5"]),("kind","=",1),("words",">=",100)]).to_pandas(); h=pq.read_table(f"../ds/{f}.parquet",columns=["doc_id","text"],filters=[("kind","=",0),("words",">=",100)]).to_pandas().set_index("doc_id")["text"]
    q=q[q.doc_id.isin(h.index)]; q["h"]=h.loc[q.doc_id].values; R.append(q)
import pandas as pd; R=pd.concat(R); hs=set(held); R=R[~R.h.map(nq).isin(hs)]; big=R[R.model!="claude-haiku-5-5"].drop_duplicates("doc_id"); hk=R[R.model=="claude-haiku-5-5"].drop_duplicates("doc_id")
same=pd.concat([hk[hk.dataset_id==g].sample(min(n,sum(hk.dataset_id==g)),random_state=1) for g,n in big.dataset_id.value_counts().items()])
wide=pd.concat([hk[hk.dataset_id==g].head(1000) for g in hk.dataset_id.unique()])
S={"Haiku, same size":same,"Opus+Sonnet":big,"Haiku, large":wide,"Haiku large + Opus+Sonnet x3":pd.concat([wide,big,big,big])}
rd=lambda g:[nq(re.sub(r"```.*?(```|$)"," ",open(f,encoding="utf-8").read(),flags=re.S)) for f in sorted(glob.glob(f"../run/corpus/{g}/*.md"))]
hd=[window(prose(t)) for k,f,t in D]; hd=[x for x in hd if L(x)>=100]; dol=collections.defaultdict(list)
for l in open("dolci/train.jsonl"):
    r=json.loads(l); p=prose(r["text"])
    if L(p)>=100: dol[r["domain"]].append(window(p))
T={"PR Opus 5":rd("pr-opus5"),"PR Opus 5.5":rd("pr-opus5.5"),"PR Opus 5.6":rd("pr-opus5.6"),**{f"essay {k}":ess[k] for k in("claude-opus-5.5","claude-fable-5.2","gpt-6.2-sol","gemini-4-argon")},**{f"answers 5.5, {k}":v for k,v in sorted(dol.items(),key=lambda z:-len(z[1]))[:8]},"human PR":rd("pr-human"),"human docs":hd}
out={}
def run(k):
    x=S[k]; v=TfidfVectorizer(token_pattern=TOK,sublinear_tf=True,ngram_range=(1,2),min_df=4 if len(x)<4000 else 10,max_features=60000); c=LogisticRegression(C=2,max_iter=300).fit(v.fit_transform([nq(t) for t in x.text]+[nq(t) for t in x.h]),np.r_[np.ones(len(x)),np.zeros(len(x))]); s=lambda t:c.decision_function(v.transform([nq(z) for z in t])); lim=np.quantile(s(held),.99); pickle.dump((v,c,lim),open(f"mix_{list(S).index(k)}.pkl","wb")); return {n:np.mean(s(t)>lim) for n,t in T.items()}
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: res=dict(zip(S,e.map(run,S)))
    print("pairs",{k:len(v) for k,v in S.items()}); print(" "*34+"n   "+" | ".join(S))
    for n,t in T.items(): print(n.ljust(30),str(len(t)).rjust(5),"  ".join(f"{res[k][n]:.3f}".rjust(12) for k in S))
