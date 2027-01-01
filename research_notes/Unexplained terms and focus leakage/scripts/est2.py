# established terms: "X head" used by two or more human projects or pull request authors before models wrote much of the text
import json,glob,re,collections,os,pickle; from multiprocessing import Pool
S=os.environ["WORK"]+"/"; H=sorted(set("arm axis bar boundary bridge bucket budget ceiling claim contract core discipline drift edge envelope fence flow floor frame gap gate guard guardrail half harness hook invariant knob lane layer ledger leg lens lever loop machinery mechanism mode oracle path pass plane policy posture primitive probe rail receipt route rung seam shape side slice spine stance story surface sweep tail tier trap trail verdict wall window witness".split()))
C=re.compile(r"\b(?:the|a|an|your|its|this|our|each|every|any|no|their|my|one|another) ((?:[a-z]+-)*[a-z]{2,}) ("+"|".join(H)+r")(s|es)?\b")
STOP=set("the a an this that these those its their our your my his her each every any no some all both one two three four five same other first last second next whole only new old current and or of in on at to for from with by as is are was were be if it we you they not but so than then when which who what how more most less own full main single right left per via into onto over under between through also just still already has have had do does did can will would should must may might there here".split())
def one(a):
    k,f=a; out=[]
    if k=="pr":
        for l in open(f,encoding="utf-8"):
            r=json.loads(l) if l.strip() else {}; b=r.get("body") or ""
            if b and "[bot]" not in (r.get("author") or "") and not re.search(r"(?i)claude|codex|copilot|chatgpt|openai|gemini|cursor|devin|aider",b): out.append((r.get("author") or r.get("repo") or f,{(m[1],m[2]) for m in C.finditer(b.lower()) if m[1] not in STOP}))
    else: b=open(f,errors="replace").read().lower(); out.append((k,{(m[1],m[2]) for m in C.finditer(b) if m[1] not in STOP}))
    return out
if __name__=="__main__":
    M=json.load(open("meta.json")); A=[("pr",f) for f in sorted(glob.glob(S+"repos/louisabraham_load-bearing/data/days/2025-0[1-3]-*.jsonl"))]+[("h-"+M["human/"+f[:-3]]["repo"],"docs/human/"+f) for f in os.listdir("docs/human")]+[("p-"+d,os.path.join(r,f)) for d in os.listdir(S+"praise/md") for r,_,F in os.walk(S+"praise/md/"+d) for f in F if f.endswith(".md")]
    W=collections.defaultdict(set)
    with Pool(4) as p:
        for o in p.imap_unordered(one,A,8):
            for who,T in o:
                for t in T: W[t].add(who)
    pickle.dump({k:len(v) for k,v in W.items()},open("est2.pkl","wb")); n=collections.Counter(); 
    for (x,h),v in W.items(): n[len(v)>=2]+=1; 
    print(len(A),dict(n)); B=collections.defaultdict(list); [B[h].append((len(v),x)) for (x,h),v in W.items() if len(v)>=2]; 
    for h in H: print(h,len(B[h])," ".join(x for _,x in sorted(B[h],reverse=True)[:14]))
