# counts for a model of "X Y" against "X": how often each word stands alone after a determiner, how often with a noun after it, and which nouns name kinds
import sys,re,json,collections,pickle
DET="the|an?|this|that|your|its|each|every|any|no|my|their|our|one|another"
B=r"(?=[.,;:!?)]|$| (?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|if|when|because|before|after|while|until|and|or|to|in|on|at|with|by|from|for|of|that|which|as|into|than|not|i|you|we|it)\b)"
R1=re.compile(r"\b(?:"+DET+r") ([a-z][a-z-]+)(?: ([a-z][a-z-]+))?"+B); M=re.compile(r"\b(?:"+DET+r") ([a-z][a-z-]+) (?=[a-z])")
K=[("called",re.compile(r"\b([a-z][a-z-]+) (?:called|named) ([a-z][a-z_-]+)")),("such",re.compile(r"\b([a-z][a-z-]+), ?(?:such as|like) ([a-z][a-z_-]+)|\b([a-z][a-z-]+) such as ([a-z][a-z_-]+)")),("isa",re.compile(r"\b([a-z][a-z_-]+) is an? ([a-z][a-z-]+)"+B))]
h=collections.Counter(); p=collections.Counter(); m=collections.Counter(); u=collections.Counter(); k=collections.Counter(); n=0
def prune():
    for c in(p,k):
        if len(c)>3000000:
            for q in [q for q,v in c.items() if v<2]: del c[q]
for l in sys.stdin:
    try: d=json.loads(l)
    except Exception: continue
    t=" ".join(x if isinstance(x,str) else " ".join(x) for x in (d.get("texts") or d.get("set") or list(d.values())) if isinstance(x,(str,list))) if isinstance(d,dict) else " ".join(x for x in d if isinstance(x,str))
    t=t.lower(); n+=1
    for x,y in R1.findall(t):
        if y: p[x,y]+=1
        else: h[x]+=1
    m.update(M.findall(t))
    for a,b in K[0][1].findall(t): k["called",a,b]+=1
    for a,b,c,e in K[1][1].findall(t): k["such",a or c,b or e]+=1
    for a,b in K[2][1].findall(t): k["isa",b,a]+=1
    if n%4==0: u.update(re.findall(r"[a-z][a-z-]+",t))
    if n%50000==0: prune()
pickle.dump((n,h,p,m,u,k),open(sys.argv[1],"wb")); print(sys.argv[1],n,len(h),len(p),flush=True)
