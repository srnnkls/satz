# usage: ban.py <list> <out dir> <jobs>: policy text and date, then files and paragraphs added after it without AI credit.
# A line 'owner/name 2026-03-17' skips the policy and takes that date (the control projects).
import re,sys
src=open("collect.py").read(); src=src[:src.index("def one(r):")]; sys.argv=["x","-",sys.argv[1],sys.argv[2],sys.argv[3],"600"]; exec(src)
PF=re.compile(r"(?i)(^|/)([^/]*(contribut|ai[-_ ]?(policy|usage)|\bai\b|llm|slop|policy|policies)[^/]*|code[-_]of[-_]conduct)\.(md|rst|txt|adoc|mdx|smd)$|(?i:polic\w*|contribut\w*)/[^/]*\.(md|rst)$")
Q=re.compile(r"(?i)(AI|LLMs?|language models?|generative|artificial intelligence)\b")
BANQ=re.compile(r"(?i)not (be )?(accept|allow|permit|welcome)|prohibit|forbid|\bban|reject|do not|don't|must not|refrain|decline|\bno\b|closed|not include")
def one(r):
    r,fixed=(r.split()+[''])[:2]
    try:
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            d=os.path.abspath(tmp)+"/r"; p=sp.run(["git","clone","-q","--bare","--filter=blob:none","--single-branch",f"https://github.com/{r}",d],env=ENV,capture_output=True,timeout=240)
            if p.returncode: return dict(repo=r,status="clone failed")
            show=lambda sha,f: git(d,"cat-file","blob",f"{sha}:{f}").replace("\r\n","\n"); pol=[]
            for f in [f for f in git(d,"ls-tree","-r","--name-only","HEAD").split("\n") if PF.search(f) and f.count("/")<=5 and not re.search(r"(?i)node_modules|vendor|third|external|releases?/|news/",f)][:40]:
                for q in re.split(r"\n\s*\n",show("HEAD",f)):
                    q=" ".join(q.split())
                    if re.search(r"\bAI\b|LLM|[Ll]anguage [Mm]odel|[Gg]enerative",q) and BANQ.search(q): pol.append((f,q[:400]))
            since=min([x for f in {f for f,_ in pol} for x in git(d,"log","--format=%cI",r"-G\bAI\b|LLM|[Ll]anguage [Mm]odel","--",f,t=120).split("\n") if x],default="")[:10]
            since=fixed or since
            res=dict(repo=r,status="ok",policy=pol[:6],since=since,docs=[],added=None)
            if not since: return res
            t0=max(since,"2025-10-01"); k0=key(r)[:10]; C=[c for c in commits(d,"AM",f"--since={t0}T00:00:00Z","--","*.md","*.smd") if len(c[3])<=12]; res["credits"]={}; 
            for c in C: res["credits"][c[2]]=res["credits"].get(c[2],0)+1
            A={c[0] for c in commits(d,"A",f"--since={t0}T00:00:00Z","--","*.md","*.smd")}; L=[]; par=[]
            for sha,date,cr,fs in sorted(C,key=lambda c:key(c[0])):
                if cr!="none": continue
                fs=[f for f in fs if not SKIP.search(f.replace('en-US/','')) and (r.startswith("ziglang/") and "en-US" in f or not re.search(r"(?i)release|news",f))]
                if sum(len(w.split()) for w in par)<1500 and len(L)+len(par)<150:
                    for f in fs[:3]:
                        cur=[l[1:] for l in git(d,"show","--format=","-U0",sha,"--",f).split("\n") if l.startswith("+") and not l.startswith("+++")]
                        if len(" ".join(cur).split())>=25: par.append("\n".join(cur))
            for sha,date,cr,fs in commits(d,"A",f"--since={t0}T00:00:00Z","--","*.md","*.smd"):
                if cr=="none" and len(fs)<=5: L+=[(sha,f,date) for f in fs if not SKIP.search(f.replace('en-US/',''))]
            for sha,f,date in sorted(L,key=lambda x:key(r+x[1]))[:15]:
                b=show(sha,f)
                if len(b)<200000 and good(b): n=f"{k0}-{len(res['docs'])}"; open(f"{out}/{n}.md","w").write(b); res["docs"].append(dict(name=n,path=f,date=date[:10]))
                if len(res["docs"])==6: break
            if par: open(f"{out}/{k0}-add.md","w").write("\n\n".join(par)+"\n"); res["added"]=dict(name=f"{k0}-add",blocks=len(par))
            return res
    except Exception as e: return dict(repo=r,status=repr(e)[:120])
with ThreadPoolExecutor(int(jobs)) as ex, open(out.rstrip("/")+".jsonl","w") as fh:
    for x in ex.map(one,[l.strip() for l in open(lst) if l.strip()]): fh.write(json.dumps(x)+"\n"); fh.flush()
