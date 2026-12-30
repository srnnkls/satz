# usage: collect.py - <repo list> <out dir> <jobs> <seconds>. One bare, blobless clone per repo, removed after use.
import subprocess as sp,sys,re,os,json,hashlib,tempfile,time
from concurrent.futures import ThreadPoolExecutor
mode,lst,out,jobs,cap=sys.argv[1:]; T0=time.time(); os.makedirs(out,exist_ok=True)
ENV=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_LFS_SKIP_SMUDGE="1",GIT_CONFIG_COUNT="2",GIT_CONFIG_KEY_0="gc.auto",GIT_CONFIG_VALUE_0="0",GIT_CONFIG_KEY_1="maintenance.auto",GIT_CONFIG_VALUE_1="false")
SKIP=re.compile(r"(?i)(^|/)(claude|agents?|gemini|skill|copilot-instructions|changelog|changes|history|license|licence|code_of_conduct|security|contributors|authors|notice|todo|memory|issue_template|pull_request_template|brief|handoff|hand-off|prompt|progress|status|session|worklog|journal|contract)[^/]*\.md$|(^|/)(node_modules|vendor|third[-_]?party|external|\.claude|\.cursor|\.github|\.agents?|skills?|agents?|prompts?|commands|plans?|templates?|briefs?|handoffs?|sessions?|changes|archive|fixtures?|testdata|tests?|__tests__|evals?|blog|posts|content/posts|i18n|locales?|translations?|[a-z]{2}-[A-Z]{2}|zh|ja|ko|es|fr|de|pt|ru|cn)/|[._-](zh|cn|ja|ko|es|fr|de|pt|ru|it|tr|vi)([-_][a-z]+)?\.md$")
W=re.compile(r"[A-Za-z][A-Za-z'’-]*"); key=lambda s:hashlib.sha1(("7"+s).encode()).hexdigest()
def words(b):
    t=re.sub(r"(?s)\A---\n.*?\n---\n","",b); t=re.sub(r"(?s)```.*?(?:```|$)"," ",t); t=re.sub(r"`[^`\n]*`"," ",t); t=re.sub(r"(?m)^\s*\|.*$"," ",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"https?://\S+|<[^>]+>"," ",t)
    return W.findall(t.lower())
def good(b):
    w=words(b); return len(w)>=330 and sum(x in("the","a","to","is","and","of","in") for x in w)/len(w)>=.08
def git(d,*a,t=60): return sp.run(["git","--git-dir",d,*a],env=ENV,capture_output=True,timeout=t).stdout.decode("utf-8","replace")

AI=re.compile(r"(?i)claude|anthropic|codex|openai|chatgpt|\bgpt\b|copilot|cursor|gemini|devin|\bjules\b|aider|windsurf|\bamp\b|sourcegraph|opencode|coderabbit|kiro|\bqwen|deepseek|\bglm\b|\bgrok\b|llm|\bai\b|[-_ ]ai@")
def credit(msg,an):
    """none, claude:<model> <version>, codex, copilot, gemini, cursor, or other when an AI tool is named in any other way"""
    who=re.findall(r"(?im)^\s*(?:co-authored-by|assisted-by|generated-by): *(.+)$",msg); hit=[x for x in who if AI.search(x)]
    if not hit: return "other" if AI.search(an) or re.search(r"(?i)generated (with|by)|claude|codex|copilot|chatgpt|\bllm\b|cursor",msg) else "none"
    k=set()
    for x in hit:
        m=re.search(r"(?i)claude[ -](opus|sonnet|haiku|fable)[ -](\d(?:[.-]\d)?)(?!\d)",x)
        k.add(f"claude:{m[1].lower()} {m[2].replace('-','.')}" if m else "codex" if re.search("(?i)codex|openai",x) else "copilot" if re.search("(?i)copilot",x) else "gemini" if re.search("(?i)gemini|jules",x) else "cursor" if re.search("(?i)cursor",x) else "other")
    return k.pop() if len(k)==1 else "other"
BAN=re.compile(r"(?i)[^.\n]*\b(AI|LLMs?|large language models?|generative|ChatGPT|Copilot)\b[^.\n]*[^.]{0,200}")
NEG=re.compile(r"(?i)not (be )?(accept|allow|permit|welcome)|prohibit|forbid|forbidden|\bban(ned)?\b|reject|do not (submit|use|contribute|send)|don't (submit|use|accept)|must not|will be closed|no (AI|LLM)|refrain|strictly")
def period(d): y=int(d[:4]); return "-2014" if y<2015 else "2015-18" if y<2019 else "2019-22" if d<"2022-11-30" else "2022-24" if y<2025 else "2025-26"
def commits(d,filt,*path):
    log=git(d,"log","--no-merges","-M100%",f"--diff-filter={filt}","--name-only","--format=%x01%H%x02%cI%x02%an%x02%B%x03",*path,t=90); c=[]
    for e in log.split("\x01")[1:]:
        if "\x03" not in e: continue
        h,rest=e.split("\x03",1); sha,date,an,msg=h.split("\x02",3); fs=[f for f in rest.strip().split("\n") if f]
        c.append((sha,date,credit(msg,an),fs))
    return c
def one(r):
    if time.time()-T0>float(cap): return dict(repo=r,status="not tried")
    try:
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            d=os.path.abspath(tmp)+"/r"; t=time.time(); k0=key(r)[:10]; res=dict(repo=r,status="ok",docs=[],pairs=[])
            p=sp.run(["git","clone","-q","--bare","--filter=blob:none","--single-branch",f"https://github.com/{r}",d],env=ENV,capture_output=True,timeout=100)
            if p.returncode: return dict(repo=r,status="clone failed",why=p.stderr.decode()[-150:])
            def save(b,**x): n=f"{k0}-{len(res['docs'])+2*len(res['pairs'])}"; open(f"{out}/{n}.md","w",encoding="utf-8").write(b); return dict(x,name=n,words=len(words(b)))
            show=lambda sha,f: git(d,"cat-file","blob",f"{sha}:{f}").replace("\r\n","\n")
            # policy on AI contributions
            top=[f for f in git(d,"ls-tree","-r","--name-only","HEAD").split("\n") if re.search(r"(?i)(^|/)(contributing|ai[-_ ]?(policy|usage|contributions?)|llm[-_ ]?policy|code[-_]of[-_]conduct|readme|contribute)[^/]*\.(md|rst|txt|adoc)$|(?i:contribut\w*|polic\w*)/[^/]*(ai|llm|intro|policy|index)[^/]*\.(md|rst)$",f) and f.count("/")<=3][:14]
            for f in sorted(top,key=lambda f:(f.count("/"),"readme" in f.lower())):
                if "readme" in f.lower(): continue
                m=[x[0].strip() for x in BAN.finditer(show("HEAD",f)) if NEG.search(x[0])]
                if m:
                    ph=re.split(r"[*`\[\]()_\n]",m[0]); ph=max(ph,key=len).strip()[:80]
                    dt=git(d,"log","--format=%cI",f"-S{ph}","--",f,t=60).strip().split("\n")[-1]; res["policy"]=dict(file=f,text=m[0][:400],since=dt[:10]); break
            # one added document per credit and period
            C=commits(d,"A","--since=2009-01-01","--","*.md"); G={}
            for sha,date,cr,fs in C:
                if len(fs)>5: continue
                for f in fs:
                    if not SKIP.search(f):
                        g=(cr,period(date)); G.setdefault(g,[]).append((sha,f,date))
                        if cr=="none" and "policy" in res and res["policy"]["since"] and date[:10]>=res["policy"]["since"]: G.setdefault(("none","after policy"),[]).append((sha,f,date))
            for (cr,pe),L in sorted(G.items()):
                L.sort(key=lambda x:key(r+x[1])); got=0
                for sha,f,date in L[:8]:
                    b=show(sha,f)
                    if len(b)<200000 and good(b): res["docs"].append(save(b,credit=cr,period=pe,path=f,date=date[:10])); got+=1
                    if got>=(4 if pe=="after policy" else 1): break
            # paragraphs Claude added to files that existed before ChatGPT
            old=git(d,"rev-list","-1","--before=2022-11-30T00:00:00Z","HEAD").strip()
            if old:
                have={f for f in git(d,"ls-tree","-r","--name-only","-z",old).split("\0") if f.endswith(".md") and not SKIP.search(f)}; E={}
                for sha,date,cr,fs in commits(d,"M","--since=2025-02-24","--","*.md"):
                    if cr.startswith("claude:") and len(fs)<=12:
                        for f in fs:
                            if f in have: E.setdefault(f,[]).append((sha,cr))
                for f in sorted(E,key=lambda f:-len(E[f]))[:6]:
                    before=show(old,f)
                    if len(before)>200000 or len(words(before))<100: continue
                    add=[]
                    for sha,cr in E[f][:12]:
                        cur=[]
                        for l in git(d,"show","--format=","-U0",sha,"--",f).split("\n"):
                            if l.startswith("+") and not l.startswith("+++"): cur.append(l[1:])
                            elif cur: add.append("\n".join(cur)); cur=[]
                        if cur: add.append("\n".join(cur))
                    new="\n\n".join(add)+"\n"
                    if len(words(new))>=100:
                        a=save(before,side="old"); res["pairs"].append(None); 
                        n=a["name"][:-len(a["name"].split("-")[1])]+a["name"].split("-")[1]+"n"; open(f"{out}/{n}.md","w",encoding="utf-8").write(new)
                        res["pairs"][-1]=dict(path=f,old=a["name"],new=n,credits=sorted({c for _,c in E[f][:12]}),words_old=a["words"],words_new=len(words(new)))
            res["seconds"]=round(time.time()-t,1); return res
    except sp.TimeoutExpired: return dict(repo=r,status="timeout")
    except Exception as e: return dict(repo=r,status="error",why=repr(e)[:150])
with ThreadPoolExecutor(int(jobs)) as ex, open(out.rstrip("/")+".jsonl","a") as fh:
    for x in ex.map(one,[l.strip() for l in open(lst) if l.strip()]): fh.write(json.dumps(x)+"\n"); fh.flush()
