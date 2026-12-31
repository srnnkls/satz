import json,re,os,shutil,subprocess,pickle,hashlib,pandas as pd,numpy as np
M=os.environ["WORK"]+"/m/"; ev=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
S=pd.read_pickle(M+"../mine_edits/sent.pkl"); print(S.shape,list(S.columns)); assert all(ev(t) for t in S.task.unique()); print("tasks",S.task.nunique(),"quoted",(S.nc>0).sum())
# whole files of the documentation edits: every sentence before, and whether it is still there after
K=json.load(open(M+"docpairs.json")); T=M+"text_df/0/"; shutil.rmtree(M+"text_df",ignore_errors=True); os.makedirs(T)
for i,x in enumerate(K):
    for j,k in enumerate("ab"): open(f"{T}{2*i+j:016x}.md","w").write(x[k])
L=json.loads(subprocess.run([os.environ["SATZ"],"query","--json","--path",M+"text_df/0","(sentence :node ?n :node ?n :prose /.+/ @p :prosewords /.+/ @w) @s"],capture_output=True,text=True).stdout)
B={}
for r in L: B.setdefault(int(re.search(r"([0-9a-f]{16})\.md",r["s"]["address"]).group(1),16),[]).append((r["p"],int(r["w"]),r["s"]["text"][:2]))
nz=lambda t:re.sub(r"\W+"," ",t.lower()).strip(); rows=[]
for i,x in enumerate(K):
    a,b=B.get(2*i,[]),{nz(t) for t,_,_ in B.get(2*i+1,[])}; seen=set()
    for t,w,h in a:
        k=nz(t)
        if w<4 or k in seen: continue
        seen.add(k); rows.append((x["repo"],i,t,w,h=="**",k not in b))
D=pd.DataFrame(rows,columns=["repo","pair","text","w","label","cut"]); g=D.groupby("pair").cut.agg(["mean","size"]); D=D[D.pair.isin(g[(g["mean"]<.95)&(g["size"]>=8)].index)]; print("doc sentences",len(D),"cut or changed",int(D.cut.sum()),"files",D.pair.nunique(),"repos",D.repo.nunique()); D.to_pickle(M+"docsent.pkl")
