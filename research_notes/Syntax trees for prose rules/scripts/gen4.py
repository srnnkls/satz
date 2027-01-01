import os,pickle,re,collections,sys,numpy as np; sys.path.insert(0,"vend"); import nmod as M
from sklearn.metrics import roc_auc_score
R,K=pickle.load(open("vend/gen3.pkl","rb")); t=open(os.environ["REPO"]+"/crates/satz/std/terms.md").read(); tab=lambda n:set(re.search(rf"(?m)^  {n}: \[(.*)\]$",t)[1].split(", ")); ES=tab("established"); PL=tab("plain"); AB=tab("abstract")
VB=re.compile(r"(?:ed|ing|s)$"); cn=collections.Counter()
def use(w): return M.h[w]+M.X[w]+M.Y[w]
def comp(o):
    "noun + noun, both common, nobody uses the pair; the last word mostly a noun"
    x,y=o[2],o[3]; return o[9]==0 and "-" not in x and x not in PL and f"{x} {y}" not in ES and M.isn(x) and M.isn(y) and use(x)>=C and use(y)>=C
def nounish(w): return (M.h[w]+M.Y[w]+M.X[w]+1)/(M.u[w]+10)
G=["human","praised","proposal","gemini","C4","C5","C5.5","codex"]; g_=np.array([r[0] for r in R]); k_=np.array([K[r[1]] for r in R]); AIG=("C4","C5","C5.5","codex")
def dens(P): return np.array([1000*len({(o[2],o[3]) for o in r[4] if P(o)})/r[3] for r in R])
def show(name,P):
    v=dens(P); print(name); print("   mean   "+" ".join(f"{g} {v[g_==g].mean():.2f}" for g in G)); pr=v[g_=="proposal"]
    print("   AUC against proposals: "+" ".join(f"{g} {roc_auc_score(np.r_[np.zeros(len(pr)),np.ones((g_==g).sum())],np.r_[pr,v[g_==g]]):.2f}" for g in G if g!="proposal"))
    for k in("plan","guide","other"): print(f"   {k:6s} "+" ".join(f"{g} {v[(g_==g)&(k_==k)].mean():.2f} ({((g_==g)&(k_==k)).sum()})" for g in G if ((g_==g)&(k_==k)).sum()>=15))
for C in(0,300,2000): show(f"compounds nobody uses, both words in {C}+ places",comp)
C=300
show("  used once and never again",lambda o:comp(o) and o[7]==0 and o[8]==0)
show("  without the 34 nouns",lambda o:comp(o) and o[3] not in AB); show("  only the 34 nouns",lambda o:comp(o) and o[3] in AB)
show("noun+noun that others do use (1+)",lambda o:o[9]>0 and M.isn(o[2]) and o[2] not in PL)
show("adjective+noun nobody uses",lambda o:o[9]==0 and not M.isn(o[2]) and "-" not in o[2] and o[2] not in PL)
import random; random.seed(5)
for g in("C5","proposal"):
    L=[o for r in R if r[0]==g for o in r[4] if comp(o)]; print("##",g,len(L)); print("; ".join(f"{o[0]} {o[2]} {o[3]}" for o in random.sample(L,70)))
