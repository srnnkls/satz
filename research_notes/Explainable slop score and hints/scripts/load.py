import json,os,pickle,collections
M=os.environ["WORK"]+"/m/"; D={}
import re
key=lambda a:re.search(r"([0-9a-f]{16})\.md",a).group(1)
for k in sorted(os.listdir(M+"text")):
    J=lambda n:json.load(open(f"{M}x/{k}.{n}.json"))
    for r in J("file"): D[key(r["s"]["address"])]=dict(w=int(r["w"]),s=[],p=[],shape=collections.Counter(),score=0.,big=[])
    for r in J("sent"): D[key(r["s"]["address"])]["s"].append((r["p"],int(r["w"])))
    for r in J("para"): D[key(r["s"]["address"])]["p"].append(int(r["w"]))
    for r in J("shape"):
        d=D[key(r["s"]["address"])]; d["shape"][r["s"]["type"]]+=1
        if r["s"]["type"] in("item","cell"): d["big"].append(int(r["s"]["attrs"].get("prosewords",0)))
    for r in J("lint"):
        if r["rule"]=="ai-wording": D[key(r["path"])]["score"]=float(r["values"]["@score"])
pickle.dump(D,open(M+"feat_raw.pkl","wb")); print(len(D),sum(len(d["s"]) for d in D.values()))
