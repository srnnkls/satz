# findings of the two rules per group and half, and samples for reading
import json,subprocess,os,hashlib,random,re,collections,numpy as np,pickle; from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"],"gemini":["gemini"],"codex":["codex"]}
def lint(d):
    o=subprocess.run([B,"lint",d,"--enable","unexplained-term,unseen-work","--disable","duplicate-content"],capture_output=True,text=True,cwd=S+"vend/empty"); 
    if o.returncode>1: print(d,o.stderr[:300])
    return [m.groups() for m in re.finditer(r"(?m)^(.+?):(\d+):(\d+): \w+ \[(unexplained-term|unseen-work)\] (.*)$",o.stdout)]
os.makedirs("empty/.git",exist_ok=True); P=sorted(os.listdir(S+"praise/md")); D=[S+"vend/docs/"+g for v in G.values() for g in v]
with ThreadPoolExecutor(4) as e: R=dict(zip(D,e.map(lint,D))); PR=[y for d in e.map(lint,[S+"praise/md/"+p for p in P]) for y in d]
F=[]
for k,v in G.items():
    for g in v:
        for f,l,c,r,m in R[S+"vend/docs/"+g]: F.append((k,h(M[f"{g}/{os.path.basename(f)[:-3]}"]["repo"]),r,os.path.join(S+"vend/empty",f),int(l),m))
for f,l,c,r,m in PR: F.append(("praised",None,r,os.path.join(S+"vend/empty",f),int(l),m))
pickle.dump(F,open("newr.pkl","wb")); U=pickle.load(open("ut.pkl","rb")); N=collections.Counter((x[0],x[1]) for x in U)
for r in("unexplained-term","unseen-work"):
    print(r," ".join(f"{k} "+"/".join(f"{100*len({x[3] for x in F if x[0]==k and x[1]==s and x[2]==r})/N[k,s]:.1f}" for s in(True,False)) for k in G),f"praised {100*len({x[3] for x in F if x[0]=='praised' and x[2]==r})/(N['praised',True]+N['praised',False]):.1f}","findings",sum(x[2]==r for x in F))
