# the same terms in human design proposals up to November 2022; and the kind of document by its title
import os,sys,re,pickle,collections; sys.path.insert(0,"vend"); import gen1 as E
from multiprocessing import Pool
T1=re.compile(r"\b(plan|spec|specification|design|proposal|rfc|adr|decision|roadmap|brief|audit|review|report|status|handoff|findings|notes|architecture|phase|milestone|prd|requirements|analysis|postmortem|investigation|\d{3,4})\b",re.I); T2=re.compile(r"\b(guide|install\w*|usage|getting started|how to|quick ?start|tutorial|reference|setup|configur\w+|troubleshoot\w*|api|cli|faq|using|introduction|overview|deploy\w*|contributing|readme)\b",re.I)
def kind(f):
    h=re.search(r"(?m)^#+ +(.+)$|^title: *(.+)$",open(f,errors="replace").read()); h=(h[1] or h[2]) if h else ""
    a,b=bool(T1.search(h)),bool(T2.search(h)); return "plan" if a and not b else "guide" if b and not a else "other"
def k1(r): return r[1],kind(r[1])
if __name__=="__main__":
    J=[("proposal",os.path.join(r,f),hash(r)%2==0) for d in os.listdir("rfc_md") for r,_,F in os.walk("rfc_md/"+d) for f in F if f.endswith(".md") and not re.match(r"(?i)readme|.*template|changelog|contributing|code.of",f)]
    with Pool(4) as p:
        N=[r for r in p.map(E.one,J,chunksize=20) if r[3]>=300]; R=pickle.load(open("vend/gen1.pkl","rb"))+N; K=dict(p.map(k1,R,chunksize=50))
    pickle.dump((R,K),open("vend/gen3.pkl","wb")); print(len(N),collections.Counter((r[0],K[r[1]]) for r in R))
