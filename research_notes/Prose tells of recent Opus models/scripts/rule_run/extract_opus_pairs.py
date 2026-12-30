# usage: run in the directory holding sd_test, sd_val and sd_train.parquet (the three splits of slop-detect-dataset-v6) and si.parquet (slop-index outputs); writes sd_opus.pkl
import pyarrow.parquet as pq,pyarrow.compute as pc,pyarrow as pa,collections
import statistics as st
rows=[];hum={}
for f in ("sd_test","sd_val","sd_train"):
    t=pq.read_table(f+".parquet",columns=["doc_id","dataset_id","kind","model","words","text","style"])
    if f=="sd_test": print(t.schema)
    o=t.filter(pc.equal(pc.cast(t["model"],pa.string()),"claude-opus-5-5")).to_pylist(); rows+=o; ids=set(x["doc_id"] for x in o)
    h=t.filter(pc.and_(pc.equal(pc.cast(t["model"],pa.string()),""),pc.is_in(t["doc_id"],pa.array(list(ids))))).to_pylist()
    for x in h: hum[x["doc_id"]]=x
import pickle; pickle.dump((rows,hum),open("sd_opus.pkl","wb"))
print(len(rows),len(hum),collections.Counter(x["kind"] for x in rows))
for d,c in collections.Counter(x["dataset_id"] for x in rows).most_common():
    m=[x for x in rows if x["dataset_id"]==d and str(x["kind"]) in("1","mirror")]
    print(d,c,"mirrors",len(m),"median words opus",st.median([x["words"] for x in m]) if m else None,"human",st.median([hum[x["doc_id"]]["words"] for x in m if x["doc_id"] in hum]) if m else None,"both>=300",sum(x["words"]>=300 and hum.get(x["doc_id"],{"words":0})["words"]>=300 for x in m))
s=pq.read_table("si.parquet",columns=["model","domain","text"]).to_pylist()
print({k:v for k,v in collections.Counter((x["model"],x["domain"]) for x in s if "opus" in x["model"]).items()})
e=[len(x["text"].split()) for x in s if x["model"]=="claude-opus-5.5" and x["domain"]=="essay"]; print("essay median words",st.median(e),"n>=300",sum(w>=300 for w in e))
