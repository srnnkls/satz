# distinct terms nobody else uses, per document: share of documents above a limit, and how large the table of words that stand alone must be
import os,sys,pickle,collections,re,math; sys.path.insert(0,"vend"); import nmod as M,feat2 as F2
t=open(os.environ["REPO"]+"/crates/satz/std/terms.md").read(); tab=lambda n:(re.findall(rf"(?m)^  {n}: \[(.*)\]$",t) or [""])[0].split(", "); AB=set(tab("abstract"))|set(tab("padding")); ES=set(tab("established")); PL=set(tab("plain"))
al={}; 
for w in set(M.h)|set(M.X):
    if re.fullmatch(r"[a-z]{3,}",w): al[w]=(F2.f2(w,"surface",False)[0],M.h[w]+M.X[w],(M.h[w]+1)/(4*M.u[w]+20))
for k in(50,100,200,300,500): L=[w for w,(a,n,s) in al.items() if a>0 and n>=k and s>.02]; print("words that stand alone, in",k,"places or more:",len(L),sum(map(len,L))+2*len(L))
big={w for w,(a,n,s) in al.items() if a>0 and n>=200 and s>.02}; G=("human","praised","C4","C5","C5.5","gemini","codex"); R=[r for r in pickle.load(open("vend/apply.pkl","rb")) if r[3]>=300]; N=collections.Counter((r[0],r[2]) for r in R); D=collections.defaultdict(list)
for g,f,s,n,O in R:
    a=set(); b=set()
    for x,y,c,ctx in O:
        x=x.lower(); 
        if c or y not in AB or x in PL: continue
        ys="half" if y=="halves" else M.sing(y)
        if x+" "+ys in ES or x+" "+y in ES: continue
        b.add((x,ys)); 
        if x in big: a.add((x,ys))
    D["alone"].append((g,s,len(a),1000*len(a)/n)); D["any"].append((g,s,len(b),1000*len(b)/n))
for nm,L in D.items():
    for mn in(1,2,3,4):
        for mx in(0,1,1.5,2,3):
            c=collections.Counter((g,s) for g,s,k,r in L if k>=mn and r>mx); print(nm,f"at least {mn}, above {mx}/1k:"," ".join(f"{g} {100*c[g,True]/N[g,True]:.1f}/{100*c[g,False]/N[g,False]:.1f}" for g in G))
