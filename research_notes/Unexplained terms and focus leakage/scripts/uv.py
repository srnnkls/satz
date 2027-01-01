# variants of unexplained-term: share of documents with one or more, and terms per 1,000 words, by half
import pickle,re,collections,random,sys,numpy as np
R=pickle.load(open("ut.pkl","rb")); E=pickle.load(open("est.pkl","rb")); K=collections.Counter()
for (x,h),n in E.items(): K[h]+=n>=2
ALL=sorted({h for _,h in E}); EST={(x,h) for (x,h),n in E.items() if n>=2}; RARE={h for h in ALL if K[h]<=14}
COM={"path","pass","layer","loop","route","window","mechanism","contract","surface","story","side","mode","flow","policy","slice","shape","hook","frame","core","edge"}
def ok(o,H,est=True,modnew=False):
    t,h,mn,c=o
    if h not in H or (modnew and not mn): return False
    x=t.rsplit(" ",1)[0]
    if est and ((x,h) in EST or (x.split("-")[-1],h) in EST): return False
    i=c.lower().find("the "+t); a=c[i+4+len(t):]; b=c[:i]
    return not(re.match(r"s?\s*(?:[(:]|[—–]| is an? | are | means |, (?:an?|the|which|where|i\.e\.) )",a) or b.rstrip().endswith("(") or x.endswith(("ing","ly","ed")) and False)
G=["human","praised","C4","C5","C5.5","gemini","codex"]
def line(n,H,**k):
    out=[]
    for g in G:
        v=[]
        for s in(True,False): D=[sum(ok(o,H,**k) for o in x[4]) for x in R if x[0]==g and x[1]==s]; v.append(100*np.mean(np.array(D)>0))
        out.append(f"{g} {v[0]:.1f}/{v[1]:.1f}")
    print(f"{n:28s}"," ".join(out))
if __name__=="__main__":
    line("all nouns, no list",set(ALL),est=False); line("all nouns",set(ALL)); line("all, modifier new",set(ALL),modnew=True); line("rare nouns",RARE); line("rare, modifier new",RARE,modnew=True); line("rare + contract surface",RARE|{"contract","surface","story"}); line("common nouns only",set(ALL)-RARE)
    print("rare:",sorted(RARE)); c=collections.Counter((o[1],x[0] in("human","praised")) for x in R if x[1] for o in x[4] if ok(o,set(ALL))); print(" ".join(f"{h}:{c[h,False]}/{c[h,True]}" for h in sorted(ALL,key=lambda h:-c[h,False]) if c[h,False]))
