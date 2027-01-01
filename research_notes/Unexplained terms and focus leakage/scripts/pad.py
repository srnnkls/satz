# "the X Y" where Y may add nothing: nouns Y by group and half, and whether the file also uses X on its own
import json,os,re,hashlib,collections,pickle; from multiprocessing import Pool
S=os.environ["WORK"]+"/"; M=json.load(open("meta.json")); h=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"]}
Y="surface layer path flow loop side story shape machinery mechanism process logic piece half part end level space area state plane tier pipeline system model work aspect component element functionality capability experience landscape ecosystem framework structure context approach strategy dimension boundary contract posture regime discipline lane leg arm step phase stage pass window envelope territory picture question problem concern case situation fact point kind type behavior behaviour semantics set family class group range mode route rule policy handling treatment activity operation effort environment dance trap ceiling floor budget gate bar edge tail core engine harness track axis channel zone domain scope world setup portion section slot unit".split()
AF=r"(?=[.,;:)!?]|$| (?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|never|also|still|already|itself|if|when|because|before|after|while|once|unless|until|and|or|to|in|on|at|with|by|from|for|that|which)\b| [—–])"
C=re.compile(r"\b([Tt]he|[Aa]n?|[Ii]ts|[Oo]ur|[Yy]our|[Ee]ach|[Ee]very|[Tt]his) ([a-z]+(?:-[a-z]+)*) ("+"|".join(Y)+")"+AF)
def one(a):
    g,p,half=a; raw=open(p,errors="replace").read(); m=lambda r,s:re.sub(r,lambda x:re.sub(r"[^\n]"," ",x[0]),s)
    q=m(r"(?s)\A---\n.*?\n---\n",raw); q=m(r"(?s)(```|~~~).*?(?:\1|\Z)",q); q=re.sub(r"`[^`\n]*`",lambda x:"`"*len(x[0]),q); q=m(r"(?m)^\s*\|.*$",q); q=m(r"(?m)^#+.*$",q); q=m(r"\]\([^)]*\)",q); q=m(r"[“\"][^\"”\n]{0,200}[\"”]",q); q=re.sub(r"[*_\[\]]","",q); q=re.sub(r"\n(?!\s*\n|\s*[-*+#]|\s*\d+\.)"," ",q)
    w=len(re.findall(r"[A-Za-z][a-z'-]*",q))
    if w<300: return None
    q=re.sub(r" {2,}"," ",q); O={}
    for x in C.finditer(q):
        k=(x[2].lower(),x[3]); b=re.escape(x[2].lower()); low=O.get(k)
        if low: low[1]+=1; continue
        pl=rf"{b[:-1]}ies" if b.endswith("y") else rf"{b}(?:s|es)"
        alone=len(re.findall(rf"(?i)\b(?:the|an?|its|each|every|this|that|one|no|any) {b}"+AF,q))+len(re.findall(rf"(?i)\b{pl}\b",q))
        O[k]=[x[1].lower(),1,alone,re.sub(r"\s+"," ",q[max(0,x.start()-170):x.end()+110]),x[0]]
    return g,half,p,w,O
if __name__=="__main__":
    A=[(k,f"docs/{g}/{f}",h(M[f"{g}/{f[:-3]}"]["repo"])) for k,v in G.items() for g in v for f in sorted(os.listdir("docs/"+g))]; P=S+"praise/md/"
    A+=[("praised",os.path.join(r,f),h(d)) for d in sorted(os.listdir(P)) for r,_,F in os.walk(P+d) for f in F if f.endswith(".md")]
    with Pool(4) as p: R=[x for x in p.imap(one,A,16) if x]
    pickle.dump(R,open("pad.pkl","wb")); E=collections.defaultdict(set); W=collections.defaultdict(float)
    ST=set("same other first last second third next whole only new old current following previous entire main single right left given actual original final full two three top bottom front back outer inner upper lower default normal real own such usual early late earlier later remaining relevant different specific certain particular separate simple general common wrong correct good better best long short large small big high low hard easy important good little local public private internal external global".split())
    wd=pickle.load(open("est.pkl","rb")); wd2=collections.Counter()
    for x in R:
        if x[0] in("human","praised"):
            for k in x[4]: wd2[k]+=1
    ok=lambda k,g:k[0] not in ST and wd.get(k,0)<2+(g in("human","praised")) and wd2[k]<2+(g in("human","praised"))
    n=collections.Counter((x[0],x[1]) for x in R); D=collections.Counter(); DA=collections.Counter()
    for x in R:
        for k,v in x[4].items():
            if ok(k,x[0]): E[k[1],x[0],x[1]].add(x[2]); 
            if ok(k,x[0]) and v[2]: E["+",k[1],x[0],x[1]].add(x[2])
    r=lambda y,G_,s,t=():100*sum(len(E[(*t,y,g,s)]) for g in G_)/sum(n[g,s] for g in G_)
    L=sorted(Y,key=lambda y:-(r(y,("C5","C5.5"),True))/(r(y,("human","praised"),True)+.15)); print("noun: % of files Claude 5+5.5 / human+praised (dev) | other half | with X alone too, dev")
    for y in L[:62]: print(f"{y:12s} {r(y,('C5','C5.5'),True):5.1f}/{r(y,('human','praised'),True):4.1f} | {r(y,('C5','C5.5'),False):5.1f}/{r(y,('human','praised'),False):4.1f} | {r(y,('C5','C5.5'),True,('+',)):5.1f}/{r(y,('human','praised'),True,('+',)):4.1f}")
