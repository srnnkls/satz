# relations between sentences, paragraphs, items and headings with overlap and static embeddings
import pickle,re,sys,os,collections,numpy as np,random,warnings,multiprocessing as mp; warnings.filterwarnings("ignore")
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise")
from lib import NAMED,GEN
sys.path.insert(0,S+"r_measures/code"); from feats import FW
from model2vec import StaticModel
W=re.compile(r"[A-Za-z][A-Za-z'’-]*"); NEG=re.compile(r"\b(not|no|never|nothing|none|without|n't|cannot)\b|n't\b",re.I); NUM=re.compile(r"\d|`")
def stem(w): 
    w=w.lower().replace("’","'"); w=re.sub(r"'s$","",w)
    for s in("ing","ed","es","s","ly"): 
        if w.endswith(s) and len(w)-len(s)>=4: return w[:-len(s)]
    return w
def cont(t): return [stem(w) for w in W.findall(t) if w.lower() not in FW and len(w)>2]
M=None
def emb(L):
    global M
    if M is None: M=StaticModel.from_pretrained(S+"r_measures/models/potion")
    E=M.encode(L) if L else np.zeros((0,64)); return E/(np.linalg.norm(E,axis=1,keepdims=True)+1e-9)
def doc(rows):
    """events per document: list of (measure, value, text) """
    ev=collections.defaultdict(list); P=[t for t in rows if t[2]=="paragraph"]; Sn=[t for t in rows if t[2]=="sentence"]; H=[t for t in rows if t[2]=="heading"]; It=[t for t in rows if t[2]=="item"]; Li=[t for t in rows if t[2]=="list"]
    prose=lambda t:re.sub(r"\s+"," ",t[7] or t[5])
    # sentences of paragraphs, in order, grouped by paragraph lines
    para=[]; j=0
    for p in P:
        s=[x for x in Sn if p[3]<=x[3] and x[4]<=p[4]]; para.append((p,sorted(s,key=lambda x:x[1])))
    allS=[prose(x) for _,s in para for x in s]; E=emb(allS); k=0
    for p,s in para:
        e=E[k:k+len(s)]; k+=len(s); T=[prose(x) for x in s]; n=[len(W.findall(t)) for t in T]
        for i in range(1,len(s)):
            if min(n[i],n[i-1])>=7:
                a,b=set(cont(T[i-1])),set(cont(T[i])); ev["adj-cos"].append((float(e[i]@e[i-1]),T[i-1]+" || "+T[i])); ev["adj-new"].append((len(b-a)/max(1,len(b)),T[i-1]+" || "+T[i]))
            ev["neg-then-pos"].append((float(bool(NEG.search(T[i-1])) and not NEG.search(T[i]) and bool(re.match(r"(It|They|This|That|These|Those|He|She)\b",T[i]))),T[i-1]+" || "+T[i]))
        if len(s)>=3 and n[-1]>=5:
            ev["last-first-cos"].append((float(e[-1]@e[0]),T[0]+" ... "+T[-1])); ev["last-max-cos"].append((float((e[:-1]@e[-1]).max()),T[-1]))
            ev["short-last"].append((float(n[-1]<=9 and np.mean(n[:-1])>=15),T[-2]+" || "+T[-1]))
            ev["bare-last"].append((float(not NUM.search(s[-1][5]) and np.mean([bool(NUM.search(x[5])) for x in s[:-1]])>=.6 and n[-1]<=14),T[-1]))
    # headings and sections
    top=sorted(H,key=lambda t:t[3]); txt=[t for t in rows if t[2] in("paragraph","code","item","table")]
    for i,h in enumerate(top):
        en=top[i+1][3] if i+1<len(top) else 10**9; hs=cont(prose(h)); body=[t for t in txt if h[4]<t[3]<en]
        if not hs or sum(len(W.findall(t[5])) for t in body)<40: continue
        bw=set(cont(" ".join(t[5] for t in body))); ev["heading-unused"].append((float(not any(w in bw or any(w[:5]==x[:5] for x in bw) for w in hs)),prose(h)+" >> "+body[0][5][:120]))
        ps=[x for p,s in para if h[4]<p[3]<en for x in s]
        if ps and len(hs)>=2:
            f=set(cont(prose(ps[0]))); ev["heading-parroted"].append((float(len(set(hs)&f)/len(set(hs))>=.99 and len(f-set(hs))<=3),prose(h)+" >> "+prose(ps[0])))
        if ps: ev["heading-first-cos"].append((float(emb([prose(h)])[0]@emb([prose(ps[0])])[0]),prose(h)+" >> "+prose(ps[0])))
    # items of one list
    for l in Li:
        its=[t for t in It if l[3]<=t[3] and t[4]<=l[4]]; T=[re.sub(r"\s+"," ",t[5]) for t in its if len(W.findall(t[5]))>=6]
        if len(T)<2 or len(T)>40: continue
        e=emb(T); c=e@e.T; np.fill_diagonal(c,0); 
        i,j=np.unravel_index(c.argmax(),c.shape); ev["item-item-max"].append((float(c.max()),T[i]+" || "+T[j]))
    # paragraph against its predecessor paragraphs
    PT=[prose(p) for p,_ in para if len(W.findall(prose(p)))>=12]
    if len(PT)>=4:
        e=emb(PT); c=np.tril(e@e.T,-1)
        for i in range(1,len(PT)): ev["para-earlier-max"].append((float(c[i].max()),PT[i][:200]))
        if len(PT)>=6: ev["end-begin-cos"].append((float(max(e[-1]@e[0],e[-1]@e[1])),PT[0][:150]+" ... "+PT[-1][:150]))
    return dict(ev)
def grp(g):
    D=pickle.load(open(f"dump/{g}.pkl","rb")); rng=random.Random(g); bad=set()
    try: bad=set(pickle.load(open(f"overlap_{g}.pkl","rb")))
    except FileNotFoundError: pass
    f=[x for x in D if x not in bad and (g[:2]=="p-" or "docs" in g or GEN.get((g,x)) in("guide","readme"))]; rng.shuffle(f); f=f[:30 if g[:2]=="p-" else 150]
    return g,{x:doc(D[x]) for x in f}
if __name__=="__main__":
    gs=[f[:-4] for f in sorted(os.listdir("dump")) if (f[:2]!="p-" or f[:-4] in NAMED) and "readme" not in f]
    with mp.Pool(4) as p: R=dict(p.imap_unordered(grp,gs))
    pickle.dump(R,open(S+"gram/rel.pkl","wb"))
