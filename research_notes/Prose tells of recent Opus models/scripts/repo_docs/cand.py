# repos whose merged PR descriptions credit exactly one Opus version, with a sign that the PR touches documentation
import json,glob,re,collections,random,pickle
from multiprocessing import Pool
D="../load-bearing/data/days/"
def one(f):
    out=[]; 
    for l in open(f,encoding="utf-8"):
        if not l.strip(): continue
        r=json.loads(l); b=r.get("body") or ""; a=r.get("author") or ""
        if "[bot]" in a or not re.search(r"(?i)co-authored-by: *claude|claude\.com/claude-code|claude\.ai/code",b): continue
        m={x[1].replace("-",".") for x in re.findall(r"(?i)Claude[ -](Opus)[ -](\d(?:[.-]\d)?)(?!\d)",b)}
        o=set(re.findall(r"(?i)Claude[ -](Fable|Sonnet|Haiku)[ -]\d",b))
        if len(m)==1 and not o: out.append((r["repo"],a,m.pop(),r["ts"][:10],bool(re.search(r"(?i)\bdocs?/|\.md\b|documentation|readme",b))))
    return out
if __name__=="__main__":
    fs=[f for f in sorted(glob.glob(D+"*.jsonl")) if f[-16:-6]>="2026-02"]
    with Pool(4) as p: R=[x for o in p.imap(one,fs,8) for x in o]
    pickle.dump(R,open("cand.pkl","wb")); print(len(fs),fs[0][-16:-6],fs[-1][-16:-6],len(R))
    for v in("4.5","4.6","4.7","4.8","5","5.5","5.6"):
        r=[x for x in R if x[2]==v]; d=[x for x in r if x[4]]; print(v,"PRs",len(r),"repos",len({x[0] for x in r}),"owners",len({x[0].split("/")[0] for x in r}),"| mention docs: repos",len({x[0] for x in d}),"owners",len({x[0].split('/')[0] for x in d}),"dates",min(x[3] for x in r) if r else "",max(x[3] for x in r) if r else "")
