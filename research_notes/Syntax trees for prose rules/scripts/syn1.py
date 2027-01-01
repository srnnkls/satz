# parse up to 45 running sentences of each sampled document; keep word, lemma, tags, relation and head
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,re,pickle,random,collections; sys.path.insert(0,"vend")
from multiprocessing import Pool
FE=re.compile(r"(?ms)^ *(```|~~~).*?^ *\1|^\s*\|.*?$|\A---\n.*?^---$|^#+ .*?$|<!--.*?-->")
def text(raw):
    t=FE.sub("\n\n",raw); t=re.sub(r"!\[[^\]]*\]\([^)]*\)","",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"\[([^\]]*)\]\[[^\]]*\]",r"\1",t); t=re.sub(r"`+[^`\n]+`+","Foo",t); t=re.sub(r"https?://\S+","Foo",t); t=re.sub(r"<[^>\n]+>","",t); t=re.sub(r"[*_]{1,3}(\S[^*_\n]*?)[*_]{1,3}",r"\1",t)
    for p in re.split(r"\n\s*\n|\n(?=\s*(?:[-*+]|\d+[.)])\s)",t):
        p=re.sub(r"^\s*(?:[-*+>]|\d+[.)])\s+(?:\[[ x]\]\s*)?","",p); p=" ".join(p.split())
        if len(p.split())>=6 and p[-1] in ".!?:;": yield p
def init():
    global N; import spacy; N=spacy.load("en_core_web_sm",disable=["ner"])
def one(J):
    o=[]
    for a in J:
        P=list(text(open(a[1],errors="replace").read())); random.Random(a[1]).shuffle(P); P=P[:30]; S=[]
        for d in N.pipe(P,batch_size=32):
            for s in d.sents:
                if 6<=len(s)<=60 and len(S)<45: S.append([(t.text,t.lemma_.lower(),t.pos_,t.tag_,t.dep_,t.head.i-s.start) for t in s])
        o.append((a,S))
    return o
if __name__=="__main__":
    R,K=pickle.load(open("vend/gen3.pkl","rb")); B=collections.defaultdict(list); [B[r[0]].append((r[0],r[1],r[2])) for r in R]; random.seed(1)
    J=[x for g,v in B.items() for x in random.sample(v,min(len(v),{"praised":450,"proposal":450}.get(g,400)))]; random.shuffle(J)
    with Pool(4,init) as p: O=[x for r in p.imap_unordered(one,[J[i:i+10] for i in range(0,len(J),10)]) for x in r]
    O=[x for x in O if len(x[1])>=10]; pickle.dump(O,open("vend/syn1.pkl","wb")); print(len(J),collections.Counter(a[0] for a,S in O),sum(len(s) for a,S in O for s in S),"tokens")
