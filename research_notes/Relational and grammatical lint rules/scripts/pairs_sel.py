# word pairs in a grammatical relation: adjective+thing, thing+verb, verb+object; which are odd?
import pickle,collections,numpy as np
from cons import PERSON
from model2vec import StaticModel
A=pickle.load(open("parsed.pkl","rb")); A.update(pickle.load(open("parsed2.pkl","rb")))
G={"hd":["dev-docs-human","dev-repo-human","fresh-humanbefore2022"],"ht":["test-docs-human","test-repo-human"],"pr":[g for g in A if g[:2]=="p-"],"5d":["dev-repo-opus5","fresh-OpusFable5x"],"5t":["test-repo-opus5"],"4":["dev-repo-opus4","test-repo-opus4","fresh-Opus4x"],"pH":["pair-human"],"pO":["pair-opus"],"Q":["sb-dev-quoted","sb-test-quoted"],"U":["sb-dev-unquoted","sb-test-unquoted"]}
def rels(T):
    for j,t in enumerate(T):
        h=T[t[5]]
        if t[4]=="amod" and t[2]=="ADJ" and h[2]=="NOUN" and h[1] not in PERSON: yield "an",t[1].lower(),h[1].lower()
        if t[4]=="acomp" and t[2]=="ADJ":
            for s in T:
                if s[4]=="nsubj" and s[5]==t[5] and s[2]=="NOUN" and s[1] not in PERSON: yield "an",t[1].lower(),s[1].lower()
        if t[4]=="nsubj" and t[2]=="NOUN" and h[2]=="VERB" and t[1] not in PERSON: yield "sv",h[1].lower(),t[1].lower()
        if t[4]=="dobj" and t[2]=="NOUN" and h[2]=="VERB": yield "vo",h[1].lower(),t[1].lower()
C={k:{r:collections.Counter() for r in("an","sv","vo")} for k in G}; N={}
for k,gs in G.items():
    n=0
    for g in gs:
        for d,i,_,T in A[g]:
            n+=1
            for r,a,b in rels(T): 
                if a.isalpha() and b.isalpha(): C[k][r][a,b]+=1
    N[k]=n
pickle.dump((C,N),open("pairs_sel.pkl","wb"))
def head(k,r): 
    c=collections.Counter()
    for (a,b),v in C[k][r].items(): c[a]+=v
    return c
for r in("an","vo"):
    H={k:head(k,r) for k in G}; f=lambda k,a:1000*H[k][a]/N[k]
    L=sorted(((f("5d",a)+.05)/(max(f("hd",a)+0,f("ht",a),f("pr",a))+.05),a) for a in H["5d"] if H["5d"][a]>=9)[::-1]
    print("\n==",r); print(f"{'':14s}"+"".join(f"{k:>6s}" for k in G))
    for x,a in L[:38]: print(f"{a:14s}"+"".join(f"{f(k,a):6.2f}" for k in G)+f" x{x:.0f} "+", ".join(b for (a2,b),_ in C["5d"][r].most_common() if a2==a)[:60])
M=StaticModel.from_pretrained("../r_measures/models/potion"); V={}
def e(w):
    if w not in V: x=M.encode([w])[0]; V[w]=x/(np.linalg.norm(x)+1e-9)
    return V[w]
print("\ncosine of the two words, per relation: mean and share below .05/.1")
for r in("an","sv","vo"):
    for k in G:
        P=[float(e(a)@e(b)) for (a,b),v in C[k][r].items() for _ in range(v)]; P=np.array(P); print(r,k,f"{P.mean():.3f} {(P<.05).mean():.2f} {(P<.1).mean():.2f}",end=" | ")
    print()
# unseen pairs: verb and noun both known in human text, the pair never seen (reference: half of the human + praised)
ref={r:C["hd"][r]+C["pr"][r] for r in("an","sv","vo")}
for r in ref:
    ha=collections.Counter(); hb=collections.Counter()
    for (a,b),v in ref[r].items(): ha[a]+=v; hb[b]+=v
    print(r,{k:round(sum(v for (a,b),v in C[k][r].items() if ha[a]>=10 and hb[b]>=10 and (a,b) not in ref[r])/max(1,sum(v for (a,b),v in C[k][r].items() if ha[a]>=10 and hb[b]>=10)),3) for k in("ht","5d","5t","4","pH","pO","Q","U")})
