import pickle,random,json,re
from units import words,plain
C=pickle.load(open("kept.pkl","rb")); random.seed(77)
def ok(c):
    U=[u for u in c["U"] if words(plain(u["text"]))>=4][-40:]; return 12<=len(U) and any(u["target"] for u in U) and sum(u["target"] for u in U)<=2 and len(c["U"][-1]["text"])<900
pool=[c for c in C if ok(c)]; rep=set(); K=[];O=[]
random.shuffle(pool)
for c in pool:
    if c["repo"] in rep: continue
    if c["kind"] in "TS" and len(K)<60 and (c["kind"]=="S" or c.get("found")): K.append(c); rep.add(c["repo"])
    elif c["kind"]=="other" and len(O)<60: O.append(c); rep.add(c["repo"])
A=K+O; random.shuffle(A); key={}
for b in range(6):
    o=[]
    for j,c in enumerate(A[b*20:b*20+20]):
        n=f"{b+1}-{j+1}"; U=[u for u in c["U"] if words(plain(u["text"]))>=4][-40:]; key[n]=dict(id=c["id"],kind=c["kind"],n=len(U),target=[i+1 for i,u in enumerate(U) if (u.get("exact") if c.get("found") else u["target"])],phrase=c["phrase"])
        o.append(f"=== document {n} ===\n"+"\n".join(f"[{i+1}] {u['text']}" for i,u in enumerate(U)))
    open(f"rd/batch{b+1}.txt","w").write("\n\n".join(o)+"\n")
json.dump(key,open("readkey.json","w")); import collections,statistics; print(collections.Counter(k["kind"] for k in key.values()),"sentences per document: median",statistics.median(k["n"] for k in key.values()))
