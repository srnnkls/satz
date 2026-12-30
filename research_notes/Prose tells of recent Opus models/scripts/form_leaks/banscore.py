# usage: banscore.py <collection> [project to leave out]...: scores of text added after a project banned AI-written contributions, without AI credit
import json,os,sys,re,subprocess as sp,numpy as np
sys.path.insert(0,"."); from neutral import sentences
c=sys.argv[1]; NOT=set(sys.argv[2:])
def sat(d): 
    o=sp.run(["../target/release/satz","lint","--config","neu.toml","--format","json","--values",d+"/"],capture_output=True,text=True).stdout; return {os.path.basename(x["path"])[:-3]:x["values"]["@score"] for x in json.loads(o or "[]")}
os.makedirs("plain/"+c,exist_ok=True)
for f in os.listdir(c):
    s=sentences(open(f"{c}/{f}").read()); n=" ".join(s).split()
    if len(n)>=100: open(f"plain/{c}/{f}","w").write("\n\n".join(" ".join(s[i:i+4]) for i in range(0,len(s),4))+"\n")
S=sat(c); N=sat("plain/"+c); G={"kept":[],"credits a named AI after its ban":[]}
for l in open(c+".jsonl"):
    r=json.loads(l)
    if r["status"]!="ok" or r["repo"] in NOT or not r.get("since"): continue
    g="credits a named AI after its ban" if any(k not in("none","other") for k in r["credits"]) else "kept"
    x=[(d["name"],d["date"],d["path"]) for d in r["docs"]]+([(r["added"]["name"],"added paragraphs","")] if r["added"] else [])
    for n,date,p in x:
        if n in S: G[g].append((r["repo"],date,p,S[n],N.get(n),len(open(f"{c}/{n}.md").read().split())))
q=lambda v:f"n {len(v)} median {np.median(v):.0f} above 20: {np.sum(np.array(v)>20)} = {100*np.mean(np.array(v)>20):.0f}%" if v else "n 0"
for g,L in G.items():
    print("\n##",g); [print(f"  {a:36s} {b:17s} {d:5.0f} {'' if e is None else round(e):>5} {w:6d}w  {p[-50:]}") for a,b,p,d,e,w in L]
    for nm,F in(("whole documents",lambda x:x[1][:2]=="20"),("added paragraphs",lambda x:x[1][:2]!="20")):
        X=[x for x in L if F(x) and x[5]>=300]; one={}; [one.setdefault(x[0],x) for x in X]
        print(" ",nm,q([x[3] for x in X]),"| plain sentences",q([x[4] for x in X if x[4] is not None]),"| one per project",q([x[3] for x in one.values()]))
    one={}; [one.setdefault(x[0],[]).append(x[3]) for x in L if x[5]>=300]; print("  project medians",q([float(np.median(v)) for v in one.values()]))
