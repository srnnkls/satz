import pickle,re,collections,random,numpy as np
exec(open("uv.py").read().split('if __name__')[0].replace('"est.pkl"','"est2.pkl"'))
def okx(o,H,own):
    t,h,mn,c=o; x=t.rsplit(" ",1)[0]
    if h not in H: return False
    need=3 if own else 2   # a human project does not vouch for its own term
    if E.get((x,h),0)>=need or ("-" in x and E.get((x.split("-")[-1],h),0)>=need): return False
    i=c.lower().find("the "+t); a=c[i+4+len(t):]; b=c[:i]
    return not(re.match(r"s?\s*(?:[(:]|[—–]| is an? | are | means |, (?:an?|the|which|where|i\.e\.) )",a) or b.rstrip().endswith("("))
hum=lambda g:g in("human","praised"); N=collections.Counter((hum(x[0]),x[1]) for x in R if x[0] not in("gemini","codex"))
c=collections.Counter(); 
for x in R:
    if x[0] in("gemini","codex"): continue
    for h in {o[1] for o in x[4] if okx(o,set(ALL),hum(x[0]))}: c[h,hum(x[0]),x[1]]+=1
HD=sorted(h for h in ALL if c[h,False,True]>=2 and (c[h,False,True]/N[False,True])/((c[h,True,True]+.5)/N[True,True])>=4); print(len(HD)," ".join(f"{h}:{c[h,False,True]}/{c[h,True,True]}|{c[h,False,False]}/{c[h,True,False]}" for h in HD)); print("out:"," ".join(f"{h}:{c[h,False,True]}/{c[h,True,True]}|{c[h,False,False]}/{c[h,True,False]}" for h in ALL if h not in HD and sum(c[h,a,b] for a in(0,1) for b in(0,1))))
def share(H,lo=1):
    for g in G:
        D={s:[sum(okx(o,H,hum(g)) for o in x[4]) for x in R if x[0]==g and x[1]==s] for s in(True,False)}; print(f"{g} "+"/".join(f"{100*np.mean(np.array(D[s])>=lo):.1f}" for s in D),end="  ")
    print()
share(set(HD)); share(set(HD),2); pickle.dump(HD,open("heads.pkl","wb"))
random.seed(21); S=[(o,x[0]) for x in R if x[0] in("C5","C5.5") and not x[1] for o in x[4] if okx(o,set(HD),False)]; print(len(S))
for i,(o,g) in enumerate(random.sample(S,40)):
    t=re.sub(r"\s+"," ",o[3]); j=t.lower().find("the "+o[0]); print(i,g,f"[{o[0]}]",t[max(0,j-130):j+len(o[0])+70])
