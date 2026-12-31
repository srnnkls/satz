from banv import new,old
from common import *
nm,m,A=pickle.load(open("new.pkl","rb"))["test"]; ix={a:i for i,a in enumerate(nm)}; me=[d for d in json.load(open("meta_test.json")) if d["name"] in ix and m[ix[d["name"]]]>=300]; sn,so=new(A,m),old(A,m)
def wil(k,n): z=1.96;p=k/n;c=(p+z*z/2/n)/(1+z*z/n);h=z*((p*(1-p)/n+z*z/4/n/n)**.5)/(1+z*z/n);return f"{100*max(c-h,0):.0f}-{100*(c+h):.0f}"
g=collections.defaultdict(dict); auc=lambda p,q:float(np.mean([(x>q).mean()+(x==q).mean()/2 for x in p]))
for d in me:
    c=d["credit"]; i=ix[d["name"]]
    if d["kind"]!="doc": continue
    if c=="none" and d["period"] in("-2014","2015-18","2019-22","2022-24"): g["human to 2024"].setdefault((d["repo"],d["period"]),i)
    elif c=="none" and d["period"]=="2025-26": g["uncredited "+("2025 H1" if d["date"]<"2025-07" else "2025 H2" if d["date"]<"2026" else "2026 H1" if d["date"]<"2026-07" else "2026 H2")].setdefault(d["repo"],i)
    elif d["period"]=="2025-26" and c!="none" and c!="other": k=c.replace("claude:","") if "opus" in c else c.replace("claude:","").split(" ")[0]; g[k].setdefault(d["repo"],i)
H=list(g["human to 2024"].values()); print("sealed test, 300 words and more, limit 20:  n | new | old")
for k in sorted(g):
    I=list(g[k].values())
    if len(I)<10: continue
    a,b=sn[I],so[I]; print(f"  {k:20s} {len(I):4d} | {100*np.mean(a>20):5.1f}% ({wil(sum(a>20),len(I))}) | {100*np.mean(b>20):5.1f}% ({wil(sum(b>20),len(I))})"+(f" | AUC {auc(a,sn[H]):.3f} {auc(b,so[H]):.3f}" if not k.startswith(("human","unc")) else ""))
for t in(.005,.01):
    a,b=np.quantile(sn[H],1-t),np.quantile(so[H],1-t); print(f"limits for {t:.1%} of the human documents: new {a:.0f}, old {b:.0f} | "+" ".join(f"{k}:{100*np.mean(sn[list(g[k].values())]>a):.0f}/{100*np.mean(so[list(g[k].values())]>b):.0f}" for k in sorted(g) if len(g[k])>=10 and not k.startswith(("human","unc"))))
P=collections.defaultdict(dict); L=[d for d in json.load(open("meta_test.json")) if d["kind"]=="pair"]
prs=[(L[i],L[i+1]) for i in range(0,len(L)-1,2) if L[i]["period"]=="pair-new" and L[i+1]["period"]=="pair-old"]; o={}
for a,b in prs:
    if a["name"] in ix and b["name"] in ix and a["credit"].startswith("claude") and min(m[ix[a["name"]]],m[ix[b["name"]]])>=100: o.setdefault(a["repo"],(ix[a["name"]],ix[b["name"]]))
I=np.array(list(o.values())); print("same file, Claude's additions against 2022 text, one per repository:",len(I),"| new: above 20",sum(sn[I[:,0]]>20),"and",sum(sn[I[:,1]]>20),"higher",sum(sn[I[:,0]]>sn[I[:,1]]),"| old: above 20",sum(so[I[:,0]]>20),"and",sum(so[I[:,1]]>20),"higher",sum(so[I[:,0]]>so[I[:,1]]))
