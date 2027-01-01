# findings of std/terms per group and half, as satz reports them
import subprocess,os,re,hashlib,json,collections,pickle; from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"],"gemini":["gemini"],"codex":["codex"]}
def lint(d):
    o=subprocess.run([B,"lint",d,"--enable","std/terms,unseen-work","--disable","duplicate-content,duplicate-heading"],capture_output=True,text=True,cwd="empty")
    if o.returncode>1: print(d[-40:],o.stderr[:200])
    return [m.groups() for m in re.finditer(r"(?m)^(.+?):(\d+):\d+: \w+ \[(unexplained-term|padding-noun|unseen-work)\] (.*)$",o.stdout)]
J=[(k,g,S+"vend/docs/"+g) for k,v in G.items() for g in v]+[("praised",p,S+"praise/md/"+p) for p in sorted(os.listdir(S+"praise/md"))]
with ThreadPoolExecutor(4) as e: F=[(k,h(M[f"{g}/{os.path.basename(f)[:-3]}"]["repo"]) if k!="praised" else h(g),r,os.path.normpath(os.path.join("empty",f)),int(l),m) for (k,g,d),o in zip(J,e.map(lambda j:lint(j[2]),J)) for f,l,r,m in o]
pickle.dump(F,open("final.pkl","wb")); N=collections.Counter((x[0],x[1]) for x in pickle.load(open("ut.pkl","rb")))
for r in("unexplained-term","padding-noun","unseen-work"): print(f"{r:17s}"," ".join(f"{k} "+"/".join(f"{100*len({x[3] for x in F if x[0]==k and x[1]==s and x[2]==r})/N[k,s]:.1f}" for s in(True,False)) for k in [*G,"praised"]),"| all C5",round(100*len({x[3] for x in F if x[0]=="C5" and x[2]==r})/(N["C5",True]+N["C5",False]),1),"C5.5",round(100*len({x[3] for x in F if x[0]=="C5.5" and x[2]==r})/(N["C5.5",True]+N["C5.5",False]),1))
t=lambda x:re.search(r'"the (.+?)"|little to "(.+?)"',x[5]); print("human and praised:",[(t(x)[1] or t(x)[2]) for x in F if x[0] in("human","praised") and x[2]!="unseen-work"])
U="terminal verdict|endpoint surface|terminal-notify guard|audit harness|breakpoint tiers|wire contract|invocation envelope|web tiers|free-tier ceiling|review surface|cache tiers|loaded surface|claim ledger|index probe|cleanest seam|care floor|evening-review contract|web contract|bridge receipt|no-row-identifiers-leaked invariant|offline harness|strict gates".split("|"); got={(t(x)[1] or t(x)[2]) for x in F if x[0][0]=="C" and x[2]!="unseen-work"}; print("of the 26 judged, still reported:",len([u for u in U if u in got]),"not:",[u for u in U if u not in got])
