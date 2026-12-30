import json,sys,glob,collections,re
fs=sorted(glob.glob(sys.argv[1]+"/*.jsonl"))
v=r"claude[ -]+(opus|sonnet|haiku|fable|mythos)[ -]*([0-9](?:[.-][0-9]{1,2})?)(?![0-9])"
att=re.compile(r"(?:co-?authored[- ]by|generated (?:with|by|using)|written (?:with|by)|authored (?:with|by)|assisted[- ]by|🤖|drafted (?:with|by)|created (?:with|by))[^\n]{0,80}?"+v,re.I)
trail=re.compile(r"co-?authored[- ]by:[^\n]{0,20}?"+v,re.I)
def prose(b):
    b=re.sub(r"```.*?(```|$)"," ",b,flags=re.S); b=re.sub(r"<!--.*?-->"," ",b,flags=re.S)
    b="\n".join(l for l in b.split("\n") if not re.search(r"co-?authored|generated with|^\s*\|",l,re.I)); return len(b.split())
D=collections.defaultdict(lambda:[0,0,0,set(),set(),0]); ex=[]
for f in fs:
    for l in open(f):
        if not l.strip(): continue
        x=json.loads(l); b=x.get("body") or ""
        ms=set((a.lower(),w.replace("-",".")) for a,w in att.findall(b))
        if len(ms)!=1: continue
        k=next(iter(ms)); d=D[k]; w=prose(b); d[0]+=1; d[1]+=w; d[2]+=bool(trail.search(b)); d[3].add(x["repo"]); d[4].add(x["author"]); d[5]+= w>=150
        if k==("opus","5.5") and len(ex)<4: ex.append(b[-250:])
print("model | n | prose words | co-author trailer | repos | authors | >=150 prose words")
for k,d in sorted(D.items(),key=lambda t:-t[1][0])[:18]: print(*k,d[0],d[1],d[2],len(d[3]),len(d[4]),d[5])
for e in ex: print("---",e)
