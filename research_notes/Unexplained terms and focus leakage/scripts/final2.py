# findings of std/terms per group and half, as satz reports them
import subprocess,os,re,hashlib,json,collections,pickle; from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"],"gemini":["gemini"],"codex":["codex"]}
def lint(d):
    o=subprocess.run([B,"lint",d,"--enable","std/terms","--disable","duplicate-content,duplicate-heading"],capture_output=True,text=True,cwd="empty")
    if o.returncode>1: print(d[-40:],o.stderr[:200])
    return [m.groups() for m in re.finditer(r"(?m)^(.+?):(\d+):\d+: \w+ \[(unexplained-term|padding-noun|coined-terms|bare-code)\] (.*)$",o.stdout)]
J=[(k,g,S+"vend/docs/"+g) for k,v in G.items() for g in v]+[("praised",p,S+"praise/md/"+p) for p in sorted(os.listdir(S+"praise/md"))]
with ThreadPoolExecutor(4) as e: F=[(k,h(M[f"{g}/{os.path.basename(f)[:-3]}"]["repo"]) if k!="praised" else h(g),r,os.path.normpath(os.path.join("empty",f)),int(l),m) for (k,g,d),o in zip(J,e.map(lambda j:lint(j[2]),J)) for f,l,r,m in o]
pickle.dump(F,open("final2.pkl","wb")); N=collections.Counter((x[0],x[1]) for x in pickle.load(open("ut.pkl","rb")))
for r in("unexplained-term","padding-noun","coined-terms","bare-code"): print(f"{r:17s}"," ".join(f"{k} "+"/".join(f"{100*len({x[3] for x in F if x[0]==k and x[1]==s and x[2]==r})/N[k,s]:.1f}" for s in(True,False)) for k in [*G,"praised"]))
print("padding findings per file with one:",{k:round(len([x for x in F if x[0]==k and x[2]=="padding-noun"])/max(1,len({x[3] for x in F if x[0]==k and x[2]=="padding-noun"})),1) for k in [*G,"praised"]})
import random; random.seed(44)
for g,n in(("C5",16),("C5.5",10),("praised",12),("human",5)):
    L=[x for x in F if x[0]==g and x[2]=="padding-noun"]; print("##",g,len(L))
    for x in random.sample(L,min(n,len(L))):
        T=re.search(r'nothing to "(.+?)"',x[5])[1]; ls=open(x[3],errors="replace").read().split("\n"); s=" ".join(" ".join(ls[max(0,x[4]-2):x[4]+3]).split()); k=s.lower().find(T.lower()); print(f"  [{T}] …"+s[max(0,k-90):k+len(T)+60]+"…")
