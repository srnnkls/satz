# usage: collect.py <ai|human> <repo list> <out dir> <jobs> <seconds>. One bare, blobless clone per repo, removed after use.
import subprocess as sp,sys,re,os,json,hashlib,tempfile,time
from concurrent.futures import ThreadPoolExecutor
mode,lst,out,jobs,cap=sys.argv[1:]; T0=time.time(); os.makedirs(out,exist_ok=True)
ENV=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_LFS_SKIP_SMUDGE="1")
SKIP=re.compile(r"(?i)(^|/)(claude|agents?|gemini|skill|copilot-instructions|changelog|changes|history|license|licence|code_of_conduct|security|contributors|authors|notice|todo|memory|issue_template|pull_request_template|brief|handoff|hand-off|prompt|progress|status|session|worklog|journal|contract)[^/]*\.md$|(^|/)(node_modules|vendor|third[-_]?party|external|\.claude|\.cursor|\.github|\.agents?|skills?|agents?|prompts?|commands|plans?|templates?|briefs?|handoffs?|sessions?|changes|archive|fixtures?|testdata|tests?|__tests__|evals?|blog|posts|content/posts|i18n|locales?|translations?|[a-z]{2}-[A-Z]{2}|zh|ja|ko|es|fr|de|pt|ru|cn)/|[._-](zh|cn|ja|ko|es|fr|de|pt|ru|it|tr|vi)([-_][a-z]+)?\.md$")
W=re.compile(r"[A-Za-z][A-Za-z'’-]*"); key=lambda s:hashlib.sha1(("7"+s).encode()).hexdigest()
def words(b):
    t=re.sub(r"(?s)\A---\n.*?\n---\n","",b); t=re.sub(r"(?s)```.*?(?:```|$)"," ",t); t=re.sub(r"`[^`\n]*`"," ",t); t=re.sub(r"(?m)^\s*\|.*$"," ",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"https?://\S+|<[^>]+>"," ",t)
    return W.findall(t.lower())
def good(b):
    w=words(b); return len(w)>=330 and sum(x in("the","a","to","is","and","of","in") for x in w)/len(w)>=.08
def git(d,*a,t=60): return sp.run(["git","--git-dir",d,*a],env=ENV,capture_output=True,timeout=t).stdout.decode("utf-8","replace")
def ai(d):
    log=git(d,"log","--no-merges","-M100%","--diff-filter=A","--name-only","--since=2026-02-01","--format=%x01%H%x02%cI%x02%an%x02%B%x03","--","*.md",t=90); c=[]
    for e in log.split("\x01")[1:]:
        h,rest=e.split("\x03",1); sha,date,an,msg=h.split("\x02",3); fs=[f for f in rest.strip().split("\n") if f]
        who=re.findall(r"(?im)^\s*co-authored-by: *(.+)$",msg); cl=[re.search(r"(?i)claude[ -](opus|sonnet|haiku|fable)[ -](\d(?:[.-]\d)?)(?!\d)",x) for x in who if "claude" in x.lower()]
        m={(x[1].lower(),x[2].replace("-",".")) for x in cl if x}
        if len(m)!=1 or None in cl or len(fs)>5: continue
        k,v=m.pop()
        if k!="opus" or any(re.search(r"(?i)copilot|cursor|codex|gemini|devin",x) for x in who): continue
        c+=[(sha,f,v,date) for f in fs if not SKIP.search(f)]
    return c
def human(d):
    sha=git(d,"rev-list","-1","--before=2022-11-30T00:00:00Z","HEAD").strip()
    if not sha: return []
    return [(sha,f,"human","2022-11-30") for f in git(d,"ls-tree","-r","--name-only","-z",sha).split("\0") if f.endswith(".md") and not SKIP.search(f)]
def one(r):
    if time.time()-T0>float(cap): return dict(repo=r,status="not tried")
    try:
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            d=os.path.abspath(tmp)+"/r"; t=time.time()
            p=sp.run(["git","clone","-q","--bare","--filter=blob:none","--single-branch",f"https://github.com/{r}",d],env=ENV,capture_output=True,timeout=100)
            if p.returncode: return dict(repo=r,status="clone failed",why=p.stderr.decode()[-150:])
            c=(ai if mode=="ai" else human)(d); n=len(c); got=[]
            if mode=="ai": c=[x for x in c if float(x[2])>=5]
            c.sort(key=lambda x:key(r+x[1]))
            for sha,f,v,date in c[:12]:
                b=git(d,"cat-file","blob",f"{sha}:{f}").replace("\r\n","\n")
                if len(b)<200000 and good(b):
                    name=f"{key(r)[:10]}-{len(got)}"; open(f"{out}/{name}.md","w",encoding="utf-8").write(b); got.append(dict(name=name,path=f,version=v,date=date,sha=sha,words=len(words(b))))
                if len(got)==3: break
            return dict(repo=r,status="ok",candidates=n,docs=got,seconds=round(time.time()-t,1))
    except sp.TimeoutExpired: return dict(repo=r,status="timeout")
    except Exception as e: return dict(repo=r,status="error",why=repr(e)[:150])
with ThreadPoolExecutor(int(jobs)) as ex, open(out.rstrip("/")+".jsonl","a") as fh:
    for x in ex.map(one,[l.strip() for l in open(lst) if l.strip()]): fh.write(json.dumps(x)+"\n"); fh.flush()
