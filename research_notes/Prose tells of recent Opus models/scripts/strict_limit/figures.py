# every figure in docs/rules.md and the notes, for the shipped model (v3) and the one before it (v2, limit 20)
import sys,os,contextlib,io; H3=os.getcwd(); sys.path.insert(0,"../v2"); os.chdir("../v2")
with contextlib.redirect_stdout(io.StringIO()): from banv import *; import plain
from tab import gr
os.chdir(H3); v3,W3=pickle.load(open("final_v3.pkl","rb")); J3=[pos[x] for x in v3]; n3=lambda A,m:np.asarray((A[:,J3]>0)@W3).ravel()
def wil(k,n): z=1.96;p=k/n;c=(p+z*z/2/n)/(1+z*z/n);h=z*((p*(1-p)/n+z*z/4/n/n)**.5)/(1+z*z/n);return f"{100*max(c-h,0):.0f}-{100*(c+h):.0f}"
f=lambda x,T:f"{100*np.mean(x>T):5.1f}"
print("group | n 300+ | v3 at 40, 65, 70 | v2 at 20 | n 100-300 | v3 at 40, 65, 70 | v2 at 20")
for k,L in gr.items():
    a=np.concatenate([n3(M[g][2],0) for g in L]); b=np.concatenate([new(M[g][2],0) for g in L]); m=np.concatenate([M[g][1] for g in L]); q=m>=300; r=(m>=100)&(m<300); print(f"{k:32s} {q.sum():5d} | {f(a[q],40)} {f(a[q],65)} {f(a[q],70)} | {f(b[q],20)} | {r.sum():5d} | "+(f"{f(a[r],40)} {f(a[r],65)} {f(a[r],70)} | {f(b[r],20)}" if r.sum() else ""))
nm,m,A=pickle.load(open("../v2/new.pkl","rb"))["test"]; ix={a:i for i,a in enumerate(nm)}; L=json.load(open("../v2/meta_test.json")); a,b=n3(A,m),new(A,m); g=collections.defaultdict(dict)
for d in L:
    if d["kind"]!="doc" or d["name"] not in ix or m[ix[d["name"]]]<300: continue
    c=d["credit"]; i=ix[d["name"]]
    if c=="none" and d["period"] in("-2014","2015-18","2019-22","2022-24"): g["human to 2024"].setdefault((d["repo"],d["period"]),i)
    elif c=="none" and d["period"]=="2025-26": g["uncredited "+("2025 H1" if d["date"]<"2025-07" else "2025 H2" if d["date"]<"2026" else "2026 H1" if d["date"]<"2026-07" else "2026 H2")].setdefault(d["repo"],i)
    elif d["period"]=="2025-26" and c not in("none","other"): k=c.replace("claude:","") if "opus" in c else c.replace("claude:","").split(" ")[0]; g[k].setdefault(d["repo"],i)
g["= opus 5+"]={(k,r):i for k in g if re.match("opus 5",k) for r,i in g[k].items()}; g["= opus 4.x"]={(k,r):i for k in list(g) if re.match("opus 4",k) for r,i in g[k].items()}; g["= other vendors"]={(k,r):i for k in("codex","copilot","cursor","gemini") for r,i in g[k].items()}
print("sealed repository test, 300+ words")
for k in sorted(g):
    I=list(g[k].values())
    if len(I)>=10: print(f"  {k:20s} {len(I):4d} | v3 at 40 {f(a[I],40)} ({wil(int((a[I]>40).sum()),len(I))}) 65 {f(a[I],65)} 70 {f(a[I],70)} | v2 at 20 {f(b[I],20)}")
o={}; P=[d for d in L if d["kind"]=="pair"]
for x,y in [(P[i],P[i+1]) for i in range(0,len(P)-1,2) if P[i]["period"]=="pair-new" and P[i+1]["period"]=="pair-old"]:
    if x["name"] in ix and y["name"] in ix and x["credit"].startswith("claude") and min(m[ix[x["name"]]],m[ix[y["name"]]])>=100: o.setdefault(x["repo"],(ix[x["name"]],ix[y["name"]]))
I=np.array(list(o.values())); print("same file:",len(I),"above 40",int((a[I[:,0]]>40).sum()),"and",int((a[I[:,1]]>40).sum()),"higher",int((a[I[:,0]]>a[I[:,1]]).sum()))
z=np.asarray((plain.A[:,J3]>0)@W3).ravel(); Y=plain.Y; h=z[Y==0]; auc=lambda p,q:float(np.mean([(x>q).mean()+(x==q).mean()/2 for x in p])); print("plain sentences: AUC",round(auc(z[Y==1],h),3),"above 40:",f(z[Y==1],40),"of",int((Y==1).sum()),f(h,40),"of",len(h),"| 65:",f(z[Y==1],65),f(h,65))
import banv; banv.new=n3
for n_,P in(("ban",table(("banb","banc"),nocred)),("control",table(("ctl",),lambda r:True))): print(n_,"projects",len(P),"texts",sum(map(len,P.values())),"above 40: texts",sum(x[0]>40 for l in P.values() for x in l),"project medians",sum(np.median([x[0] for x in l])>40 for l in P.values()),"| above 65: texts",sum(x[0]>65 for l in P.values() for x in l),"medians",sum(np.median([x[0] for x in l])>65 for l in P.values()),"| ban scores",sorted((round(float(x[0])) for l in P.values() for x in l),reverse=True)[:9] if n_=="ban" else "")
def one(pred):
    r={}
    for k in g:
        if not k.startswith("=") and pred(k):
            for q,i in g[k].items(): r.setdefault(q,i)
    return np.array(list(r.values()))
for t,p in(("opus 5+",lambda k:k.startswith("opus 5")),("opus 4.x",lambda k:k.startswith("opus 4")),("others",lambda k:k in("codex","copilot","cursor","gemini")),("all Claude",lambda k:k.startswith(("opus","sonnet","fable","haiku")))): I=one(p); print("one per repository",t,len(I),"v3 at 40",f(a[I],40),"65",f(a[I],65),"70",f(a[I],70),"| v2 at 20",f(b[I],20))
