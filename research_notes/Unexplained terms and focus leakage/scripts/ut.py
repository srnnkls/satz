# "the X Y" when the file has used neither "X Y" nor the noun Y before: which nouns set the models apart, by half of the repositories
import json,os,re,hashlib,collections,pickle,random,sys; from multiprocessing import Pool
S=os.environ["WORK"]+"/"; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"],"gemini":["gemini"],"codex":["codex"]}
AFTER=r"(?=[.,;:)!?]|$| (?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|never|also|still|already|itself|if|when|because|before|after|while|once|unless|until|and|or|to|in|on|at|with|by|from|for)\b| [—–])"
C=re.compile(r"\b[Tt]he ((?:[a-z]+(?:-[a-z]+)*) ([a-z]{3,}))"+AFTER); sing=lambda w:re.sub(r"(?<=[a-z]{2})(?:ies)$","y",w) if w.endswith("ies") else re.sub(r"(?<=[^s])s$","",w)
ST=set("same other first last second third next whole only new old current following previous entire main single right left given actual original final full one two three four five top bottom front back outer inner upper lower default normal few many more most least best worst real above below latest newest oldest very own such exact usual early late earlier later resulting remaining relevant appropriate corresponding correct wrong necessary specified desired".split())
def strip(t): return re.sub(r"(?s)\A---\n.*?\n---\n",lambda m:" "*len(m[0]),t)
def one(a):
    g,p,half=a; raw=open(p,errors="replace").read(); t=raw; m=lambda r,s:re.sub(r,lambda x:re.sub(r"[^\n]"," ",x[0]),s)
    q=m(r"(?s)\A---\n.*?\n---\n",t); q=m(r"(?s)(```|~~~).*?(?:\1|\Z)",q); q=m(r"`[^`\n]*`",q); q=m(r"(?m)^\s*\|.*$",q); q=m(r"(?m)^#+.*$",q); q=m(r"\]\([^)]*\)",q); q=m(r"[“\"][^\"”\n]{0,200}[\"”]",q); q=re.sub(r"[*_\[\]]"," ",q); q1=re.sub(r"\n(?!\s*\n|\s*[-*+#]|\s*\d+\.)"," ",q)
    w=len(re.findall(r"[A-Za-z][a-z'-]*",q)); 
    if w<300: return None
    first={}; low=raw.lower()
    for x in re.finditer(r"[a-z]+",low): first.setdefault(sing(x[0]),x.start())
    O=[]; seen=set()
    for x in C.finditer(re.sub(r"  +",lambda y:" "+"\0"*(len(y[0])-1),q1) if False else q1):
        term,head=x[1].lower(),x[2]; mod=term.split()[0]
        if mod in ST or mod.endswith("est") or term in seen: continue
        hp=x.start(2); 
        if first.get(sing(head),0)<x.start(1)+0: continue
        seen.add(term); modnew=first.get(sing(mod.split("-")[0]),0)>=x.start(1)
        O.append((term,sing(head),modnew,q1[max(0,x.start()-160):x.end()+120].replace("\n"," ")))
    return g,half,p,w,O
if __name__=="__main__":
    A=[(k,f"docs/{g}/{f}",h(M[f"{g}/{f[:-3]}"]["repo"])) for k,v in G.items() for g in v for f in sorted(os.listdir("docs/"+g))]; P=S+"praise/md/"
    A+=[("praised",os.path.join(r,f),h(d)) for d in sorted(os.listdir(P)) for r,_,F in os.walk(P+d) for f in F if f.endswith(".md")]
    with Pool(4) as p: R=[x for x in p.imap(one,A,16) if x]
    pickle.dump(R,open("ut.pkl","wb")); N=collections.Counter((g,s) for g,s,*_ in R); print(dict(N))
    for g in list(G)+["praised"]:
        D=[x for x in R if x[0]==g]; W=sum(x[3] for x in D); print(f"{g:8s} first 'the X Y' per 1,000 words {1000*sum(len(x[4]) for x in D)/W:.2f}, with X new too {1000*sum(o[2] for x in D for o in x[4])/W:.2f}")
    cnt=lambda g,s:collections.Counter(o[1] for x in R if x[0] in g and x[1]==s for o in {o[1]:o for o in x[4]}.values()); AI=("C4","C5","C5.5"); HU=("human","praised"); n=lambda g,s:sum(N[k,s] for k in g)
    a,b,c,d=cnt(AI,True),cnt(HU,True),cnt(AI,False),cnt(HU,False); na,nb,nc,nd=n(AI,True),n(HU,True),n(AI,False),n(HU,False)
    L=[w for w in a if a[w]>=4 and (a[w]/na)/((b[w]+.5)/nb)>=3]; L.sort(key=lambda w:-a[w]); print(len(L)); print(" ".join(f"{w}:{a[w]}/{b[w]}|{c[w]}/{d[w]}" for w in L))
