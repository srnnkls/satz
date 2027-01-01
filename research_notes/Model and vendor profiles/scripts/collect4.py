# usage: collect2.py - <repo list> <out dir> <jobs> <seconds>. One bare, blobless clone per repo, removed after use.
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

def vendor(msg,an):
    """gemini, codex (GPT), or None; None as well when a second tool is named"""
    who=" ".join(re.findall(r"(?im)^\s*(?:co-authored-by|assisted-by|generated-by): *(.+)$",msg))+" "+an+" "+" ".join(re.findall(r"(?i)(?:generated|created|written) (?:with|by|using)[^\n]{0,60}",msg))
    k=set(); 
    if re.search(r"(?i)gemini|\bjules\b|google-labs",who): k.add("gemini")
    if re.search(r"(?i)codex|openai|chatgpt|\bgpt\b|gpt-?\d",who): k.add("codex")
    if re.search(r"(?i)claude|anthropic|copilot|cursor|devin|aider|windsurf|\bamp\b|opencode|qwen|deepseek|\bglm|grok|antigravity|kiro",who): k.add("x")
    return (k.pop(),re.sub(r"\S+@\S+","",who).strip()[:120]) if len(k)==1 and "x" not in k else None
def one(r):
    if time.time()-T0>float(cap): return dict(repo=r,status="not tried")
    try:
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            d=os.path.abspath(tmp)+"/r"; k0=key(r)[:10]; res=dict(repo=r,status="ok",docs=[])
            p=sp.run(["git","clone","-q","--bare","--filter=blob:none","--single-branch","--shallow-since=2025-06-01",f"https://github.com/{r}",d],env=ENV,capture_output=True,timeout=60)
            if p.returncode: return dict(repo=r,status="clone failed",why=p.stderr.decode()[-150:])
            log=git(d,"log","--no-merges","-M100%","--diff-filter=A","--name-only","--format=%x01%H%x02%cI%x02%an%x02%B%x03","--since=2025-06-01","--","*.md",t=60); G={}
            for e in log.split("\x01")[1:]:
                if "\x03" not in e: continue
                h,rest=e.split("\x03",1); sha,date,an,msg=h.split("\x02",3); fs=[f for f in rest.strip().split("\n") if f]; v=vendor(msg,an)
                if not v or len(fs)>5: continue
                for f in fs:
                    if not SKIP.search(f): G.setdefault(v[0],[]).append((sha,f,date,v[1]))
            for c,L in G.items():
                L.sort(key=lambda x:key(r+x[1])); got=0
                for sha,f,date,who in L[:10]:
                    b=git(d,"cat-file","blob",f"{sha}:{f}").replace("\r\n","\n")
                    if len(b)<200000 and good(b): n=f"{c}-{k0}-{got}"; open(f"{out}/{n}.md","w",encoding="utf-8").write(b); res["docs"].append(dict(name=n,credit=c,who=who,path=f,date=date[:10],words=len(words(b)))); got+=1
                    if got>=2: break
            return res
    except sp.TimeoutExpired: return dict(repo=r,status="timeout")
    except Exception as e: return dict(repo=r,status="error",why=repr(e)[:150])
with ThreadPoolExecutor(int(jobs)) as ex, open(out.rstrip("/")+".jsonl","a") as fh:
    for x in ex.map(one,[l.strip() for l in open(lst) if l.strip()]): fh.write(json.dumps(x)+"\n"); fh.flush()
