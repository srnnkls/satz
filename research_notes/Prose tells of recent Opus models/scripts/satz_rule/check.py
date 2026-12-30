import json,glob,os,re,pickle,collections,numpy as np,scipy.sparse as sp
X,n,V,model,genre,M,names=pickle.load(open("feat.pkl","rb")); pos={w:i for i,w in enumerate(V)}; v,W=pickle.load(open("final_0.pkl","rb"))[400]; idx=[pos[w] for w in v]
got=collections.defaultdict(dict)
for f in glob.glob("lint/*.json"):
    g=re.sub(r"_\d+$","",os.path.basename(f)[:-5]); 
    for x in json.load(open(f)): got[g][os.path.basename(x["path"])]=(x["values"]["@score"],x["values"]["@words"])
C=json.load(open("copied.json")); GEN=["ccnews","gutenberg","medium","writingprompts","xsum","arxiv","reddit","hn","linkedin","se","amazon"]
D=[]; res={}
for g,(A,m) in M.items():
    s=np.asarray((sp.diags(1000/np.maximum(m,1))@A)[:,idx]@W).ravel(); py={os.path.basename(p):(a,b) for p,a,b in zip(names[g],s,m)}
    want={p for p,(a,b) in py.items() if b>=300}; have=set(got[g]); D+=[abs(got[g][p][0]-py[p][0]) for p in want&have]
    if want!=have: print("differs",g,len(want-have),len(have-want))
    res[g]=np.array([got[g][p][0] for p in sorted(have)])
print("files",len(D),"largest difference",max(D),"over 0.01:",sum(d>.01 for d in D))
for T in(0,10,20,30,45): print("max",T,"|"," ".join(f"{g} {np.mean(r>T):.3f}" for g,r in sorted(res.items())))
print("n"," ".join(f"{g} {len(r)}" for g,r in sorted(res.items())))
h=collections.defaultdict(list); [h[GEN[int(p[:-3])//400]].append(x[0]) for p,x in got["held"].items()]; print("held by genre at 20",{g:(f"{np.mean(np.array(x)>20):.3f}",len(x)) for g,x in h.items()})
k=collections.defaultdict(list); [k[C[p[:2]]>.1].append(x[0]) for p,x in got["pairs-opus"].items()]; print("Opus docs at 20",{("copied" if a else "not copied"):(f"{np.mean(np.array(x)>20):.2f}",len(x)) for a,x in k.items()})
fl=[x for g in got for x in got[g].values() if x[0]>20]; print("flagged",len(fl),"with no named word",sum(not x[1] for x in fl),"named words, median and most",np.median([len(x[1].split(", ")) for x in fl]),max(len(x[1].split(", ")) for x in fl))
