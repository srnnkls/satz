# share of made terms that other people had used, by threshold; and files with an unattested term, by noun
import pickle,glob,collections,re,json
C=collections.Counter(); 
for f in glob.glob("se/*.pkl"): C.update(pickle.load(open(f,"rb"))[2])
sing=lambda w:w[:-3]+"y" if w.endswith("ies") else w[:-2] if w.endswith("sses") else w if w.endswith("ss") else w.rstrip("s") if w.endswith("s") else w
src=open("vend/att.py").read(); N=set(re.search(r'N="([^"]+)"',src)[1].split()); ST=set(re.search(r'ST=set\("([^"]+)"',open("vend/ut.py").read())[1].split())|{"own"}
R=pickle.load(open("vend/ut.pkl","rb")); G=("human","praised","C4","C5","C5.5"); AD=re.compile(r"(?:ed|al|ic|ive|able|ible|ous|ary|ent|est|ful|less)$")
def cnt(t): x,y=t.rsplit(" ",1); y=sing(y); return max(C.get((x,y),0),C.get((x.split("-")[-1],y),0) if "-" in x else 0)
D={g:[(x[2],x[1],[(o[0],o[1],cnt(o[0]),o[3]) for o in x[4] if o[1] in N and o[0].split()[0] not in ST]) for x in R if x[0]==g] for g in G}
print("terms used in fewer than k posts, % of all first 'the X noun':"); 
for k in(1,2,3,5,10,20,50): print(k," ".join(f"{g} {100*sum(o[2]<k for d in D[g] for o in d[2])/max(1,sum(len(d[2]) for d in D[g])):.0f}%" for g in G),"| files:"," ".join(f"{g} "+"/".join(f"{100*sum(any(o[2]<k for o in d[2]) for d in D[g] if d[1]==s)/sum(d[1]==s for d in D[g]):.1f}" for s in(True,False)) for g in G))
k=5; print("by noun, files with a term below 5 posts:"); 
L=[]
for y in sorted(N): L.append((y,*[100*sum(any(o[1]==y and o[2]<k for o in d[2]) for d in D[g])/len(D[g]) for g in G]))
L.sort(key=lambda r:-(r[4]+r[5])/(r[1]+r[2]+.1)); [print(f"{r[0]:10s}"," ".join(f"{g} {v:.1f}" for g,v in zip(G,r[1:]))) for r in L]
print("human terms below 5:",[o[0] for g in("human","praised") for d in D[g] for o in d[2] if o[2]<5][:90]); pickle.dump(C,open("se/att.pkl","wb"))
