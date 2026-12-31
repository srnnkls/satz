# the same relation with a pattern: "the X" before punctuation, an auxiliary or a conjunction, X (or its singular/plural) in no earlier sentence, heading, cell or code
import pickle,re,collections,sys,os,numpy as np,random,hashlib,multiprocessing as mp
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from lib import NAMED,GEN
hsh=lambda n:int(hashlib.sha1(n.encode()).hexdigest(),16)%2
AUX="is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|and|or|but|so|then|never|also|still|already|itself|themselves|if|when|because|before|after|while|once|unless|until"
P=re.compile(r"\bthe (?P<w>[a-z]{4,})(?=[.,;:)!?]|$|\s(?:"+AUX+r")\b|\s[—–])",re.I); W=re.compile(r"[a-z]{3,}")
def st(w): w=w.lower(); return w[:-3]+"y" if w.endswith("ies") else w[:-2] if w.endswith(("ses","xes","ches","shes")) else w[:-1] if w.endswith("s") and not w.endswith("ss") else w
ADJ=set("same other others first second third last next former latter former following previous above below rest whole latest best worst right left user".split())
KEY=sys.argv[1] if len(sys.argv)>1 else "plural"
SUF=re.compile(r"(?:ations?|ions?|ings?|ers?|ors?|ed|es|s|e|ments?|ly)$")
def key(w):
    w=st(w)
    if KEY=="plural": return w
    if KEY=="p5": return w[:5]
    x=SUF.sub("",w); return x if len(x)>=3 else w
def grp(g):
    D=pickle.load(open(f"dump/{g}.pkl","rb")); bad=set(); out={}
    try: bad=set(pickle.load(open(f"overlap_{g}.pkl","rb")))
    except FileNotFoundError: pass
    for d,rows in D.items():
        if d in bad or not(g[:2]=="p-" or "docs" in g or GEN.get((g,d)) in("guide","readme")): continue
        sn=[r for r in rows if r[2]=="sentence"]
        if len(sn)<12: continue
        seen=set(); h=[]; n=0
        for r in rows:
            if r[2] in("list","item","quote","paragraph"): continue
            t=(r[7] if r[2]=="sentence" else r[5]) or r[5]; 
            if r[2]=="sentence":
                n+=1; pos=0
                for m in P.finditer(t):
                    w=key(m["w"])
                    if w not in seen and w not in {key(x) for x in W.findall(t[:m.start()].lower())} and m["w"].lower() not in ADJ and not m["w"].lower().endswith("est"): h.append((w,t))
            seen|={key(x) for x in W.findall((r[5] or "").lower())}
        out[d]=(n,h)
    return g,out
if __name__=="__main__":
    gs=[f[:-4] for f in sorted(os.listdir("dump")) if f[:2]!="p-" or f[:-4] in NAMED]
    with mp.Pool(4) as p: R=dict(p.imap_unordered(grp,gs))
    pickle.dump(R,open(S+f"gram/thenew2_{KEY}.pkl","wb"))
    hd=[g for g in R if g in("dev-docs-human","dev-repo-human","fresh-humanbefore2022","dev-readme-human") or g[:2]=="p-" and not hsh(g)]
    kn=collections.Counter(w for g in hd for n,h in R[g].values() for w in {x[0] for x in h}); nd=sum(len(R[g]) for g in hd); print(nd,"dev docs",{k:sum(v>=k for v in kn.values()) for k in(2,3,4,5,8)})
    G={"praisedT":[g for g in R if g[:2]=="p-" and hsh(g)],"humanT":["test-docs-human","test-repo-human","test-readme-human"],"humanD":hd,"o4T":["test-repo-opus4"],"o4D":["dev-repo-opus4","fresh-Opus4x"],"o5D":["dev-repo-opus5","fresh-OpusFable5x"],"o5T":["test-repo-opus5"]}
    for lim in(3,4,5):
        for mx in(3,4): print(f"known in >={lim}, max {mx}% |"," ".join(f"{k} {1000*sum(sum(kn[x[0]]<lim for x in h) for g in gs for n,h in R[g].values())/sum(n for g in gs for n,h in R[g].values()):.0f}/k {100*np.mean([sum(kn[x[0]]<lim for x in h)>=3 and 100*sum(kn[x[0]]<lim for x in h)/n>mx for g in gs for n,h in R[g].values()]):.0f}%" for k,gs in G.items()))
