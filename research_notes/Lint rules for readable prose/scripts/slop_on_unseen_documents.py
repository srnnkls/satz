# the slop rule on documents that never trained the score
import json,os,re,subprocess,collections
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; D=S+"q/fresh/"
tr={d["name"] for d in json.load(open(S+"v2/meta_train.json"))}; tr_r={d["repo"] for d in json.load(open(S+"v2/meta_train.json"))}
G=collections.defaultdict(list); seen=collections.Counter()
for d in json.load(open(S+"v2/meta_test.json")):
    if d["kind"]!="doc" or d["name"] in tr or d["repo"] in tr_r: continue
    g="human, before 2022" if d["credit"]=="none" and d["period"] in("-2014","2015-18","2019-22") else "Opus/Fable 5.x" if d["period"]=="2025-26" and re.match("claude:(opus|fable) 5",d["credit"]) else "Opus 4.x" if d["period"]=="2025-26" and d["credit"].startswith("claude:opus 4") else None
    p=S+"wild/"+d["name"].replace("+","/")+".md"
    if g and os.path.exists(p) and seen[g,d["repo"]]<3: seen[g,d["repo"]]+=1; G[g].append(open(p,errors="replace").read())
import sys
for g,T in G.items():
    k=re.sub(r"\W+","",g); os.makedirs(D+k,exist_ok=True); [open(f"{D}{k}/{i}.md","w").write(t) for i,t in enumerate(T)]
    n=0; w=json.loads(subprocess.run([B,"query","--json","--path",D+k,"(file :prosewords (>= 100) @w) @f"],capture_output=True,text=True).stdout); n=len(w); o=[]
    for rule in("ai-wording","slop"):
        c=S+f"q/fresh_{rule}/"; os.makedirs(c+".git",exist_ok=True); open(c+"satz.toml","w").write(f'[lint]\nenable = ["{rule}"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
        L=json.loads(subprocess.run([B,"lint","--format","json",D+k],cwd=c,capture_output=True,text=True).stdout or "[]"); o.append(sum(x["rule"]==rule for x in L))
    print(f"{g:20s} files of 100+ words {n:4d}  ai-wording {o[0]:4d} ({100*o[0]/n:.1f}%)  slop {o[1]:4d} ({100*o[1]/n:.1f}%)")
