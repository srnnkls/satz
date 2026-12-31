import pandas as pd,os,random,shutil
M=os.environ["WORK"]+"/m/"; o=pd.read_parquet(M+"si/data/outputs.parquet"); T=M+"text_si/"; shutil.rmtree(T,ignore_errors=True)
n=o.groupby(["domain","scenario_id"]).model.nunique(); full=n[n==87].reset_index(); print(full.groupby("domain").size().to_dict())
o=o.merge(full[["scenario_id"]],on="scenario_id"); o=o[o.text.str.split().str.len()>=15]; r=o.groupby(["model","scenario_id"]).sample(n=1,random_state=1); e=o[o.domain=="essay"].groupby(["model","scenario_id"]).sample(frac=1,random_state=2).groupby(["model","scenario_id"]).head(4); r=pd.concat([r,e]).drop_duplicates(["model","scenario_id","sample"]).reset_index(drop=True); print(len(r),r.domain.value_counts().to_dict())
r["id"]=[f"{i:016x}" for i in range(len(r))]
for i,t in zip(r.id,r.text):
    d=T+str(int(i,16)%8); os.makedirs(d,exist_ok=True); open(f"{d}/{i}.md","w").write(t.strip()+"\n")
r.drop(columns=["system_prompt","user_prompt"]).to_pickle(M+"si_rows.pkl")
