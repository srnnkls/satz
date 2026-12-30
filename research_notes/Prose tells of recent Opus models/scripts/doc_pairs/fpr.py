import collections
from docs_common import *
v,c,lim=pickle.load(open("claude.pkl","rb")); s=lambda t:c.decision_function(v.transform([nq(z) for z in t])); G=collections.defaultdict(list)
for k,f,t in D:
    p=prose(t)
    if L(p)>=100 and not re.search(r"copyright|licen[cs]e|authors|0000",f,re.I): G[k.replace("page of the ","").replace(" documentation"," docs")].append((window(p),f))
A=[]; print("human documentation, middle 300 prose words: n, flagged, median score (limit %.2f)"%lim)
for k,g in sorted(G.items(),key=lambda z:-len(z[1])):
    z=s([x for x,_ in g]); A+=list(zip(z,[f for _,f in g])); print(f"  {k[:36]:36s} {len(g):4d} {np.mean(z>lim):.3f} {np.median(z):.2f}")
z=np.array([a for a,_ in A]); print("all",len(z),"flagged",round(float(np.mean(z>lim)),4),"99th pct",round(float(np.quantile(z,.99)),2)); print("highest:",[(round(a,2),os.path.basename(f)) for a,f in sorted(A,reverse=True)[:8]]); pickle.dump(z,open("human_docs_scores.pkl","wb"))
