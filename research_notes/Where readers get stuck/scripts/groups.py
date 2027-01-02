# the labelled cases, and comments about something else as a comparison
import pickle,random,collections,re
C=pickle.load(open("cases.pkl","rb")); by={c["id"]:c for c in C}; K=[]; lost=0
for w in("late","main"):
    o=pickle.load(open(f"order_{w}.pkl","rb"))
    for l in open(f"lab_{w}.txt"):
        k,*r=l.split(" ",2) if l[0] in "TR" else (l[0],l[2:]); 
        for i,p in ([(int(r[0]),r[1].strip())] if k in "TR" else [(int(x),None) for x in r[0].split()]):
            c=by.get(o[i])
            if c is None: lost+=1; continue
            c=dict(c,kind=k,phrase=p); 
            if p:
                f=[u for u in c["U"] if u["target"] and p.lower().rstrip("s") in re.sub(r"[`*_]","",u["text"]).lower()]; c["found"]=bool(f)
                if f:
                    for u in c["U"]: u["exact"]=u in f
            K.append(c)
ids={c["id"] for c in K}; random.seed(5); O=collections.defaultdict(list)
for c in C:
    if not c["hit"] and c["id"] not in ids and len(c["say"])>=15 and not re.search(r"(?i)unclear|confus|understand|what (?:is|does|do)|mean|vague|ambig|clar|explain|defin",c["say"]): O[c["late"]].append(c)
N=sum(not c["late"] for c in K),sum(c["late"] for c in K); X=random.sample(O[False],min(len(O[False]),3*N[0]))+random.sample(O[True],min(len(O[True]),3*N[1]))
for c in X: c.update(kind="other",phrase=None)
pickle.dump(K+X,open("kept.pkl","wb")); print("lost",lost,collections.Counter((c["kind"],c["late"]) for c in K+X),"phrase found in the line:",sum(bool(c.get("found")) for c in K),"of",sum(c["phrase"] is not None for c in K),"| repos",len({c["repo"] for c in K}))
for c in K:
    if c["phrase"] and not c["found"]: print("  not found:",c["phrase"],"|"," ".join(u["text"] for u in c["U"] if u["target"])[:130])
