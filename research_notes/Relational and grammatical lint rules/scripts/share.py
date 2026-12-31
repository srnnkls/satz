# share of documents over a limit; the limit is set on the dev half so that at most 5% of human guides exceed it
import pickle,collections,re,numpy as np,multiprocessing as mp
from cons import F,PERSON,kids
from readers import VERB; import os; os.chdir(os.environ["WORK"]+"/gram")
A=pickle.load(open("parsed.pkl","rb")); B=pickle.load(open("parsed2.pkl","rb")); A.update({k:v for k,v in B.items() if k[:4]=="pair"}); DEF=pickle.load(open("defn.pkl","rb"))
import hashlib; hsh=lambda n:int(hashlib.sha1(n.encode()).hexdigest(),16)%2
def one(g):
    D=collections.defaultdict(lambda:[0,collections.Counter()]); pv=None
    subj=collections.Counter((x[0]) for x in DEF.get(g,([],0))[0] if x[4] in("nsubj","nsubjpass")); al=collections.Counter(x[0] for x in DEF.get(g,([],0))[0])
    for d,i,_,T in A[g]:
        try: o=F(T,pv[1] if pv and pv[0]==d else None)
        except IndexError: continue
        pv=(d,T); o["thing-verb"]=any(t[4]=="nsubj" and t[2]=="NOUN" and t[1] not in PERSON and T[t[5]][2]=="VERB" and T[t[5]][1] in VERB for t in T)
        D[d][0]+=1
        for a,b in o.items(): D[d][1][a]+=bool(b)
    for d in D: D[d][1]["the-new"]=al[d]; D[d][1]["the-new-subj"]=subj[d]
    return g,{d:(n,dict(c)) for d,(n,c) in D.items()}
if __name__=="__main__":
    with mp.Pool(4) as p: R=dict(p.imap_unordered(one,list(A)))
    pickle.dump(R,open("share.pkl","wb"))
    cls=lambda g:"praised" if g[:2]=="p-" else g if g[:4]=="pair" else "human" if "human" in g else "o4" if "pus4" in g else "o5"
    half=lambda g:("t" if hsh(g) else "d") if g[:2]=="p-" else "t" if g[:4]=="test" else "d"
    X=collections.defaultdict(list)
    for g,D in R.items():
        for d,(n,c) in D.items():
            if n>=(12 if g[:4]!="pair" else 12): X[cls(g),"" if g[:4]=="pair" else half(g)].append((n,c))
    print({k:len(v) for k,v in X.items()}); names=sorted({a for v in X.values() for _,c in v[:50] for a in c})
    rows=[]
    for a in names:
        best=None
        for lim in(.03,.04,.05,.06,.08,.1,.12,.15,.2,.25,.3,.4,.5):
            s=lambda k:100*np.mean([c.get(a,0)>=3 and c.get(a,0)/n>lim for n,c in X[k]])
            if s(("human","d"))<=5 and s(("praised","d"))<=5: best=lim; break
        if best is None: continue
        rows.append((s(("o5","t")),a,best,[s(k) for k in(("praised","t"),("human","t"),("o4","t"),("o5","t"),("o5","d"),("pair-human",""),("pair-opus",""))]))
    rows.sort(reverse=True); print(f"{'':20s} limit  praisedT humanT  o4T   o5T   o5D | pairs H, O")
    for _,a,l,v in rows[:34]: print(f"{a:20s} {l:5.2f} "+" ".join(f"{x:6.1f}" for x in v))
