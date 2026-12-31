# SlopBench: odds that readers quote a sentence that shows a construction or relation; Mantel-Haenszel over length x essay-type strata
import pickle,re,sys,os,math,collections,numpy as np,pandas as pd,multiprocessing as mp,warnings; warnings.filterwarnings("ignore")
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"r_measures/code"); from feats import FW
from parse import clean,work; from cons import F,PERSON,kids
from rel import cont,emb
VERB=set("carry refuse stay answer draw keep say pin sit cost count earn land name ask stand pay reach open win pick read survive decide speak touch lose live turn hold arrive move leave agree disagree spend matter want know tell see die fight wait drop travel".split())
if __name__=="__main__":
    out={}
    for h in("dev","test"):
        T=pd.read_pickle(S+f"praise/rd/sq_{h}/sent.pkl"); T["t"]=T.sent.str.strip(); T["q"]=T.nc>0
        lab=T.groupby(["eid","para","pos","t"]).agg(q=("q","max"),pref=("pref","max"),n=("n","max"),words=("words","max")).reset_index()
        rows=[(r.eid,(r.para,r.pos),"s",clean(r.t)) for r in lab.itertuples()]
        with mp.Pool(4) as p: P=[x for _,o in p.map(work,[("x",rows[i:i+900]) for i in range(0,len(rows),900)]) for x in o]
        E=emb([r[3] for r in rows]); lab["i"]=range(len(lab)); X=[]
        for e,g in lab.groupby("eid"):
            seen=set(); ix=list(g.i); 
            for a,(i,r) in enumerate(zip(ix,g.itertuples())):
                prev=ix[a-1] if a and g.para.iloc[a-1]==r.para else None; TT=P[i][3]
                o=F(TT,P[prev][3] if prev is not None else None); k=kids(TT)
                o["thing-verb"]=any(t[4]=="nsubj" and t[2]=="NOUN" and t[1] not in PERSON and TT[t[5]][2]=="VERB" and TT[t[5]][1] in VERB for t in TT)
                c=set(cont(r.t)); 
                if prev is not None:
                    pc=set(cont(lab.t[prev])); cs=float(E[i]@E[prev]); o["no-shared-word"]=not(c&pc); o["low-cos"]=cs<.15; o["high-cos"]=cs>.55; o["no-link"]=not(c&pc) and cs<.2 and not any(t[3] in("PRP","PRP$","DT") and t[0].lower() in("it","they","this","that","these","those","its","their","he","she","his","her") for t in TT[:6]) and TT[0][3] not in("CC","RB","IN")
                o["last"]=r.pos==r.n-1 and r.n>=3; o["last-short"]=o["last"] and r.words<=10; o["last-echo"]=o["last"] and prev is not None and float(E[i]@E[ix[a-r.pos]])>.45 if r.pos<=a else False
                o["first"]=r.pos==0; news=[t for j,t in enumerate(TT) if t[2]=="NOUN" and any(TT[x][0].lower()=="the" for x in k[j]) and not any(TT[x][4] in("prep","relcl","acl","appos","poss","amod","compound","nummod") for x in k[j]) and t[1][:6] not in seen]
                o["the-new"]=bool(news); o["the-new-subj"]=any(t[4] in("nsubj","nsubjpass") for t in news)
                o["para-last-general"]=o["last"] and not re.search(r"\d|[A-Z][a-z]+",r.t[1:])
                seen|={t[1][:6] for t in TT if t[2] in("NOUN","PROPN","VERB")}; X.append((e,r.para,r.pos,bool(r.q),bool(r.pref),r.words,{a:bool(b) for a,b in o.items()}))
        out[h]=X
    pickle.dump(out,open(S+"gram/readers.pkl","wb"))
    def mh(X,f):
        st=collections.defaultdict(lambda:[0,0,0,0])
        for e,pa,po,q,pr,w,o in X:
            if f not in o: continue
            s=st[(min(w//6,6))]; s[(0 if q else 1)+(0 if o[f] else 2)]+=1
        n=d=v1=v2=v3=0
        for a,b,c,dd in st.values():
            N=a+b+c+dd
            if N: n+=a*dd/N; d+=b*c/N; P_=(a+dd)/N;Q_=(b+c)/N;R_=a*dd/N;S_=b*c/N; v1+=P_*R_; v2+=P_*S_+Q_*R_; v3+=Q_*S_
        if not n or not d: return float("nan"),0,0
        se=math.sqrt(v1/(2*n*n)+v2/(2*n*d)+v3/(2*d*d)); return n/d,math.log(n/d)/se,sum(s[0]+s[1] for s in st.values())
    print({h:(len(X),round(np.mean([x[3] for x in X]),3)) for h,X in out.items()})
    names=sorted({f for x in out["dev"][:3000] for f in x[6]}); L=[(mh(out["dev"]+out["test"],f),f) for f in names]; L.sort(key=lambda x:-x[0][1])
    print(f"{'feature':20s}  OR both (z, n)     dev   test")
    for (o,z,n),f in L:
        if n>=25: print(f"{f:20s} {o:5.2f} z={z:5.1f} n={n:5d}   {mh(out['dev'],f)[0]:.2f}  {mh(out['test'],f)[0]:.2f}")
