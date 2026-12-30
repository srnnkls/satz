# usage: quarters.py <collection>... : uncredited added documents by half year, one per repository and period; collections drawn at random and those chosen for later Claude credits kept apart
import json,os,sys,subprocess as sp,collections,numpy as np
def sat(d): 
    o=sp.run(["../target/release/satz","lint","--config","neu.toml","--format","json","--values",d+"/"],capture_output=True,text=True).stdout; return {os.path.basename(x["path"])[:-3]:x["values"]["@score"] for x in json.loads(o or "[]")}
def wil(k,n): 
    z=1.96; p=k/n; c=(p+z*z/2/n)/(1+z*z/n); h=z*((p*(1-p)/n+z*z/4/n/n)**.5)/(1+z*z/n); return f"{100*(c-h):.0f} to {100*(c+h):.0f}"
for c in sys.argv[1:]:
    S={}; H=collections.defaultdict(list); T=collections.defaultdict(list)
    for x in c.split("+"):
        s=sat(x)
        for l in open(x+".jsonl"):
            r=json.loads(l)
            if r["status"]!="ok": continue
            cr=any(d["credit"].startswith("claude") for d in r["docs"])
            for d in r["docs"]:
                if d["credit"]=="none" and d["period"]!="after policy" and d["words"]>=330 and d["name"] in s:
                    y=int(d["date"][:4]); k="to 2014" if y<2015 else "2015-19" if y<2020 else "2020-22" if y<2023 else str(y) if y<2025 else f"{y} H{1+(int(d['date'][5:7])>6)}"; H[k].append(s[d["name"]])
                    if y>=2025: T[("some documents credited to Claude" if cr else "none credited")+f" {y}"].append(s[d["name"]])
    print("##",c)
    for G in(H,T):
        for k in sorted(G,key=lambda k:(k!="to 2014",k)): v=np.array(G[k]); print(f"  {k:42s} n {len(v):4d} median {np.median(v):5.0f} above 20: {np.sum(v>20):3d} {100*np.mean(v>20):.0f}% ({wil(np.sum(v>20),len(v))})")
