import json,re,os,collections,numpy as np
from math import sqrt
def wil(k,n):
    p=k/n; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return f"{k}/{n} = {100*p:.1f}% ({100*(c-h):.0f}-{100*(c+h):.0f})"
def kind(p):
    b=os.path.basename(p).lower()
    return "README" if b.startswith("readme") else "contributing" if b.startswith("contrib") else "docs folder" if re.search(r"(?i)(^|/)(docs?|documentation|guides?|adrs?|rfcs?|design)/",p) else "other"
D={}
for g in("ai","human"):
    S={os.path.basename(d["path"])[:-3]:d["values"]["@score"] for d in json.load(open(f"score-{g}.json"))}; rows=[]
    F=collections.defaultdict(set)
    for d in json.load(open(f"rules-{g}.json")): F[os.path.basename(d["path"])[:-3]].add(d["rule"])
    for l in open(f"wild-{g}.jsonl"):
        r=json.loads(l)
        ds=[dict(x,repo=r["repo"],score=S[x["name"]],rules=F[x["name"]]) for x in r.get("docs",[]) if x["name"] in S]
        if ds: rows.append(ds)
    D[g]=rows; first=[x[0] for x in rows]; s=np.array([x["score"] for x in first])
    print(f"\n{g}: repos {len(rows)}, median words {np.median([x['words'] for x in first]):.0f}, score median {np.median(s):.0f}, quartiles {np.percentile(s,[5,25,75,95,99]).round()}")
    for T in(0,10,20,30,45): print("  above",T,wil(int((s>T).sum()),len(s)))
    al=np.array([x["score"] for r in rows for x in r]); print("  all documents above 20",wil(int((al>20).sum()),len(al)))
    for f,n in((lambda x:x["version"],"version"),(lambda x:kind(x["path"]),"kind"),(lambda x:"300-500" if x["words"]<500 else "500-1000" if x["words"]<1000 else "1000+","words")):
        h=collections.defaultdict(list); [h[f(x)].append(x["score"]>20) for x in first]; print("  ",n,{k:wil(sum(v),len(v)) for k,v in sorted(h.items())})
    c=collections.Counter(q for x in first for q in x["rules"]); print("   older rules:",", ".join(f"{k} {100*v/len(first):.0f}%" for k,v in c.most_common(14)))
    dens=[any(not q.startswith("x") for q in x["rules"]) for x in first]; print("   any older rule",wil(sum(dens),len(dens)))
a=np.array([x[0]["score"] for x in D["ai"]]); h=np.array([x[0]["score"] for x in D["human"]]); print("\nAUC",round(float(np.mean([(x>h).mean()+(x==h).mean()/2 for x in a])),3)); T=np.quantile(h,.99); print("at the human 99th percentile",T.round(1),wil(int((a>T).sum()),len(a)))
json.dump({g:[[{k:(sorted(v) if isinstance(v,set) else v) for k,v in x.items()} for x in r] for r in D[g]] for g in D},open("scored.json","w"))
print("\nhuman files above 20:"); [print("  ",x[0]["repo"],x[0]["path"],round(x[0]["score"]),x[0]["words"]) for x in D["human"] if x[0]["score"]>20]
print("AI files at or below 20:"); [print("  ",x[0]["repo"],x[0]["path"],round(x[0]["score"]),x[0]["version"]) for x in sorted(D["ai"],key=lambda r:r[0]["score"])[:14]]
