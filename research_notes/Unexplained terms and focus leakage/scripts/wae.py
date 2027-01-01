# single words that Wikipedia editors cut or added after another word, with the word before and after: one pass over a parquet file
import sys,re,collections,pickle,pyarrow.parquet as pq
f,out=sys.argv[1:3]; C=collections.Counter(); EX=collections.defaultdict(list); n=0
W=re.compile(r"[a-z]{3,}"); X=re.compile(r"([A-Za-z-]+)$"); Z=re.compile(r"^\s*([A-Za-z'-]+|[^\sA-Za-z])")
for rb in pq.ParquetFile(f).iter_batches(columns=["base_sentence","phrase","edited_sentence"],batch_size=50000):
    d=rb.to_pydict()
    for b,p,e in zip(d["base_sentence"],d["phrase"],d["edited_sentence"]):
        n+=1; p=(p or "").strip()
        if not W.fullmatch(p): continue
        long,short=(b,e) if len(b)>=len(e) else (e,b); i=0; m=min(len(long),len(short))
        while i<m and long[i]==short[i]: i+=1
        k=long.rfind(p,max(0,i-len(p)-1),i+len(p)+2)
        if k<1: continue
        x=X.search(long[:k].rstrip()); z=Z.search(long[k+len(p):])
        if not x: continue
        x=x[1]; z=z[1] if z else "."; C[x,p,z.lower()]+=1
        L=EX[p]
        if len(L)<400: L.append((x,long[max(0,k-90):k+len(p)+50]))
pickle.dump((n,C,dict(EX)),open(out,"wb")); print(f.split("/")[-1],n,sum(C.values()))
