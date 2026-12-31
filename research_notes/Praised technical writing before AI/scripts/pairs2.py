# documents reported by the new rules among 33 human/Opus pairs with the same brief
import json,subprocess,os,collections
W=os.environ["WORK"]; B=os.environ["SATZ"]; R="joined-semicolon bracketed-remark absolute-word bare-section split-heading single-step".split()
ids=sorted(set(os.listdir(W+"/more/pairs/human"))&set(os.listdir(W+"/more/pairs/opus"))); C={}
for g in("human","opus"):
    d=f"{W}/more/pairs/{g}"; r=subprocess.run([B,"lint","--format","json",*[f"{d}/{i}" for i in ids]],cwd=W+"/praise/real",capture_output=True,text=True)
    H=collections.defaultdict(set); [H[x["rule"]].add(os.path.basename(x["path"])) for x in json.loads(r.stdout)]; C[g]=H
    q=subprocess.run([B,"query","--json","--path",d,'(import std/clarity) (file :prosewords (>= 1)) @f (group @f (rate [(absolute)] @f @a) (rate [(semicoloned)] @f @s) (rate [(bracketed)] @f @b))'],capture_output=True,text=True); q=json.loads(q.stdout)
    print(g,"mean rate per 1,000 words",{n:round(sum(float(x.get(k) or 0) for x in q)/len(q),2) for n,k in(("absolute","a"),("semicolon","s"),("bracket","b"))})
print(len(ids),"pairs",{r:(len(C["human"][r]),len(C["opus"][r])) for r in R})
