# sentence skeletons: function words and punctuation as they stand, content words as gaps; rates per 1,000 sentences by group, same-brief pairs, reader odds
import pickle,re,sys,os,collections,math,numpy as np,pandas as pd,multiprocessing as mp
S=os.environ["WORK"]+"/"
FW=set("""a an the this that these those each every any some no all both either neither another one two three none nothing something anything everything nobody someone anyone everyone it its itself he she they them their themselves we us our you your yourself i me my who whom whose which what where when why how whether
of in on at by for from to into onto with without within over under between through during before after above below across against among around behind beyond near off out up down until since toward towards per via as than like unlike despite except along instead rather
and or but nor so yet if unless because although though while whereas once then else also too even only just still already again never always ever not n't often sometimes now here there
is are was were be been being has have had having do does did done can could may might must shall should will would cannot let lets
more most less least fewer much many few enough very quite same other such own first last next exactly alone anyway itself otherwise meanwhile however therefore thus""".split())
TOK=re.compile(r"[A-Za-z][A-Za-z'’-]*|\d[\d.,]*|[,;:()—–]|[.!?](?=\s|$)")
def skel(t):
    out=["^"]
    for w in TOK.findall(t):
        l=w.lower().replace("’","'")
        if l in FW: out.append(l)
        elif l.endswith("'s") and l[:-2] in FW: out+= [l]
        elif re.match(r".*n't$",l): out.append("*n't")
        elif w in ",;:()": out.append(w)
        elif w in "—–": out.append("—")
        elif w in ".!?": out.append("$")
        elif w[0].isdigit(): out.append("#")
        elif l.endswith("'s"): out.append("*'s")
        elif l.endswith("ly") and len(l)>4: out.append("*ly")
        elif l.endswith("ing") and len(l)>5: out.append("*ing")
        elif l.endswith("ed") and len(l)>4: out.append("*ed")
        elif l.endswith("s") and not l.endswith("ss") and len(l)>3: out.append("*s")
        else: out.append("*")
    if out[-1]!="$": out.append("$")
    return out
GAP={"*","*s","*ed","*ing","*ly","#"}
def col(k):   # runs of content words become one gap
    o=[]
    for x in k:
        if x in GAP:
            if o and o[-1]=="~": continue
            o.append("~")
        else: o.append(x)
    return o
def grams(t):
    k=skel(t); g=set()
    for seq,tag in((k,"A "),(col(k),"B ")):
        for n in range(2,7):
            for i in range(len(seq)-n+1):
                w=seq[i:i+n]; f=sum(x not in GAP and x not in("~","^","$",",") for x in w)
                if f>=1 and (f>=2 or "^" in w or "$" in w or "," in w) and not(w[0] in GAP|{"~"} and w[-1] in GAP|{"~"} and f<2): g.add(tag+" ".join(w))
    return g
def one(a):
    k,s=a; c=collections.Counter()
    for _,t in s:
        if 3<=len(t.split())<=70: c.update(grams(t))
    return k,len(s),c
if __name__=="__main__":
    D=pickle.load(open("dev.pkl","rb")); G=collections.defaultdict(list); [G[k[0]].append((k,v)) for k,v in D.items()]
    with mp.Pool(4) as p:
        df=collections.Counter(); o5=p.map(one,G["o5"],8); [df.update(c.keys()) for _,_,c in o5]; keep={g for g,n in df.items() if n>=.05*len(o5)}; print("skeletons in 5% of Opus 5 documents",len(keep),flush=True)
        R={}
        for c in("o5","human","praised","o4"):
            tot=collections.Counter(); docs=collections.Counter(); n=0
            for i in range(0,len(G[c]),200):
                for _,m,x in p.imap_unordered(one,G[c][i:i+200],8):
                    n+=m; x={g:v for g,v in x.items() if g in keep}; tot.update(x); docs.update(x.keys())
            R[c]=(n,len(G[c]),tot,docs)
    T=pd.DataFrame({f"{c}_{w}":{g:(1000*R[c][2][g]/R[c][0] if w=="r" else 100*R[c][3][g]/R[c][1]) for g in keep} for c in R for w in("r","d")}); T["n5"]=pd.Series({g:R["o5"][2][g] for g in keep})
    h=(R["human"][0]*T.human_r+R["praised"][0]*T.praised_r)/(R["human"][0]+R["praised"][0]); T["lift"]=(T.o5_r+.02)/(np.maximum(T.human_r,h)+.02); T.to_pickle("mine.pkl"); print(len(T),(T.lift>=5).sum())
