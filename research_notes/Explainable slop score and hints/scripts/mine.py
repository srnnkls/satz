# commits by people whose message says the prose was cleaned up: commit lists only, no files yet
import json,subprocess,os,re,sys,shutil,tempfile
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/m/"; L=json.load(open(S+"repos.json")); O=S+"commits/"; os.makedirs(O,exist_ok=True); G=S+"git/"; os.makedirs(G,exist_ok=True)
PAT=re.compile(r"slop|de-?ai\b|humaniz|tighten|trim (?:the )?(?:doc|readme|prose|word|verb)|reword|rephras|wordy|wordiness|verbos|concise|plain(?:er)? (?:english|language|words)|readab|clearer|clarity|simplif\w* (?:the )?(?:doc|readme|word|prose|text|lang)|less (?:ai|llm)|copy-?edit|(?:doc|readme)\w* (?:cleanup|clean up|rewrite|polish|edit|prose|wording)|(?:rewrite|clean up|cleanup|polish|shorten|condense) (?:the )?(?:doc|readme|prose|word|intro|copy)|fluff|em.?dash",re.I)
E=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_CONFIG_NOSYSTEM="1",GIT_LFS_SKIP_SMUDGE="1")
def one(r):
    f=O+r.replace("/","+")+".json"
    if os.path.exists(f): return 0
    d=G+r.replace("/","+")
    try:
        p=subprocess.run(["git","-c","core.hooksPath=/dev/null","clone","-q","--bare","--filter=tree:0","--single-branch",f"https://github.com/{r}",d],env=E,capture_output=True,text=True,timeout=60)
        if p.returncode: json.dump([],open(f,"w")); return -1
        o=subprocess.run(["git","-C",d,"log","--no-merges","--since=2025-01-01","--format=%H%x1f%an%x1f%B%x1e","-n","6000"],env=E,capture_output=True,text=True,errors="replace",timeout=60).stdout
        C=[dict(h=h.strip(),msg=m.strip()[:1500],ai=bool(re.search(r"co-authored-by:.*(?:claude|copilot|cursor|codex|gemini|devin|aider)|generated with|noreply@anthropic|claude code",m,re.I) or re.search(r"\[bot\]|claude|copilot|codex|cursor|devin",a,re.I))) for h,a,m in (x.split("\x1f") for x in o.split("\x1e") if x.count("\x1f")==2)]
        C=[c for c in C if PAT.search(c["msg"].split("\n")[0]) ]; json.dump(C,open(f,"w"))
        if not C: shutil.rmtree(d,ignore_errors=True)
        return len(C)
    except Exception as e: json.dump([],open(f,"w")); return -1
with ThreadPoolExecutor(12) as e: N=list(e.map(one,L))
print(len(N),"failed",sum(n<0 for n in N),"commits",sum(n for n in N if n>0))
