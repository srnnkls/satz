# Version rates in attributed PR bodies, 95% bootstrap over AUTHORS, plus top-author share.
import json,sys,glob,collections,re,random
from multiprocessing import Pool
v=r"claude[ -]+(opus|sonnet|haiku|fable|mythos)[ -]*([0-9](?:[.-][0-9]{1,2})?)(?![0-9])"
att=re.compile(r"(?:co-?authored[- ]by|generated (?:with|by|using)|written (?:with|by)|authored (?:with|by)|assisted[- ]by|🤖|drafted (?:with|by)|created (?:with|by))[^\n]{0,80}?"+v,re.I)
def prose(b):
    b=re.sub(r"```.*?(```|$)"," ",b,flags=re.S); b=re.sub(r"<!--.*?-->"," ",b,flags=re.S)
    return "\n".join(l for l in b.split("\n") if not re.search(r"co-?authored|generated with|^\s*\|",l,re.I))
def one(f):
    out=[]
    for l in open(f,encoding="utf-8"):
        if "laude" not in l: continue
        x=json.loads(l); b=x.get("body") or ""
        ms=set((a.lower(),z.replace("-",".")) for a,z in att.findall(b))
        if len(ms)!=1: continue
        k=next(iter(ms))
        if k[0]!="opus": continue
        p=prose(b); w=len(p.split())
        if w<50: continue
        out.append((k[1],x["author"],hash(p),p.count("—"),len(re.findall(r"\brather than\b",p,re.I)),w))
    return out
if __name__=="__main__":
    fs=sorted(glob.glob(sys.argv[1]+"/*.jsonl"))
    with Pool(4) as p: rows=[r for o in p.imap_unordered(one,fs,16) for r in o]
    D=collections.defaultdict(lambda:collections.defaultdict(list))
    for k,a,h,e,r,w in rows: D[k][a].append((e,r,w))
    random.seed(1)
    print("opus | docs authors top-author-doc-share | em/1k [author CI] median-author | rather-than/1k [author CI] share of authors using it")
    for k in sorted(D):
        A=[tuple(sum(c) for c in zip(*d)) for d in D[k].values()]; n=sum(len(d) for d in D[k].values())
        W=sum(a[2] for a in A); res=[]
        for i in (0,1):
            s=sorted(1000*sum(x[i] for x in c)/sum(x[2] for x in c) for c in (random.choices(A,k=len(A)) for _ in range(1000)))
            res.append((round(1000*sum(a[i] for a in A)/W,2),round(s[25],2),round(s[974],2)))
        med=sorted(1000*a[0]/a[2] for a in A)[len(A)//2]
        print(k,"|",n,len(A),round(max(len(d) for d in D[k].values())/n,2),"|",res[0],round(med,2),"|",res[1],round(sum(a[1]>0 for a in A)/len(A),2))
