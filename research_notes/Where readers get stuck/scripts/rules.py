# within each document: how many findings fall on the criticised lines, against the share of words in those lines
import pickle,collections,numpy as np
D=[(pickle.load(open("kept.pkl","rb")),)+pickle.load(open("feat.pkl","rb"))]+[(pickle.load(open(f"k2_{i}.pkl","rb")),)+pickle.load(open(f"f2_{i}.pkl","rb")) for i in range(3)]
O=collections.defaultdict(lambda: collections.defaultdict(list)); n=collections.Counter(); seen=set()
for C,R,L in D:
    for c in C:
        if c["id"] in seen or c["id"] not in L: continue
        seen.add(c["id"]); g={"T":"asks","S":"asks","R":"asks"}.get(c["kind"],c["kind"]); U=[(u,f) for u,f in zip(c["U"],R[c["id"]]) if u["new"]]; n[g]+=1
        w=sum(f["words"] for u,f in U); t=sum(f["words"] for u,f in U if u["target"]); 
        if not w or t==w: continue
        for l,col,rule,m in L[c["id"]]:
            q=[u for u,f in U if (u["line"],u["col"])<=(l,col) and l-1<=u["lines"][-1]]
            if q: O[rule][g].append((bool(q[-1]["target"]),t/w,c["id"])); O["all rules"][g].append((bool(q[-1]["target"]),t/w,c["id"]))
print(dict(n)); rng=np.random.default_rng(3)
def s(v): return sum(a for a,_,_ in v),sum(b for _,b,_ in v)
def ratio(v):
    by=collections.defaultdict(list); [by[x[2]].append(x) for x in v]; k=list(by); z=[]
    for _ in range(400):
        a=b=0
        for i in rng.integers(0,len(k),len(k)):
            for x in by[k[i]]: a+=x[0]; b+=x[1]
        z.append(a/max(b,1e-9))
    return np.quantile(z,[.05,.95])
rows=[]
for r,d in O.items():
    v=d["asks"]+d["remove"]+d["repeat"]+d["vague"]; 
    if len(v)+len(d["other"])<20 or not v or not d["other"]: continue
    a,e=s(v); oa,oe=s(d["other"]); lo,hi=ratio(v); rows.append((a/e,f"{r:22} criticised lines: {a:3d} found, {e:5.1f} expected, ratio {a/e:.1f} [{lo:.1f}-{hi:.1f}]   other comments: {oa:3d}, {oe:5.1f}, ratio {oa/oe:.1f}"))
for z,l in sorted(rows,reverse=True): print(l)
