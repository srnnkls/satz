# "Rather than" openers, table cells that repeat a word of their header, list items that repeat their bold label
import re,os,sys,collections,random
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups; from lib import NAMED,hsh
J=groups(); J["pair-human"]=S+"more/pairs/human"; J["pair-opus"]=S+"more/pairs/opus"
STOP=set("the a an of to in for and or is are be on with by as it this that from not no at if when you your can will its which what how all any one use used uses using".split())
def nb(w): w=w.lower(); w=w[:-3]+"y" if len(w)>4 and w.endswith("ies") else w[:-1] if len(w)>3 and w.endswith("s") and not w.endswith("ss") else w; return w[:-1] if len(w)>3 and w.endswith("e") else w
def cont(t): return [nb(w) for w in re.findall(r"[A-Za-z]{3,}",re.sub(r"`[^`]*`|\]\([^)]*\)"," ",t)) if w.lower() not in STOP]
def feats(t):
    o=collections.defaultdict(list); body=re.sub(r"(?ms)^\s*(```|~~~).*?^\s*\1","",t)
    o["rather-opener"]=[m[0] for m in re.finditer(r"(?:^|[.!?]\s+)Rather than\b[^.\n]*",body,re.M)]
    for tab in re.finditer(r"(?m)^\|(.+)\|[ \t]*\n\|[ :|-]+\|[ \t]*\n((?:\|.*\n?)+)",body):
        H=[cont(h) for h in tab[1].split("|")]; R=[r.strip().strip("|").split("|") for r in tab[2].strip().split("\n")]
        for i,h in enumerate(H):
            c=[r[i] for r in R if len(r)==len(H)]
            if len(h)==1 and len(c)>=3:
                k=sum(h[0] in cont(x) for x in c); o["columns"].append(1)
                if k>=.6*len(c): o["header-echo"].append(tab[1].split("|")[i].strip()+" :: "+" / ".join(x.strip()[:40] for x in c[:3]))
    for m in re.finditer(r"(?m)^\s*(?:[-*+]|\d+\.)\s+\*\*([^*\n]+)\*\*\s*[:.–—-]*\s*(\S.*)$",body):
        L,T=cont(m[1]),cont(re.split(r"(?<=[.!?])\s",m[2])[0]); o["labels"].append(1)
        if L and T and set(L)<=set(T[:len(L)+1]): o["label-echo"].append(m[0].strip()[:130])
        if len(L)>=1 and len(T)>=2 and len(set(T)-set(L))<=1 and set(L)&set(T): o["label-only"].append(m[0].strip()[:130])
    return o
def cls(g):
    if g in NAMED: return "praised"
    if g[:4]=="pair": return g
    if g[:2]=="p-": return None
    return "human" if "human" in g else "opus5" if "pus5" in g or "Fable" in g else "opus4"
N=collections.Counter(); D=collections.defaultdict(collections.Counter); T=collections.defaultdict(collections.Counter); X=collections.defaultdict(list); W=collections.Counter()
for g in J:
    c=cls(g)
    if not c: continue
    for a,_,fs in os.walk(J[g]):
        for f in fs:
            if not f.endswith(".md"): continue
            t=open(f"{a}/{f}",errors="replace").read(); n=len(t.split())
            if n<300: continue
            N[c]+=1; W[c]+=n; o=feats(t)
            for k,v in o.items():
                if v: D[c][k]+=1; T[c][k]+=len(v); X[c,k]+=v
for k in("rather-opener","header-echo","label-echo","label-only"):
    print(f"{k:14s}"+" ".join(f"{c}: docs {100*D[c][k]/N[c]:.1f}% per100k {1e5*T[c][k]/W[c]:.1f}"+(f" of labels {100*T[c][k]/max(T[c]['labels'],1):.1f}%" if k[:5]=="label" else f" of columns {100*T[c][k]/max(T[c]['columns'],1):.1f}%" if k=="header-echo" else "")+" |" for c in("praised","human","opus4","opus5","pair-human","pair-opus")))
random.seed(3)
for k in("header-echo","label-echo","label-only"):
    for c in("human","opus5"): print("==",k,c); [print("  ",x) for x in random.sample(X[c,k],min(7,len(X[c,k])))]
