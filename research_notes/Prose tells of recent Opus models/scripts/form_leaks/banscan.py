# usage: banscan.py <list> <out.jsonl> <jobs> <seconds>: one-commit clone without file contents, reads only policy files
import subprocess as sp,sys,re,os,json,tempfile,time
from concurrent.futures import ThreadPoolExecutor,as_completed
lst,out,jobs,cap=sys.argv[1:]; T0=time.time(); ENV=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_LFS_SKIP_SMUDGE="1",GIT_CONFIG_COUNT="1",GIT_CONFIG_KEY_0="gc.auto",GIT_CONFIG_VALUE_0="0")
PF=re.compile(r"(?i)(^|/)(contributing|contribute|ai[-_ ]?(policy|usage|contributions?|guidelines?)|ai|llm[-_ ]?(policy|policies)?|ai[-_ ]generated[^/]*|code[-_]of[-_]conduct|no[-_]?ai)\.(md|rst|txt|adoc|mdx)$")
TERM=r"(\bA\.?I\.?\b|\bLLMs?\b|[Ll]arge [Ll]anguage [Mm]odels?|[Gg]enerative|[Aa]rtificial [Ii]ntelligence|ChatGPT|Copilot)"
NEG=re.compile(r"(?i)not (be )?(accept|allow|permit|welcome|use)|\bno\b|prohibit|forbid|\bban(ned|s)?\b|reject|do not|don't|must not|will be closed|refrain|strictly|never|disallow")
def git(d,*a,t=40): return sp.run(["git","--git-dir",d,*a],env=ENV,capture_output=True,timeout=t).stdout.decode("utf-8","replace")
def one(r):
    if time.time()-T0>float(cap): return None
    try:
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            d=os.path.abspath(tmp)+"/r"; p=sp.run(["git","clone","-q","--bare","--depth","1","--filter=blob:none","--single-branch",f"https://github.com/{r}",d],env=ENV,capture_output=True,timeout=40)
            if p.returncode: return dict(repo=r,status="clone failed")
            fs=git(d,"ls-tree","-r","--name-only","HEAD").split("\n"); md=sum(f.endswith(".md") for f in fs); fs=sorted((f for f in fs if PF.search(f) and f.count("/")<=3 and not re.search(r"(?i)node_modules|vendor|third",f)),key=lambda f:f.count("/"))[:5]; hits=[]
            for f in fs:
                t=git(d,"cat-file","blob","HEAD:"+f)
                for q in re.split(r"\n\s*\n|\n(?=\s*[-*#])",t):
                    q=" ".join(q.split())
                    if re.search(TERM,q) and NEG.search(q): hits.append([f,q[:420]])
            return dict(repo=r,status="ok",md=md,hits=hits[:5])
    except Exception as e: return dict(repo=r,status=type(e).__name__)
with ThreadPoolExecutor(int(jobs)) as ex, open(out,"a") as fh:
    for f in as_completed([ex.submit(one,l.strip()) for l in open(lst) if l.strip()]):
        x=f.result()
        if x: fh.write(json.dumps(x)+"\n"); fh.flush()
