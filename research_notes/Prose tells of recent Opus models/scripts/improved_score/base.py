from common import *
print({g:(A.shape[0],int((m>=300).sum())) for g,(A,m) in G.items()})
v,W=pickle.load(open("../rule/final_0.pkl","rb"))[400]; W=np.array(list(map(float,W))); pos={w:i for i,w in enumerate(V)}; miss=[w for w in v if w not in pos]; print("rule words outside the new vocabulary",miss); idx=[pos[w] for w in v if w in pos]; w=np.array([x for a,x in zip(v,W) if a in pos])
s=lambda A,m:np.asarray(rate(A,m)[:,idx]@w).ravel()
header(); report(s,"current rule")
print("at 20:",{g:round(100*float(np.mean(s(*cut(g,300))>20)),1) for g in HUM+SHOW if g in G})
report(s,"current, 100-300 words",100,300)
