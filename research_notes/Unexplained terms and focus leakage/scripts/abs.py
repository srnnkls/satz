# are texts longer and more abstract? length, abstract head nouns, coined terms nobody explains, paragraphs that name nothing concrete
import json,os,re,hashlib,collections,numpy as np
M=json.load(open("meta.json")); V={"human":["human"],"4.5-4.7":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-sonnet-4.6"],"o4.8":["claude-opus-4.8"],"c5":["claude-opus-5","claude-fable-5","claude-sonnet-5"],"f5.1":["claude-fable-5.1"],"c5.5":["claude-opus-5.5","claude-opus-5.6","claude-sonnet-5.5","claude-fable-5.2"],"gemini":["gemini"],"codex":["codex"]}
HD="gate|lane|seam|surface|ledger|contract|envelope|boundary|posture|story|shape|plane|rail|spine|path|layer|bridge|sweep|verdict|witness|receipt|floor|ceiling|budget|window|guard|guardrail|fence|anchor|channel|axis|slice|bucket|tier|rung|ladder|loop|arc|pass|probe|oracle|harness|substrate|primitive|invariant|discipline|regime|tail|edge|lens|map|trail|handle|hook|scaffold|spine|backbone|kernel|core|pipeline|hop|leg|arm|side|half|twin|mirror|shadow|echo|ghost|drift|gap|hole|trap|cliff|wall|knob|lever|dial|mechanism|machinery|semantics|affordance|concern|story|stance|rule|policy|model|view|state|mode|phase|stage|wave|track|stream|zone|scope|domain|class|family|kind".split("|"); HD=sorted(set(HD),key=len,reverse=True)
H=r"(?:"+"|".join(HD)+")"
CO=re.compile(rf"\bthe ((?:[a-z]+(?:-[a-z]+)*) {H})\b"); AB=re.compile(rf"\b{H}s?\b")
def clean(t): t=re.sub(r"(?s)\A---\n.*?\n---\n","",t); t=re.sub(r"(?s)(```|~~~).*?(?:\1|$)","\n\n",t); return re.sub(r"(?m)^\s*\|.*$","",t)
T={v:[(f"{g}/{f[:-3]}",clean(open(f"docs/{g}/{f}",errors="replace").read())) for g in G for f in sorted(os.listdir("docs/"+g))] for v,G in V.items()}
plain=lambda t:re.sub(r"!?\[([^\]]*)\]\([^)]*\)",r"\1",re.sub(r"`[^`\n]*`"," CODE ",t)).replace("*","")
# terms people use: compounds found in two or more human documents
hc=collections.Counter(c for _,t in T["human"] for c in {m for m in CO.findall(plain(t).lower())}); ST=set("same other first last second next whole only new old current following previous entire main single right left given actual original final full other one two three top bottom front back outer inner upper lower default normal".split())
for v,D in T.items():
    L=[];A=[];C=[];U=[];N=[];P=[]
    for k,t in D:
        p=plain(t); low=p.lower(); w=len(re.findall(r"[a-z][a-z'-]*",low)); 
        if w<300: continue
        L.append(w); A.append(1000*len(AB.findall(low))/w); un=set()
        for m in CO.finditer(low):
            c=m[1]
            if c.split()[0] in ST or hc[c]>=2 or c.split()[0].endswith(("est",)): continue
            e=re.escape(c)
            if re.search(rf"\b(?:an?|called|named) (?:\w+ )?{e}\b|\b{e} (?:is|are|means|refers)\b|(?m:^#+.*{e})|\*\*[^*]*{e}[^*]*\*\*|code {e}",low[:10**6]): C.append(c); continue
            un.add(c)
        U.append(1000*len(un)/w); 
        for q in re.split(r"\n\s*\n",t):
            q0=plain(q); n=len(re.findall(r"[A-Za-z][a-z'-]*",q0))
            if n<30 or q.lstrip().startswith("#"): continue
            conc=bool(re.search(r"`|\d|https?:|\]\(|\"|“|(?i:for example|for instance|such as|e\.g\.)",q)) or bool(re.search(r"(?<![.!?:]\s)(?<!^)(?<!\n)\b[A-Z][a-zA-Z]{2,}",q0)); P.append(not conc)
    print(f"{v:8s} n={len(L):4d} words median {np.median(L):5.0f} | abstract heads/1,000 {np.median(A):4.1f} | unexplained 'the X {{head}}' per 1,000 mean {np.mean(U):.2f}, docs with 3+ per 1,000: {100*np.mean(np.array(U)>=3):.0f}% | paragraphs of 30+ words naming nothing concrete {100*np.mean(P):.1f}%")
ex=collections.defaultdict(list)
import random; random.seed(2)
for v in("c5","c5.5","human"):
    for k,t in random.sample(T[v],60):
        low=plain(t).lower()
        for m in CO.finditer(low):
            if m[1].split()[0] not in ST and hc[m[1]]<2: ex[v].append(m[1])
    print(v,random.sample(ex[v],min(45,len(ex[v]))))
