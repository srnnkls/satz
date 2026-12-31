import pickle,sys,collections,multiprocessing as mp
from cons import F
G={"hd":["dev-docs-human","dev-repo-human","fresh-humanbefore2022"],"ht":["test-docs-human","test-repo-human"],"pr":None,"4":["dev-repo-opus4","test-repo-opus4","fresh-Opus4x"],"5d":["dev-repo-opus5","fresh-OpusFable5x"],"5t":["test-repo-opus5"],"pairH":["pair-human"],"pairO":["pair-opus"],"Qd":["sb-dev-quoted"],"Ud":["sb-dev-unquoted"],"Qt":["sb-test-quoted"],"Ut":["sb-test-unquoted"],"pre":["lampnf-dev-pre","lampnf-test-pre"],"post":["lampnf-dev-post","lampnf-test-post"]}
A=pickle.load(open("parsed.pkl","rb")); A.update(pickle.load(open("parsed2.pkl","rb"))); G["pr"]=[g for g in A if g[:2]=="p-"]
def one(g):
    c=collections.Counter(); docs=collections.defaultdict(set); hits=collections.defaultdict(list); L=A[g]; prev=None; pd=pi=None
    for d,i,_,T in L:
        P=prev if pd==d and not g.startswith("sb") else None
        try: o=F(T,P)
        except IndexError: prev,pd=T,d; continue
        for a,b in o.items():
            if b: c[a]+=1; docs[a].add(d); hits[a].append((d,i))
        prev,pd=T,d
    return g,c,len(L),{a:len(s) for a,s in docs.items()},len({x[0] for x in L}),dict(hits)
if __name__=="__main__":
    with mp.Pool(3) as p: R={x[0]:x[1:] for x in p.imap_unordered(one,list(A))}
    pickle.dump(R,open("cons.pkl","wb")); S={k:(sum((R[g][0] for g in gs),collections.Counter()),sum(R[g][1] for g in gs)) for k,gs in G.items()}
    r=lambda k,a:1000*S[k][0][a]/S[k][1]; names=sorted({a for k in S for a in S[k][0]},key=lambda a:-(r("5d",a)+1)/(max(r("hd",a),r("pr",a))+1))
    print(f"{'per 1,000 sentences':20s}"+"".join(f"{k:>7s}" for k in G)+"   Q/U d,t")
    for a in names: print(f"{a:20s}"+"".join(f"{r(k,a):7.1f}" for k in G)+f"   {(r('Qd',a)+.5)/(r('Ud',a)+.5):.1f} {(r('Qt',a)+.5)/(r('Ut',a)+.5):.1f}")
