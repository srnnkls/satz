# new repositories: half for training, half sealed for the final test, by owner
import json,hashlib,os,shutil,collections
half=lambda r:int(hashlib.sha1(("half"+r.split("/")[0].lower()).encode()).hexdigest(),16)%2
meta=collections.defaultdict(list)
for c in("n-ai","n-human"):
    for l in open(f"../wild/{c}.jsonl"):
        r=json.loads(l)
        if r["status"]!="ok": continue
        p="train" if half(r["repo"]) else "test"
        for d in r["docs"]:
            if d["words"]>=100: meta[p].append(dict(name=f"{c}+{d['name']}",repo=r["repo"],credit=d["credit"],period=d["period"],date=d["date"],kind="doc"))
        for q in r["pairs"]:
            for k in("new","old"): meta[p].append(dict(name=f"{c}+{q[k]}",repo=r["repo"],credit="+".join(q["credits"]) if k=="new" else "none",period="pair-"+k,date="",kind="pair"))
for p,L in meta.items():
    n=collections.Counter()
    for i,d in enumerate(L):
        c,a=d["name"].split("+"); o=f"new/{p}_{i//150}"; os.makedirs(o,exist_ok=True); shutil.copy(f"../wild/{c}/{a}.md",f"{o}/{d['name']}.md")
    json.dump(L,open(f"meta_{p}.json","w")); print(p,len(L),len({d["repo"] for d in L}))
