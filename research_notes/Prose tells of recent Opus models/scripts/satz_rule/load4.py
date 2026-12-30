import json,glob,os,collections,pickle,re
G=collections.defaultdict(list)
for f in sorted(glob.glob("sent4/*.s.json")):
    b=os.path.basename(f)[:-7]; g=re.sub(r"_\d+$","",b); s=collections.defaultdict(list)
    for r in json.load(open(f)): s[r["p"]].append(r["t"])
    nf=next(p for p in(f"sent3/{b}.n.json",f"sent2/{b}.n.json",f"sent2/{b}_0.n.json") if os.path.exists(p))
    miss=set(s)-{r['p'] for r in json.load(open(nf))}; assert not miss or not print(b,list(miss)[:2]); G[g]+=[(r["p"],r["n"],s.get(r["p"],[])) for r in json.load(open(nf))]
old=pickle.load(open("sent.pkl","rb")); pickle.dump(dict(G),open("sent.pkl","wb"))
print({g:(len(old[g]),len(G[g]),sum(len(x[2]) for x in old[g]),sum(len(x[2]) for x in G[g])) for g in old})
