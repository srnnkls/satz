import re,glob,os,collections,math,random,json
random.seed(7); import shutil; shutil.rmtree("pairs",ignore_errors=True)
def rst(t):
    L=t.expandtabs(4).split("\n"); o=[]; i=0; skip=None
    while i<len(L):
        l=L[i]; ind=len(l)-len(l.lstrip())
        if skip is not None:
            if l.strip()=="" or ind>skip: i+=1; continue
            skip=None
        if re.match(r"\s*\.\. ",l) or re.match(r"\s*\.\.$",l): skip=ind; i+=1; continue
        n=L[i+1] if i+1<len(L) else ""
        if l.strip() and ind==0 and re.match(r"^([=\-~^\"'#*+`.:])\1{2,}\s*$",n) and len(n.strip())>=len(l.strip())-1: o+=["## "+l.strip(),""]; i+=2; continue
        if re.match(r"^([=\-~^\"'#*+`.:])\1{2,}\s*$",l): i+=1; continue
        if re.match(r"^:[\w -]+:",l) or l.lstrip().startswith((">>>","$ ")): i+=1; continue
        if l.rstrip().endswith("::"): o.append(l.rstrip()[:-1]); skip=ind; i+=1; continue
        o.append(l); i+=1
    t="\n".join(o); t=re.sub(r"``([^`]+)``",r"`\1`",t); t=re.sub(r":[\w:+-]+:`~?([^`<]+?)\s*(?:<[^`>]*>)?`",r"\1",t); t=re.sub(r"`([^`<]+?)\s*<[^`>]*>`__?",r"\1",t); return re.sub(r"`([^`]+)`_",r"\1",t)
fence=lambda t:re.sub(r"```.*?(```|$)|<!--.*?-->"," ",t,flags=re.S)
def prose(t): return re.sub(r"`[^`]*`|https?://\S+"," "," ".join(l for l in fence(t).split("\n") if l.strip() and not re.match(r"\s*([#>|]|[-*+]\s|\d+[.)]\s)|^    ",l)))
D=[]
for f in glob.glob("../human/rfcs/**/*.md",recursive=True): int((re.match(r"\d+",os.path.basename(f)) or ["9999"])[0]) in range(1,3200) and D.append(("RFC for the Rust language",f,open(f,errors="replace").read()))
for f in glob.glob("../human/proposal/**/*.md",recursive=True): int((re.match(r"\d+",os.path.basename(f)) or ["0"])[0])<50000 and D.append(("design proposal for the Go language",f,open(f,errors="replace").read()))
for f in [x for x in glob.glob("../human/peps/**/pep-*",recursive=True) if os.path.isfile(x) and x.endswith((".rst",".txt"))]:
    t=open(f,errors="replace").read(); m=re.search(r"^Created:.*?(\d{4})",t,re.M); s=re.search(r"^Title: (.+)",t,re.M)
    if m and s and int(m[1])<2022: D.append(("Python Enhancement Proposal (PEP)",f,"# "+s[1]+"\n"+rst(t.split("\n\n",1)[-1])))
for f in glob.glob("sdist/*/*"):
    D.append((f"page of the {f.split('/')[1]} documentation",f,rst(open(f,errors="replace").read())))
W=[]; df=collections.Counter()
for k,f,t in D:
    p=prose(t); w=p.split(); h=[re.sub(r"[`*_\[\]]|\(#.*?\)","",x).strip() for x in re.findall(r"^#+ (.+)",fence(t),re.M)]; s=set(re.findall(r"[a-z][a-z-]{3,}",p.lower())); df.update(s); W.append((k,f,t,p,len(w),h))
print("pool",collections.Counter(w[0].split(" documentation")[0] for w in W).most_common(30))
ok=[w for w in W if 380<=w[4]<=950 and 3<=len(w[5])<=16 and not re.search(r"copyright|licen[cs]e|authors|index\.|README",w[1],re.I)]
print("usable",len(ok)); pick=[]
def take(c,n,per=99):
    x=[w for w in ok if c(w[0])]; random.shuffle(x); g=collections.Counter()
    for w in x:
        if n and g[w[0]]<per: pick.append(w); g[w[0]]+=1; n-=1
take(lambda k:"Rust" in k,8); take(lambda k:"Go " in k,6); take(lambda k:"PEP" in k,8); take(lambda k:"page of" in k,18,2)
N=len(W); os.makedirs("pairs/human",exist_ok=True); os.makedirs("pairs/opus",exist_ok=True); B=[]
for i,(k,f,t,p,n,h) in enumerate(pick):
    c=collections.Counter(re.findall(r"[a-z][a-z-]{3,}",p.lower())); kw=[w for w,_ in sorted(c.items(),key=lambda z:-z[1]*math.log(N/df[z[0]]))[:18]]; code=[x for x,_ in collections.Counter(re.findall(r"`([^`\n]{2,40})`",t)).most_common(10)]
    title=h[0] if "Rust" not in k else re.sub(r"^\d+-|\.md$","",os.path.basename(f)).replace("-"," ")
    open(f"pairs/human/{i:02d}.md","w").write(fence(t)); B.append(dict(id=f"{i:02d}",type=k,title=title,sections=[x for x in h if x!=title][:14],terms=kw,code=code,words=round(n/50)*50,src=f))
json.dump(B,open("briefs.json","w"),indent=1); print(len(B),"pairs, words",sum(b["words"] for b in B)); [print(b["id"],b["type"][:38],"|",b["title"][:60],"|",b["words"]) for b in B]
print(json.dumps(B[25],indent=0)[:900])
