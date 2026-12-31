# features of the new repository documents; the test half is counted but not scored until the model is final
from feat import *
V=pickle.load(open("feat.pkl","rb"))[0]
if __name__=="__main__":
    D=load("newq/*.n.json"); o={}
    with ProcessPoolExecutor(4) as e:
        for g,L in D.items(): o[g]=([r[0] for r in L],np.array([r[1] for r in L],float),sp.vstack(list(e.map(vec,[(V,[r[2] for r in L[i:i+500]]) for i in range(0,len(L),500)]))).tocsr())
    pickle.dump(o,open("new.pkl","wb")); print({g:len(m[0]) for g,m in o.items()})
