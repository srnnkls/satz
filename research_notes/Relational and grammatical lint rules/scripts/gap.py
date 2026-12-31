# what acting-thing misses for want of grammar: the shipped verbs in all forms, subjects from spaCy parses
import pickle,collections,hashlib,re,os,numpy as np
S=os.environ["WORK"]+"/gram/"; A=pickle.load(open(S+"parsed.pkl","rb")); B=pickle.load(open(S+"parsed2.pkl","rb")); A.update({k:v for k,v in B.items() if k[:4]=="pair"})
g=open(os.environ["REPO"]+"/crates/satz/std/grammar.md").read(); tab=lambda n:set(re.search(rf"^  {n}: \[(.*?)\]",g,re.M)[1].split(", "))
LEM={"carries":"carry","touches":"touch","reaches":"reach","says":"say","buys":"buy","pays":"pay","stays":"stay"}; ACT={LEM.get(v,v[:-1]) for v in tab("act")}; PERSON=tab("person"); PERSON|={p+"s" for p in PERSON}|{"people","companies","men"}; DET=tab("det"); print(sorted(ACT))
hsh=lambda n:int(hashlib.sha1(n.encode()).hexdigest(),16)%2
def cls(g):
    if g[:4]=="pair": return g,""
    if g[:2]=="p-": return "praised","t" if hsh(g) else "d"
    return "human" if "human" in g else "o4" if "pus4" in g else "o5","t" if g[:4]=="test" else "d"
KS=["singular present, determiner","singular present, any","plural present","past","all"]
D=collections.defaultdict(lambda:[0,collections.Counter()])
for grp,L in A.items():
    for d,i,_,T in L:
        x=D[cls(grp),grp,d]; x[0]+=sum(t[0].isalnum() for t in T)
        for j,t in enumerate(T):
            if t[4]!="nsubj" or t[2]!="NOUN" or t[1].lower() in PERSON or t[0].lower() in PERSON: continue
            v=T[t[5]]
            if v[2]!="VERB" or v[1] not in ACT: continue
            det=any(a[5]==j and a[4] in("det","poss") for a in T)
            if v[3]=="VBZ": x[1][KS[1]]+=1; x[1][KS[0]]+=det
            elif v[3]=="VBP": x[1][KS[2]]+=1
            elif v[3]=="VBD": x[1][KS[3]]+=1
            else: continue
            x[1]["all"]+=1
X=collections.defaultdict(list); [X[k].append(v) for (k,_,_),v in D.items() if v[0]>=200]
C=[("praised","d"),("human","d"),("praised","t"),("human","t"),("o4","t"),("o5","t"),("pair-human",""),("pair-opus","")]
print("docs",[len(X[c]) for c in C]); print("per 1,000 words",C)
for k in KS: print(f"{k:30s}",*[f"{1000*sum(v[1][k] for v in X[c])/sum(v[0] for v in X[c]):7.2f}" for c in C])
print("share of documents, two places or more, limit from the dev half (at most 4%)")
for k in KS:
    for m in np.arange(.5,8,.25):
        s=lambda c:100*np.mean([v[1][k]>=2 and 1000*v[1][k]/v[0]>m for v in X[c]])
        if s(C[0])<=4 and s(C[1])<=4: break
    print(f"{k:30s} {m:4.2f}",*[f"{s(c):7.1f}" for c in C])
