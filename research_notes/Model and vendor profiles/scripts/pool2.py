# order the repositories: a named credit line in a PR body first, newest first
import json,glob,re,collections,hashlib
from multiprocessing import Pool
D="../repos/louisabraham_load-bearing/data/days/"; key=lambda s:hashlib.sha1(("9"+s).encode()).hexdigest()
R={"gemini":re.compile(r"(?i)co-authored-by:[^\n]*(?:gemini|jules)"),"codex":re.compile(r"(?i)co-authored-by:[^\n]*(?:codex|openai|chatgpt|\bgpt)")}
def one(f):
    o=[]
    if f[-16:-6]<"2025-06": return o
    for l in open(f,encoding="utf-8"):
        if not l.strip(): continue
        r=json.loads(l); b=r.get("body") or ""; a=(r.get("author") or "").lower()
        for k,x in R.items():
            if x.search(b): o.append((k,r["repo"],f[-16:-9]))
            elif k=="gemini" and ("jules" in a or "jules.google" in b) and f[-16:-6]>="2025-12": o.append((k,r["repo"],f[-16:-9]))
    return o
if __name__=="__main__":
    with Pool(4) as p: X=[x for o in p.imap_unordered(one,glob.glob(D+"*.jsonl"),16) for x in o]
    for k in R:
        L={}
        for q,r,m in X:
            if q==k: w=r.split("/")[0]; L[w]=max(L.get(w,("","")),(m,r))
        V=sorted(L.values(),key=lambda v:(v[0]<"2026-03",key(v[1]))); print(k,len(V),sum(v[0]>="2026-03" for v in V)); open(k+"2.list","w").write("\n".join(v[1] for v in V)+"\n")
