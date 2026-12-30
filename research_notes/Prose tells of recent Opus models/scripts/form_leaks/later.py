# usage: later.py <collection>... ; period, credit, policy and within-file tests on what collect.py wrote
import json,os,sys,re,subprocess as sp,collections,numpy as np
from math import comb
sys.path.insert(0,"."); from neutral import neutral,sentences
def sat(d): 
    o=sp.run(["../target/release/satz","lint","--config","neu.toml","--format","json","--values",d+"/"],capture_output=True,text=True).stdout; return {os.path.basename(x["path"])[:-3]:x["values"]["@score"] for x in json.loads(o or "[]")}
R=[];S={};N={}
for c in sys.argv[1:]:
    k=[json.loads(l) for l in open(c+".jsonl")]; R+=[dict(r,col=c) for r in k if r["status"]=="ok"]; print(c,collections.Counter(r["status"] for r in k)); os.makedirs("plain/"+c,exist_ok=True)
    for f in os.listdir(c):
        t=open(f"{c}/{f}").read(); s=sentences(t); n=" ".join(s).split()
        if len(n)>=100: open(f"plain/{c}/{f}","w").write("\n\n".join(" ".join(s[i:i+4]) for i in range(0,len(s),4))+"\n")
    S.update({(c,a):b for a,b in sat(c).items()}); N.update({(c,a):b for a,b in sat("plain/"+c).items()})
q=lambda v:f"n {len(v):4d}  median {np.median(v):5.0f}  above 20: {np.sum(np.array(v)>20):3d} = {100*np.mean(np.array(v)>20):.1f}%" if len(v) else "n 0"
print("\nadded documents without any AI credit, one per repository and period")
for p in("-2014","2015-18","2019-22","2022-24","2025-26"):
    x=[(S[r["col"],d["name"]],N.get((r["col"],d["name"]))) for r in R for d in r["docs"] if d["credit"]=="none" and d["period"]==p and d["words"]>=330 and (r["col"],d["name"]) in S]; print(f"  {p:8s}",q([a for a,_ in x]),"| plain sentences",q([b for _,b in x if b is not None]))
print("  uncredited, by quarter"); H=collections.defaultdict(list)
for r in R:
    for d in r["docs"]:
        if d["credit"]=="none" and d["period"] in("2022-24","2025-26") and d["words"]>=330 and (r["col"],d["name"]) in S: y,m=d["date"][:4],int(d["date"][5:7]); H[f"{y} Q{(m+2)//3}"].append(S[r["col"],d["name"]])
for k in sorted(H): print("   ",k,q(H[k]))
print("\n2025-26 by credit, one per repository"); g=collections.defaultdict(dict)
for r in R:
    for d in r["docs"]:
        if d["period"]=="2025-26" and d["words"]>=330 and (r["col"],d["name"]) in S: 
            c=d["credit"]; fam=re.sub(r"[ .]\d.*","",c); g[fam].setdefault(r["repo"],S[r["col"],d["name"]]); 
            if c.startswith("claude"): g["any claude"].setdefault(r["repo"],S[r["col"],d["name"]])
            if c.startswith("claude:opus"): g[c].setdefault(r["repo"],S[r["col"],d["name"]])
for k in sorted(g): print(f"  {k:18s}",q(list(g[k].values())))
b=[(g["any claude"][r],g["none"][r]) for r in g["any claude"] if r in g["none"]]; print("  same repository, 2025-26, credited against uncredited: n",len(b),"medians",np.median([x for x,_ in b]).round() if b else "",np.median([y for _,y in b]).round() if b else "","credited higher in",sum(x>y for x,y in b))
V=collections.defaultdict(list)
for r in R:
    for p in r["pairs"]:
        a,b=N.get((r["col"],p["new"])),N.get((r["col"],p["old"]))
        m=p["credits"]
        if len(m)==1 and None not in(a,b): V["5 or later" if re.search(r" 5",m[0]) else "4.x"].append((a,b))
print("\nparagraphs added by Claude against the 2022 text of the same file")
P=[(r["repo"],p,S.get((r["col"],p["new"])),S.get((r["col"],p["old"])),N.get((r["col"],p["new"])),N.get((r["col"],p["old"]))) for r in R for p in r["pairs"]]
def pr(L,name):
    d=[(a,b) for a,b in L]; k=sum(a>b for a,b in d); n=len(d); 
    if n: print(f"  {name}: n {n}, medians {np.median([a for a,_ in d]):.0f} / {np.median([b for _,b in d]):.0f}, added higher in {k} ({100*k/n:.0f}%), added above 20: {sum(a>20 for a,_ in d)}, old above 20: {sum(b>20 for _,b in d)}, sign test p {2*sum(comb(n,i) for i in range(k,n+1))/2**n:.1e}")
def first(L):
    s=set(); return [x for x in L if not (x[0] in s or s.add(x[0]))]
pr([(x[2],x[3]) for x in P if None not in x[2:4]],"all files"); pr([(x[2],x[3]) for x in first([x for x in P if None not in x[2:4]])],"one file per repository"); pr([(x[4],x[5]) for x in first([x for x in P if None not in x[4:6]])],"one per repository, plain sentences only")
for k in V: pr(V[k],"plain sentences, Claude "+k)
print("\nprojects whose contribution text restricts AI")
for r in R:
    if r.get("policy"):
        a=[(d["path"],d["date"],round(S[r["col"],d["name"]])) for d in r["docs"] if d["period"]=="after policy" and d["words"]>=330 and (r["col"],d["name"]) in S]
        if a or r["col"]=="c-noai": print("  ",r["repo"],r["policy"]["since"],repr(r["policy"]["text"][:230]),a)
