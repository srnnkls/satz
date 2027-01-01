# every "det (w) X Y" of a document with: was X, Y, the pair met before; is the pair in use; how often it returns; how concrete X and Y are
import os; os.environ["OMP_NUM_THREADS"]="1"
import re,sys,pickle,csv; sys.path.insert(0,"vend"); import nmod as M
from multiprocessing import Pool
CO={r["Word"]:float(r["Conc.M"]) for r in csv.DictReader(open("conc/c.txt",encoding="utf8",errors="replace"),delimiter="\t")}
def conc(w):
    for v in(w,M.sing(w),re.sub(r"(ed|ing)$","",w),re.sub(r"(ed|ing)$","e",w)):
        if v in CO: return CO[v]
MASK=re.compile(r"(?ms)^ *(```|~~~).*?^ *\1|^\s*\|.*?$|\A---\n.*?^---$|^#+ .*?$|`[^`\n]*`|\]\([^)\s]*\)|https?://\S+")
Z="|".join(sorted(z for z in M.Z if re.match(r"[a-z]+$",z)))
RX=re.compile(r"(?<![\w-])(the|an?|its|our|your|each|every|this|these|those|no|any)\s+((?:[a-z][a-z-]+\s+){0,1}?)([a-z]+(?:-[a-z]+)*)\s+([a-z]{3,})(?=\s+(?:"+Z+r")\b|\s*[.,;:!?)]|\s*\n\s*\n|\s+[—–])",re.I)
WD=re.compile(r"[a-z]+(?:-[a-z]+)*")
def stem(w): return M.sing(w)
def one(a):
    g,f,s=a; raw=open(f,errors="replace").read().lower(); t=MASK.sub(lambda m:"\x00"*len(m[0]),raw); n=len(re.findall(r"\b\w+\b",t)); first={}; O=[]
    toks=[(m.start(),stem(m[0])) for m in re.finditer(r"[a-z]+",raw)]
    for p,w in toks: first.setdefault(w,p)
    nxt={}
    for (p,w),(q,v) in zip(toks,toks[1:]): nxt.setdefault((w,v),[]).append(p)
    for m in RX.finditer(t):
        d,w0,x,y=m[1],m[2].strip(),m[3],m[4]; xx=x.split("-")[-1]
        if not M.isn(y) or x in M.FN or x.endswith("ly") or xx in M.FN: continue
        px=m.start(3)+(len(x)-len(xx)); py=m.start(4); L=nxt.get((stem(xx),stem(y)),[]); ys=M.sing(y)
        use=M.p.get((x,y),0)+M.p.get((x,ys if ys!=y else y+"s"),0)
        O.append((d,w0,x,y,px,first.get(stem(xx),px)<px,first.get(stem(y),py)<py,sum(q<px for q in L),sum(q>px for q in L),use,conc(x),conc(ys),raw[max(0,m.start()-60):m.end()+40].replace("\n"," ")))
    return g,f,s,n,O
if __name__=="__main__":
    J=[(r[0],r[1],r[2]) for r in pickle.load(open("vend/apply.pkl","rb")) if r[3]>=300]
    with Pool(4) as p: R=p.map(one,J,chunksize=30)
    pickle.dump(R,open("vend/gen1.pkl","wb")); import collections
    c=collections.Counter(); w=collections.Counter(); k=collections.Counter()
    for g,f,s,n,O in R: c[g]+=len(O); w[g]+=n; k[g]+=1
    print({g:(k[g],c[g],round(1000*c[g]/w[g],1)) for g in c})
