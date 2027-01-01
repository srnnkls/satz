# findings of padding-noun with further nouns added, per group; then a sample by noun for the reader to judge
import pickle,json,os,re,subprocess,hashlib,collections,random; from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; M=json.load(open("meta.json")); E=pickle.load(open("est2.pkl","rb")); W=pickle.load(open("est.pkl","rb")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
X="path paths layer layers flow flows loop loops side half shape shapes boundary boundaries picture step".split(); EST=sorted({f"{a} {b}" for (a,b),n in W.items() if n>=2 and b in X}|{f"{a} {b}" for (a,b),n in E.items() if n>=2 and b in X})
os.makedirs("pd/.git",exist_ok=True); open("pd/satz.toml","w").write("[lint]\nenable=['padding-noun']\ndisable=['duplicate-content','duplicate-heading']\n[lint.data]\npadding="+json.dumps(X)+"\nestablished="+json.dumps(EST)+"\n")
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"]}
def lint(d):
    o=subprocess.run([B,"lint",d],capture_output=True,text=True,cwd="pd"); 
    if o.returncode>1: print(o.stderr[:300])
    return [m.groups() for m in re.finditer(r'(?m)^(.+?):(\d+):\d+: \w+ \[padding-noun\] "(\w+)" adds little to "(.+?)";',o.stdout)]
J=[(k,S+"vend/docs/"+g) for k,v in G.items() for g in v]+[("praised",S+"praise/md/"+p) for p in sorted(os.listdir(S+"praise/md"))]
with ThreadPoolExecutor(4) as e: R=[(k,os.path.normpath(os.path.join("pd",f)),int(l),n,t) for (k,d),o in zip(J,e.map(lambda j:lint(j[1]),J)) for f,l,n,t in o]
pickle.dump(R,open("smp.pkl","wb")); N=collections.Counter(x[0] for x in pickle.load(open("ut.pkl","rb"))); sg=lambda n:{"boundaries":"boundary"}.get(n,n.rstrip("s"))
for n in ["surface","machinery","posture","story"]+sorted({sg(x) for x in X}): print(f"{n:10s}"," ".join(f"{k} {100*len({x[1] for x in R if x[0]==k and sg(x[3])==n})/N[k]:.1f}%" for k in list(G)+["praised"]))
