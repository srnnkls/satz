# where a word or code name stood alone after a determiner: did the editor add a noun after it or leave it
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,collections,re,math,random,numpy as np; sys.path.insert(0,"vend"); import keep as K,nmod as M,feat2 as F2
R=[r for f in sys.argv[1:] for r in pickle.load(open(f,"rb"))]; C=[]; seen=set(); L=math.log
for q,(d,h,A,B,E) in enumerate(R):
    add={i for k,i in E if k=="+"}
    if not add: continue
    P=[(i,x,y,c) for i,x,y,c in K.pairs(B) if i in add and not y.endswith(("ed","ing"))]
    P=[p for p in P if B[max(0,p[0]-2)].lower() in K.DT or B[max(0,p[0]-3)].lower() in K.DT]
    if not P: continue
    for i,x,y,c in P: 
        k=(d,x.lower(),1)
        if k not in seen: seen.add(k); C.append((1,x,y,c,d,q," ".join(B[max(0,i-9):i+6]),B[i+1].lower() if i+1<len(B) else "."))
    for i,x,c in K.heads(B):
        k=(d,x.lower(),0)
        if k not in seen: seen.add(k); C.append((0,x,"",c,d,q," ".join(B[max(0,i-9):i+6]),B[i+1].lower() if i+1<len(B) else "."))
N=["alone","noun-like","adjective ending","plural","common","code","code: call()","code: option","code: path or file","verb follows","of follows","end follows"]
V=set("is are was were has have had can cannot could will would does do did must should may might".split())
def f(x,c,z): x0=x; x=x.lower(); xs=M.sing(x); hx=M.h[x]; return [0 if c else L((hx+1)/(M.X[x]+2)),0 if c else L((hx+M.X[x]+1)/(4*M.u[x]+20)),float(not c and bool(F2.AD.search(x))),float(not c and xs!=x),0 if c else L(hx+1),float(c),float(c and "(" in x0),float(c and x0.startswith("-")),float(c and bool(re.search(r"[/.]",x0))),float(z in V),float(z=="of"),float(not z[:1].isalpha())]
a=collections.Counter((c[0],c[3]) for c in C); print(len({c[4] for c in C}),"projects",a,"odds code vs word",round(a[1,True]/a[0,True]/(a[1,False]/a[0,False]),1))
for nm,S in(("all",C),("code",[c for c in C if c[3]]),("words",[c for c in C if not c[3]])): print(nm,end=": "); K.report([(c[0],c[1],c[1].lower(),c[3],c[4]) for c in S],np.array([f(c[1],c[3],c[7]) for c in S]),N)
print("nouns added after code:",collections.Counter(c[2] for c in C if c[0] and c[3]).most_common(30)); print("after words:",collections.Counter(c[2] for c in C if c[0] and not c[3]).most_common(40))
pickle.dump(C,open("vend/add.pkl","wb"))

random.seed(4); [print("  added" if c[0] else "  left ",c[6]) for S in([c for c in C if c[0] and c[3]],[c for c in C if not c[0] and c[3]],[c for c in C if c[0] and not c[3]]) for c in random.sample(S,8)]
