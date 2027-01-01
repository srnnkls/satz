# one folder per credited version, documents of 300 prose words or more, at most one per repository and version
import json,os,re,shutil,collections
S=os.environ["WORK"]+"/"; D=S+"vend/docs/"; shutil.rmtree(D,ignore_errors=True); meta={}; seen=set(); n=collections.Counter()
for f in("meta_train","meta_test"):
    for d in json.load(open(S+f"v2/{f}.json")):
        if d["kind"]!="doc": continue
        c=d["credit"]; g=re.sub(r"[ :]","-",c) if c.startswith("claude:") else c if c in("codex","gemini") else "human" if c=="none" and d["period"] in("-2014","2015-18","2019-22") else None
        p=S+"wild/"+d["name"].replace("+","/")+".md"
        if not g or (g,d["repo"]) in seen or not os.path.exists(p): continue
        seen.add((g,d["repo"])); k=f"{n[g]:04d}"; n[g]+=1; os.makedirs(D+g,exist_ok=True); shutil.copy(p,f"{D}{g}/{k}.md"); meta[f"{g}/{k}"]=dict(repo=d["repo"],date=d["date"])
for f in("g","c"):
    for l in open(f+".jsonl"):
        r=json.loads(l)
        for d in r.get("docs",[]):
            g=d["credit"]
            if (g,r["repo"]) in seen: continue
            seen.add((g,r["repo"])); k=f"{n[g]:04d}"; n[g]+=1; os.makedirs(D+g,exist_ok=True); shutil.copy(f"{f}/{d['name']}.md",f"{D}{g}/{k}.md"); meta[f"{g}/{k}"]=dict(repo=r["repo"],date=d["date"],who=d["who"])
json.dump(meta,open("meta.json","w")); print(dict(sorted(n.items())))
