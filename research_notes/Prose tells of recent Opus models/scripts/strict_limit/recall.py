# what both models catch at the limits that give the same number of false alarms on the sealed human texts
import sys,os,contextlib,io; H3=os.getcwd(); sys.path.insert(0,"../v2"); os.chdir("../v2")
with contextlib.redirect_stdout(io.StringIO()): from fpr import *
os.chdir(H3); ixv={str(v):i for i,v in enumerate(V)}
v3,W3=pickle.load(open("final_v3.pkl","rb")); J3=[ixv[x] for x in v3]; n3=lambda A,m:np.asarray((A>0).astype(np.float32).tocsr()[:,J3]@W3).ravel()
def grp2(f,L,lo,hi): return np.concatenate([f(M[x][2],M[x][1])[(M[x][1]>=lo)&(M[x][1]<hi)] for x in L])
nm,m,AA=pickle.load(open("../v2/new.pkl","rb"))["test"]; ai=np.array(list(a.values())); hi=np.array(list(h.values())); cr={d["name"]:d["credit"] for d in json.load(open("../v2/meta_test.json"))}; ver=np.array([cr[nm[i]] for i in ai])
Rs,As=pickle.load(open("sealed.pkl","rb")); out={}
for name,f in(("current",new),("new",n3)):
    s=f(AA,m); G={"repo docs":s[ai],"repo Opus 4.x":s[ai[[("opus 4" in x) for x in ver]]],"repo Opus 5+":s[ai[[("opus 5" in x) for x in ver]]],"PRs 300+":grp2(f,P,300,B),"essays 300+":grp2(f,E,300,B),"PRs 100-300":grp2(f,P,100,300),"essays 100-300":grp2(f,E,100,300)}; out[name]=(f(As,np.array([r[3] for r in Rs])),G,s[hi],np.concatenate([grp2(f,["pr-human","held","docs-human"],100,B)]))
print("groups",{k:len(v) for k,v in out["new"][1].items()},"human repo docs",len(hi),"other dev human",len(out["new"][3]))
for k in(412,285,120,40,20,10,5,2):
    for name,(sh,G,hr,dv) in out.items(): t=np.sort(sh)[::-1][k]; print(f"{k:4d} false alarms ({100*k/len(sh):.4f}%) {name:8s} limit {t:5.1f} | "+" ".join(f"{g} {100*np.mean(x>t):.0f}" for g,x in G.items())+f" | human repo docs {int((hr>t).sum())}, dev human {int((dv>t).sum())}")
print("fixed limits"); 
for name,T in(("current",20),("current",50),("new",30),("new",50),("new",65),("new",70)): sh,G,hr,dv=out[name]; print(f"{name} {T}: sealed human {100*np.mean(sh>T):.4f}% | "+" ".join(f"{g} {100*np.mean(x>T):.0f}" for g,x in G.items())+f" | human repo docs {int((hr>T).sum())}/{len(hr)}, dev human {int((dv>T).sum())}/{len(dv)}")
