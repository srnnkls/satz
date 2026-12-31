# training pairs from slop-detect-dataset-v6: every family, newest models first, each text with its human original
import pyarrow.parquet as pq,pandas as pd,numpy as np,pickle,os,re,hashlib
fam={"claude":["claude-opus-5-5","claude-sonnet-5-5","claude-haiku-5-5"],"gpt":["gpt-6.1-sol","gpt-6.1-terra","gpt-6-luna","gpt-5-mini"],"gemini":["gemini-3.8-flash","gemini-3.7-flash","gemini-3.6-flash","gemini-3.5-flash-lite"],"deepseek":["deepseek-flash"],"qwen":["Qwen/Qwen3.8-27B"],"grok":["x-ai/grok-4.3"],"gemma":["google/gemma-4-31B-it","google/gemma-4-26B-A4B-it"]}
cap={"claude":[999,999,520],"gpt":[999,999,320,60],"gemini":[180,130,90,60],"deepseek":[430],"qwen":[220],"grok":[60],"gemma":[60,60]}; of={m:f for f,L in fam.items() for m in L}
nq=lambda t:t.replace("\u2019","'").replace("\u2018","'").replace("\u201c",'"').replace("\u201d",'"')
import sys; P,ht,held,ess=pickle.load(open("../learned/vdata.pkl","rb")); hs={re.sub(r"\W+"," ",nq(h)).strip()[:200] for h in held}
A=[];H=[]
for f in("sd_train","sd_val","sd_test"):
    A.append(pq.read_table(f"../ds/{f}.parquet",columns=["doc_id","dataset_id","model","text"],filters=[("model","in",list(of)),("kind","=",1),("words",">=",100)]).to_pandas()); H.append(pq.read_table(f"../ds/{f}.parquet",columns=["doc_id","text"],filters=[("kind","=",0),("words",">=",100)]).to_pandas())
H=pd.concat(H).drop_duplicates("doc_id").set_index("doc_id").text; A=pd.concat(A).drop_duplicates(["doc_id","model"]); A=A[A.doc_id.isin(H.index)]; A["h"]=H.loc[A.doc_id].values; b=A.h.map(lambda t:re.sub(r"\W+"," ",nq(t)).strip()[:200] in hs); print("dropped as test originals",b.sum()); A=A[~b]
o=[]
for (g,m),x in A.groupby(["dataset_id","model"]): k=cap[of[m]][fam[of[m]].index(m)]; o.append(x.sample(min(k,len(x)),random_state=1))
x=pd.concat(o,ignore_index=True); x["fam"]=x.model.map(of); hid={d:i for i,d in enumerate(x.doc_id.unique())}; x["hid"]=x.doc_id.map(hid)
def w(g,n,t): d=f"text/{g}/{n//700}"; os.makedirs(d,exist_ok=True); open(f"{d}/{n}.md","w").write(t)
for i,t in enumerate(x.text): w("ai",i,t)
for d,i in hid.items(): w("human",i,H[d])
x[["model","fam","dataset_id","doc_id","hid"]].to_pickle("rows.pkl"); print(len(x),"AI,",len(hid),"human"); print(x.groupby("fam").size().to_dict())
