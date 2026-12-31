import json,subprocess,os,random,collections; from concurrent.futures import ThreadPoolExecutor
import os; S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
F=[os.path.join(r,f) for r,_,fs in os.walk(S+"wild") for f in fs if f.endswith(".md")]; F=[f for f in F if os.path.getsize(f)<400000]; ch=[F[i::24] for i in range(24)]
def one(c): r=subprocess.run([B,"lint","--format","json",*c],cwd="std3",capture_output=True,text=True); return json.loads(r.stdout or "[]")
with ThreadPoolExecutor(4) as e: H=[x for y in e.map(one,ch) for x in y]
print(len(F),collections.Counter(x["rule"] for x in H),{r:len({x["path"] for x in H if x["rule"]==r}) for r in {x["rule"] for x in H}})
random.seed(5); random.shuffle(H)
for r in("stacked-callout","step-in-note","invented-domain"):
    print("==",r); seen=set()
    for x in H:
        if x["rule"]!=r or x["path"] in seen: continue
        seen.add(x["path"]); T=open(x["path"],errors="replace").read().split("\n"); a=x["line"]; k=(6,0) if r=="stacked-callout" else (0,3) if r=="step-in-note" else (0,1)
        L=T[max(0,a-1-k[0]):a+k[1]]; 
        if r=="invented-domain": import re; m=re.search(r"\S*(?i:my|your|foo|bar|acme|some)-?\w*\.(?:com|net|org|io|dev)\S*","\n".join(T[a-1:a+30])); print("  ",m and m.group(0)[:90])
        else: print("--","\n   ".join(l[:130] for l in L))
        if len(seen)>=(12 if r!="stacked-callout" else 6): break
