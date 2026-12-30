from feats import *
from sklearn.feature_extraction.text import CountVectorizer
from concurrent.futures import ProcessPoolExecutor
import pandas as pd,os
G=pickle.load(open("sent.pkl","rb")); rows=pickle.load(open("train_rows.pkl","rb")); ix=lambda p:int(os.path.basename(p)[:-3])
for g in("train-ai","train-human"): G[g]=sorted(G[g],key=lambda r:ix(r[0]))
def part(a): return [doc(s) for _,_,s in a]
def alld(g):
    x=G[g]; k=max(1,len(x)//4+1)
    with ProcessPoolExecutor(4) as e: return [d for o in e.map(part,[x[i:i+k] for i in range(0,len(x),k)]) for d in o]
tr={g:alld(g) for g in("train-ai","train-human")}
v=CountVectorizer(analyzer=lambda d:d,min_df=150,max_features=12000,dtype=np.float32); X=v.fit_transform(tr["train-ai"]+tr["train-human"]); V=v.get_feature_names_out(); del tr
n=lambda g:np.array([r[1] for r in G[g]],float)
M={g:(v.transform(alld(g)),n(g)) for g in G if not g.startswith("train")}
pickle.dump((X,np.r_[n("train-ai"),n("train-human")],V,[r[1] for r in rows],[r[2] for r in rows],M,{g:[r[0] for r in G[g]] for g in M}),open("feat.pkl","wb")); print(X.shape)
