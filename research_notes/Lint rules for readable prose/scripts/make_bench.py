# the bench: groups of texts, half for writing rules (dev) and half for the final figures (test)
import json,os,random,glob,hashlib,re
S=os.environ["WORK"]+"/"; B=S+"q/bench/"; rng=random.Random(7); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)
def put(g,items,cap):
    items=[(k,t) for k,t in items if 100<=len(t.split())<=6000]; rng.shuffle(items); n={"dev":0,"test":0}
    for k,t in items:
        half="dev" if h("q"+k.split("|")[0])%2 else "test"
        if n[half]>=cap: continue
        d=f"{B}{half}/{g}"; os.makedirs(d,exist_ok=True); open(f"{d}/{n[half]}.md","w").write(t); n[half]+=1
    print(g,n)
read=lambda p:open(p,errors="replace").read()
put("docs-human",[(f,read(f)) for f in glob.glob(S+"rule/text/docs-human/*")],350)
meta=[d for f in("meta_test.json","meta_train.json") for d in json.load(open(S+"v2/"+f)) if d["kind"]=="doc"]; seen=set(); H=[];A=[];O=[]
for d in meta:
    p=S+"wild/"+d["name"].replace("+","/")+".md"
    if not os.path.exists(p): continue
    if d["credit"]=="none" and d["period"] in("-2014","2015-18","2019-22"): k=(d["repo"],"h")
    elif d["period"]=="2025-26" and re.match(r"claude:(opus 5|fable 5)",d["credit"]): k=(d["repo"],"a")
    elif d["period"]=="2025-26" and re.match(r"claude:opus 4",d["credit"]): k=(d["repo"],"o")
    else: continue
    if k in seen: continue
    seen.add(k); {"h":H,"a":A,"o":O}[k[1]].append((d["repo"],read(p)))
put("repo-human",H,350); put("repo-opus5",A,350); put("repo-opus4",O,350)
put("pr-human",[(f,read(f)) for f in glob.glob(S+"run/corpus/pr-human/*")],350)
put("pr-opus5",[(f,read(f)) for g in("pr-opus5","pr-opus5.5","pr-opus5.6") for f in glob.glob(S+f"run/corpus/{g}/*")],350)
for g,srcs in(("web-human",["c4_c4"]),("paper-human",["pile_PubMedCentral","arxiv_arxiv","pile_NIHExPorter"]),("wiki-human",["wiki_wiki"]),("readme-human",["github_github"])): put(g,[(f,read(f)) for s in srcs for d in sorted(glob.glob(S+f"h3/text/mine/{s}_*"))[:4] for f in glob.glob(d+"/*.md")],200)
L=json.load(open(S+"r_slop/gh/ce/Writing_Alignment/LAMP/LAMP-train-val-test.json")); fic=("Literary Fiction","Fantasy","fantasy")
for half in("pre","post"):
    for g,f in(("lamp",lambda x:x["type"] in fic),("lampnf",lambda x:x["type"] not in fic)):
        for i,x in enumerate(L):
            if f(x): d=f"{B}{'dev' if h('l'+x['instruction'])%2 else 'test'}/{g}-{half}"; os.makedirs(d,exist_ok=True); open(f"{d}/{i}.md","w").write(x[half+"edit"].strip()+"\n")
for half in("dev","test"): print(half,{g:len(os.listdir(B+half+"/"+g)) for g in sorted(os.listdir(B+half))})
