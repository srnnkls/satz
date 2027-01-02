# unnamed links in paragraphs and in list items, by group of documents; and in documents of mostly running text
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,re,pickle,random,collections,statistics as st; sys.path[:0]=["vend",os.path.dirname(os.path.abspath(__file__))]
from multiprocessing import Pool
LI=re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")
def parts(raw,W):
    t=W.FE.sub("\n\n",raw); b=re.split(r"\n\s*\n|\n(?=\s*(?:[-*+]|\d+[.)])\s)",t); return ["\n\n".join(x for x in b if bool(LI.match(x))==l) for l in (False,True)]
def init():
    global W,Y; import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): import syn1 as W,syn3 as Y
    W.init()
def one(a):
    import measure as M0; g,f=a; o=[]
    for t in parts(open(f,errors="replace").read(),W):
        P=list(W.text(t)); random.Random(1).shuffle(P); u=n=s_=0
        for d in W.N.pipe(P[:40],batch_size=32):
            for s in d.sents:
                if 6<=len(s)<=60:
                    l=[m for _,m,_,_ in Y.links(M0.low([(t.text,t.lemma_.lower(),t.pos_,t.tag_,t.dep_,t.head.i-s.start) for t in s]))]; u+=len(l)-sum(map(bool,l)); n+=len(l); s_+=1
        o+=[u,n,sum(len(p.split()) for p in P)]
    return g,f,o
if __name__=="__main__":
    R,K=pickle.load(open("vend/gen3.pkl","rb")); B=collections.defaultdict(list); [B[r[0]].append(r[1]) for r in R]; random.seed(3)
    J=[(g,f) for g in ("human","proposal","C5","C5.5") for f in random.sample(B[g],min(len(B[g]),130))]; random.shuffle(J)
    with Pool(4,init) as p: O=p.map(one,J,chunksize=8)
    pickle.dump(O,open("vend/kindof.pkl","wb"))
    for g in ("human","proposal","C5","C5.5"):
        D=[o for a,f,o in O if a==g]; pa=[o[0]/o[1] for o in D if o[1]>=20]; li=[o[3]/o[4] for o in D if o[4]>=20]; r=[o[0]/o[1] for o in D if o[1]>=40 and o[2]>=.8*(o[2]+o[5])]
        print(f"{g:9} paragraphs {st.mean(pa):.3f} (n {len(pa)})  lists {st.mean(li):.3f} (n {len(li)})  documents with 80% running text {st.mean(r):.3f} (n {len(r)}, lowest quarter below {sorted(r)[len(r)//4]:.3f})  words in lists {st.mean(o[5]/max(1,o[2]+o[5]) for o in D):.0%}")
