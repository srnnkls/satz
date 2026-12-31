import json,os,shutil,hashlib,subprocess
M=os.environ["WORK"]+"/m/"; T=M+"text_dp/0/"; shutil.rmtree(M+"text_dp",ignore_errors=True); os.makedirs(T); K=json.load(open(M+"docpairs.json"))
for i,x in enumerate(K):
    for j,k in enumerate("AB"): open(f"{T}{2*i+j:016x}.md","w").write(x[k]+"\n")
