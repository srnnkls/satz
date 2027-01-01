# the model of cut against kept nouns, with the better properties; and by noun which are cut most
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,pickle,collections,numpy as np; sys.path.insert(0,"vend"); import keep as K,nmod as M,feat2 as F2
C=[c for f in sys.argv[1:] for c in K.cases(f)]; seen=set(); D=[]
for c in C:
    k=(c[4],c[1].lower(),c[2],c[0])
    if k not in seen and not (c[2].endswith("ed") or c[2].endswith("ing")): seen.add(k); D.append(c)
C=D; A=[F2.f2(c[1],c[2],c[3]) for c in C]; print(len({c[4] for c in C}),"projects",len({c[5] for c in C}),"passages")
W=[i for i,c in enumerate(C) if not c[3]]; w,out=K.report([C[i] for i in W],np.array([A[i][:12] for i in W]),F2.N2)
cu=collections.Counter(M.sing(c[2]) for c in C if c[0]); ke=collections.Counter(M.sing(c[2]) for c in C if not c[0]); print("cut/kept:"," ".join(f"{y}:{a}/{ke[y]}" for y,a in cu.most_common(70)))
pickle.dump((C,A),open("vend/k2.pkl","wb"))
