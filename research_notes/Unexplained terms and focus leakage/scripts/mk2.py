# nouns by what they cost and find; then the lists
import os,pickle,re,collections,sys,json
S=os.environ["WORK"]+"/"; C=pickle.load(open(S+"se2/att.pkl","rb")); W=pickle.load(open(S+"vend/est.pkl","rb")); R=pickle.load(open(S+"vend/ut.pkl","rb")); K=10
t=open(os.environ["REPO"]+"/crates/satz/std/clarity.md").read(); plain=set(re.search(r"(?m)^  plain: \[([^\]]*)\]",t)[1].split(", "))
sing=lambda w:w[:-3]+"y" if w.endswith("ies") else w[:-2] if w.endswith("sses") else w if w.endswith("ss") else w.rstrip("s")
N=sorted({y for _,y in C}-{"mechanism","machinery","side"}); G=("human","praised","C4","C5","C5.5"); ng=collections.Counter(x[0] for x in R)
est=lambda x,y:C.get((x,y),0)>=K or (W.get((x,y),0)>=2 and C.get((x,y),0)>=3)
def files(NN): return {g:len({x[2] for x in R if x[0]==g for o in x[4] if o[1] in NN and o[0].rsplit(" ",1)[0] not in plain and not est(o[0].rsplit(" ",1)[0],sing(o[1]))})/ng[g]*100 for g in G}
size=lambda NN:len([1 for (x,y) in set(C)|set(W) if y in NN and x not in plain and est(x,y)])
if len(sys.argv)<2:
    for y in sorted(N,key=lambda y:-files({y})["C5"]/(size({y})+30)): f=files({y}); print(f"{y:10s} entries {size({y}):4d} |"," ".join(f"{g} {f[g]:.1f}" for g in G))
    for D in((),("step","edge","window","hook","core"),("step","edge","window","hook","core","budget","route","mode")): NN=set(N)-set(D); print("without",D,size(NN),{g:round(v,1) for g,v in files(NN).items()})
