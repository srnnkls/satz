# usage: vendors.py   One word-and-pair score per vendor, same training size; tested on unseen documents and on essays (unseen genre). One limit per score: 99th percentile of held-out human texts.
import warnings; warnings.filterwarnings("ignore")
import pyarrow.parquet as pq,pyarrow.compute as pc,pyarrow as pa,numpy as np,collections,re,glob,gc,pickle
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfVectorizer
D="../ds/"; rng=np.random.default_rng(0); nq=lambda t:t.replace("\u2019","'"); TOK=r"(?u)\b[a-zA-Z][a-zA-Z']*\b"
V={"Claude":["claude-haiku-5-5","claude-sonnet-5-5","claude-opus-5-5"],"GPT":["gpt-6-luna","gpt-6.1-terra","gpt-6.1-sol"],"Gemini":["gemini-3.8-flash","gemini-3.7-flash","gemini-3.6-flash","gemini-3.5-flash-lite"],"DeepSeek":["deepseek-flash"]}
OLD=["gpt-4o-mini","gpt-5-mini","google/gemini-2.5-flash-lite","Qwen/Qwen3.8-27B","x-ai/grok-4.3","google/gemma-4-31B-it"]
GEN=["ccnews","gutenberg","medium","writingprompts","xsum","arxiv"]; PER=450; TEST=130
M=[];
for i,f in enumerate(("sd_train","sd_val","sd_test")):
    t=pq.read_table(D+f+".parquet",columns=["doc_id","dataset_id","kind","model","words"]).to_pandas(); t["f"]=i; t["r"]=np.arange(len(t)); M.append(t[(t.words>=100)&t.kind.isin([0,1])&t.dataset_id.isin(GEN)])
import pandas as pd; M=pd.concat(M); H=M[M.kind==0].drop_duplicates("doc_id").set_index("doc_id"); A=M[(M.kind==1)&M.doc_id.isin(H.index)]
docs=np.array(sorted(H.index)); test=set(rng.choice(docs,int(.35*len(docs)),replace=False)); pick=[]
def sel(name,models,split,n):
    a=A[A.model.isin(models)&(A.doc_id.isin(test)==(split=="test"))]
    for g in GEN:
        x=a[a.dataset_id==g]; x=x.sample(min(n,len(x)),random_state=1); pick.extend((name,split,g,m,d,f,r) for m,d,f,r in zip(x.model,x.doc_id,x.f,x.r))
for v,ms in V.items(): sel(v,ms,"train",PER)
for v,ms in V.items():
    for m in ms: sel(v,[m],"test",TEST//2 if len(ms)>1 else TEST)
for m in OLD: sel("other",[m],"test",TEST//2)
P=pd.DataFrame(pick,columns="v split g m d f r".split())
hd=set(P[P.split=="train"].d); hh=H[H.index.isin(test)]; hh=pd.concat([hh[hh.dataset_id==g].sample(600,random_state=2) for g in GEN]); need=collections.defaultdict(set)
for f,r in zip(P.f,P.r): need[f].add(r)
for x in (H.loc[list(hd)],hh):
    for f,r in zip(x.f,x.r): need[f].add(r)
T={}
for i,f in enumerate(("sd_train","sd_val","sd_test")):
    ix=np.array(sorted(need[i])); c=pq.read_table(D+f+".parquet",columns=["text"])["text"].take(pa.array(ix)); T.update({(i,r):nq(t) for r,t in zip(ix,c.to_pylist())}); del c; gc.collect()
P["t"]=[T[(f,r)] for f,r in zip(P.f,P.r)]; ht={d:T[(f,r)] for d,f,r in zip(H.loc[list(hd)].index,H.loc[list(hd)].f,H.loc[list(hd)].r)}; held=[T[(f,r)] for f,r in zip(hh.f,hh.r)]; hg=np.array(hh.dataset_id)
E=pq.read_table(D+"si.parquet",columns=["model","domain","category","text"]).to_pandas()
E=E[[("essay" in f"{a} {b}".lower()) for a,b in zip(E.domain,E.category)]]; EM=["claude-opus-5","claude-opus-5.5","claude-fable-5.2","gpt-5.6-sol","gpt-6-sol","gpt-6.1-sol","gpt-6.2-sol","gemini-3.8-flash","gemini-4-argon","gemini-4-neon","deepseek-v4-pro-0813","deepseek-v4.1-flash-1017","qwen4-max","grok-4.7","mistral-large-4"]
rd=lambda g:[nq(re.sub(r"```.*?(```|$)"," ",open(f,encoding="utf-8").read(),flags=re.S)) for f in sorted(glob.glob(f"../run/corpus/{g}/*.md"))]
prh=rd("pr-human"); pr5=rd("pr-opus5.5"); rfc=[" ".join(w[300:500]) for w in (t.split() for t in rd("doc-rfcs")) if len(w)>=500]
def train(vs,n=None):
    x=P[(P.split=="train")&P.v.isin(vs)]
    if len(vs)>1: x=pd.concat([x[x.v==v].groupby("g",group_keys=False).sample(PER//len(vs),random_state=3) for v in vs])
    X=list(x.t)+[ht[d] for d in x.d]; y=np.r_[np.ones(len(x)),np.zeros(len(x))]
    v=TfidfVectorizer(token_pattern=TOK,sublinear_tf=True,ngram_range=(1,2),min_df=5,max_features=60000); c=LogisticRegression(C=2,max_iter=300).fit(v.fit_transform(X),y); return (lambda t:c.decision_function(v.transform(t))),v,c,len(x)
S={"Claude":["Claude"],"GPT":["GPT"],"Gemini":["Gemini"],"DeepSeek":["DeepSeek"],"all four":list(V),"all but Claude":["GPT","Gemini","DeepSeek"],"all but GPT":["Claude","Gemini","DeepSeek"],"all but Gemini":["Claude","GPT","DeepSeek"],"all but DeepSeek":["Claude","GPT","Gemini"]}
R={}; W={}
for k,vs in S.items():
    s,v,c,n=train(vs); sh=s(held); lim=np.quantile(sh,.99); col={}
    for m,x in P[P.split=="test"].groupby("m"): col["U "+m]=(np.mean(s(list(x.t))>lim),len(x))
    for m in EM:
        t=[nq(z) for z in E[E.model==m].text if len(z.split())>=100]; col["E "+m]=(np.mean(s(t)>lim) if t else np.nan,len(t))
    col["Z PR human"]=(np.mean(s(prh)>lim),len(prh)); col["Z PR Opus 5.5"]=(np.mean(s(pr5)>lim),len(pr5)); col["Z RFC passages, human"]=(np.mean(s(rfc)>lim),len(rfc)); R[k]=col
    w=np.array(v.get_feature_names_out()); o=np.argsort(c.coef_[0]); W[k]=(list(w[o[::-1][:28]]),list(w[o[:22]])); print(k,"train pairs",n,flush=True)
print("share above the limit. U = unseen documents, E = essays (unseen genre), Z = other sets"); print(" "*32+"n    "+" ".join(k.rjust(16) for k in S))
for r in sorted(R["Claude"],key=lambda z:(z[0]!="U",z[0]!="E",)): print(r.ljust(30),str(R["Claude"][r][1]).rjust(5)," ".join(f"{R[k][r][0]:.3f}".rjust(16) for k in S))
for k in("Claude","GPT","Gemini","DeepSeek","all four"): print(k,"| AI:",", ".join(W[k][0]),"| human:",", ".join(W[k][1]))
