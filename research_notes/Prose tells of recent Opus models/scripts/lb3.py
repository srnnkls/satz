import json,sys,glob,collections,re,random
sys.argv
fs=sorted(glob.glob(sys.argv[1]+"/*.jsonl"))
v=r"claude[ -]+(opus|sonnet|haiku|fable|mythos)[ -]*([0-9](?:[.-][0-9]{1,2})?)(?![0-9])"
att=re.compile(r"(?:co-?authored[- ]by|generated (?:with|by|using)|written (?:with|by)|authored (?:with|by)|assisted[- ]by|🤖|drafted (?:with|by)|created (?:with|by))[^\n]{0,80}?"+v,re.I)
def prose(b):
    b=re.sub(r"```.*?(```|$)"," ",b,flags=re.S); b=re.sub(r"<!--.*?-->"," ",b,flags=re.S)
    return "\n".join(l for l in b.split("\n") if not re.search(r"co-?authored|generated with|^\s*\|",l,re.I))
D=collections.defaultdict(list); base=[]
for f in fs:
    e=f[-16:-9]
    for l in open(f):
        if not l.strip(): continue
        x=json.loads(l); b=x.get("body") or ""; p=prose(b); w=len(p.split())
        if w<50: continue
        t=(p.count("—"),len(re.findall(r"\brather than\b",p,re.I)),w)
        ms=set((a.lower(),z.replace("-",".")) for a,z in att.findall(b))
        if len(ms)==1: D[" ".join(next(iter(ms)))].append(t)
        elif not re.search(r"claude|copilot|codex|cursor|devin|gemini|gpt|\bAI\b|coderabbit",b,re.I) and e.startswith("2025-0") and e<="2025-03": base.append(t)
random.seed(1)
D["no-AI-mention 2025 Q1"]=base
for k,d in sorted(D.items(),key=lambda t:-len(t[1])):
    if len(d)<25: continue
    W=sum(x[2] for x in d); r=[1000*sum(x[i] for x in d)/W for i in(0,1)]
    ci=[]
    for i in(0,1):
        s=[]
        for _ in range(400 if len(d)<5000 else 60):
            c=random.choices(d,k=len(d)); s.append(1000*sum(x[i] for x in c)/sum(x[2] for x in c))
        s.sort(); ci.append((round(s[int(.025*len(s))],2),round(s[int(.975*len(s))-1],2)))
    print(k,"docs",len(d),"words",W,"em/1k",round(r[0],2),ci[0],"rather than/1k",round(r[1],2),ci[1])
