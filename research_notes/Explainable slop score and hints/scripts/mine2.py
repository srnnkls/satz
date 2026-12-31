# the Markdown files a clean-up commit by a person changed, before and after
import json,glob,os,re,subprocess
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/m/"; E=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_CONFIG_NOSYSTEM="1")
D=re.compile(r"readme|\bdocs?\b|document|prose|wording|\bcopy\b|guide|\.md\b|slop|humaniz|em.?dash|verbos|wordy|concise|rephras|reword|plain|text|language|contributing|changelog",re.I); X=re.compile(r"^(?:feat|test|perf|build|ci|style|refactor)\b|slope|component|dialog|button|badge|variable|function|method|logging|hook|endpoint",re.I)
C=[(f.split("/")[-1][:-5],c) for f in glob.glob(S+"commits/*.json") for c in json.load(open(f)) if not c["ai"]]; C=[(r,c) for r,c in C if D.search(c["msg"].split("\n")[0]) and not X.search(c["msg"].split("\n")[0])]; print("candidates",len(C),"repos",len({r for r,_ in C}))
import collections,random; random.seed(3); by=collections.defaultdict(list); [by[r].append(c) for r,c in C]; T=[(r,c) for r,L in by.items() for c in random.sample(L,min(12,len(L)))]; print("after at most 12 per repo",len(T))
g=lambda r,*a:subprocess.run(["git","-c","core.hooksPath=/dev/null","-C",S+"git/"+r,*a],env=E,capture_output=True,text=True,errors="replace",timeout=60)
def one(z):
    r,c=z; o=[]
    try:
        n=[l.split("\t") for l in g(r,"diff-tree","-r","--no-commit-id","--name-status","--no-renames",c["h"]).stdout.split("\n") if l]
        md=[p for s,p in (x for x in n if len(x)==2) if s=="M" and re.search(r"\.(?:md|mdx|markdown)$",p,re.I) and not re.search(r"changelog|node_modules|vendor|license",p,re.I)]
        if not md or len(n)>12 or len(md)<len(n)/2: return o
        for p in md[:4]:
            a=g(r,"show",f"{c['h']}^:{p}").stdout; b=g(r,"show",f"{c['h']}:{p}").stdout
            if a and b and a!=b and len(a)<200000: o.append(dict(repo=r,h=c["h"],msg=c["msg"][:300],path=p,a=a,b=b))
    except Exception: pass
    return o
with ThreadPoolExecutor(12) as e: R=[x for o in e.map(one,T) for x in o]
json.dump(R,open(S+"docpairs_raw.json","w")); print("pairs",len(R),"repos",len({x['repo'] for x in R}))
