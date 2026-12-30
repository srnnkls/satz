# usage: prepare.py <load-bearing data/days> <human docs dir> <sd_opus.pkl> <slop-index outputs.parquet> <out dir>
# One Markdown file per document, grouped by directory. PRs: one per author, at least 100 words, English.
import sys,glob,re,json,os,pickle,collections,hashlib
from multiprocessing import Pool
W=re.compile(r"[A-Za-z][A-Za-z'’-]*")
def words(b):
    t=re.sub(r"(?s)```.*?(?:```|$)"," ",b); t=re.sub(r"`[^`\n]*`"," X ",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"https?://\S+"," ",t)
    return W.findall(t.lower())
def strip(b):
    b=b.replace("\r\n","\n").replace("\r","\n"); b=re.sub(r"(?s)<!--.*?-->","",b)
    return re.sub(r"(?im)^.*(?:Generated with|co-authored-by|claude-session).*$","",b).strip()+"\n"
def one(f):
    m=f[-16:-9]; out=[]
    for l in open(f,encoding="utf-8"):
        r=json.loads(l) if l.strip() else {}
        b=r.get("body") or ""; a=r.get("author") or ""
        if "[bot]" in a or re.search(r"(?i)dependabot|renovate|snyk|<summary>Release notes",b): continue
        cc=bool(re.search(r"Generated with \[?Claude Code|claude\.com/claude-code|claude\.ai/code|co-authored-by: *claude",b,re.I))
        if m<="2025-03":
            if cc or re.search(r"(?i)copilot|cursor|devin|\bgpt|coderabbit",b): continue
            g="human"
        else:
            if not cc: continue
            mods={x[1].replace("-",".") for x in re.findall(r"(?i)Claude[ -](Opus)[ -](\d(?:[.-]\d)?)(?!\d)",b)}|{x[0] for x in re.findall(r"(?i)Claude[ -](Fable|Sonnet|Haiku)[ -]\d",b)}
            if len(mods)!=1: continue
            g=mods.pop()
            if g not in("4.6","4.7","4.8","5","5.5","5.6"): continue
            g="opus"+g
        t=strip(b); w=words(t); n=len(w)
        if n<100 or sum(x in("the","a","to","is","and","of","in") for x in w)/n<.08: continue
        out.append((g,a,t))
    return out
if __name__=="__main__":
    days,hum,pkl,si,out=sys.argv[1:]; cnt=collections.Counter()
    def put(g,name,t):
        os.makedirs(f"{out}/{g}",exist_ok=True); open(f"{out}/{g}/{name}.md","w",encoding="utf-8").write(t); cnt[g]+=1
    fs=[f for f in sorted(glob.glob(days+"/*.jsonl")) if f[-16:-9]<="2025-03" or f[-16:-9]>="2026-02"]; seen=set()
    with Pool(4) as p:
        for o in p.imap(one,fs,8):
            for g,a,t in o:
                if (g,a) in seen: continue
                seen.add((g,a)); put("pr-"+g,hashlib.sha1(a.encode()).hexdigest()[:12],t)
    rows,H=pickle.load(open(pkl,"rb"))
    for x in rows:
        if x["kind"]!=1 or x["doc_id"] not in H: continue
        n=hashlib.sha1(x["doc_id"].encode()).hexdigest()[:12]; put(f"sd-{x['dataset_id']}-opus5.5",n,x["text"]); put(f"sd-{x['dataset_id']}-human",n,H[x["doc_id"]]["text"])
    import pyarrow.parquet as pq
    for x in pq.read_table(si,columns=["model","domain","scenario_id","sample","text"]).to_pylist():
        if x["domain"]=="essay" and "opus" in x["model"]: put("essay-"+x["model"].replace("claude-","").replace("opus-","opus").replace("4-8","4.8"),f"{x['scenario_id']}__{x['sample']}",x["text"])
    for g,pat,lim in(("doc-rfcs","rfcs/text/*.md",3000),("doc-go","proposal/design/*.md",50000)):
        for f in glob.glob(f"{hum}/{pat}"):
            m=re.search(r"(\d+)",os.path.basename(f))
            if m and 0<int(m[1])<=lim: put(g,os.path.basename(f)[:-3],open(f,errors="ignore").read())
    for k in sorted(cnt): print(k,cnt[k])
