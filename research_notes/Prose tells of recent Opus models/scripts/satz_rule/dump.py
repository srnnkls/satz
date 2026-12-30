# writes every training and test text as a file, group by group
import pickle,os,sys,glob,collections,json,hashlib
sys.path.insert(0,"."); os.chdir("../more"); src=open("mix.py").read(); ns={}
exec(src[:src.index("out={}")],ns); os.chdir("../rule"); S=ns["S"]; T=ns["T"]; held=ns["held"]; import pandas as pd
x=pd.concat([ns["wide"],ns["big"]]).drop_duplicates(["doc_id","model"]); rows=[]
def w(g,n,t):
    d=f"text/{g}/{n//2000}"; os.makedirs(d,exist_ok=True); open(f"{d}/{n}.md","w").write(t)
for i,(t,h,m,g,d) in enumerate(zip(x.text,x.h,x.model,x.dataset_id,x.doc_id)): w("train-ai",i,t); w("train-human",i,h); rows.append((i,m,g,d))
for i,t in enumerate(held): w("held",i,t)
for k in ns["ess"]: [w("essay-"+k,i,t) for i,t in enumerate(ns["ess"][k])]
for k,v in ns["dol"].items(): pass
pickle.dump(rows,open("train_rows.pkl","wb")); print(len(rows),len(held))
