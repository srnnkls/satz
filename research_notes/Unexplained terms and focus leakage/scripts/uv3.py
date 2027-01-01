exec(open("uv2.py").read().split("HD=sorted")[0].split("c=collections.Counter(); ")[0])
HD=set("budget ceiling contract envelope floor gate guard harness invariant lane ledger oracle posture probe rail receipt rung seam shape surface sweep tier trap verdict".split())
def share(H,lo=1):
    for g in G:
        D={s:[sum(okx(o,H,hum(g)) for o in x[4]) for x in R if x[0]==g and x[1]==s] for s in(True,False)}; print(f"{g} "+"/".join(f"{100*np.mean(np.array(D[s])>=lo):.1f}" for s in D),end="  ")
    print()
share(HD); share(HD,2)
random.seed(21); H0=set(pickle.load(open("heads.pkl","rb"))); S=[o for x in R if x[0] in("C5","C5.5") and not x[1] for o in x[4] if okx(o,H0,False)]; seen={o[3] for o in random.sample(S,40)}
random.seed(33); S=[(o,x[0]) for x in R if x[0] in("C4","C5","C5.5") for o in x[4] if okx(o,HD,False) and o[3] not in seen]; print(len(S)); print({h:n for h,n in collections.Counter(o[1] for o,_ in S).most_common()})
for i,(o,g) in enumerate(random.sample(S,40)):
    t=re.sub(r"\s+"," ",o[3]); j=t.lower().find("the "+o[0]); print(i,g,f"[{o[0]}]",t[max(0,j-130):j+len(o[0])+70])
print("## human"); S=[(o,x[0]) for x in R if hum(x[0]) for o in x[4] if okx(o,HD,True)]; print(len(S)); [print(g,o[0],end=" | ") for o,g in S]
# essays: how often readers quote sentences with "the X noun" that is not established, against sentences as long
import pandas as pd; d=pd.concat([pd.read_pickle(f"../gram/sb_{h}.pkl") for h in("dev","test")]); b=(d.w//6).clip(upper=6); C=re.compile(r"\b[Tt]he ((?:[a-z]+-)*[a-z]+) ([a-z]+?)s?\b(?= |[.,;])")
m=d.t.map(lambda t:any(y in HD and E.get((x,y),0)<2 for x,y in C.findall(t))); base=d.q[~m].groupby(b[~m]).mean(); print("\nessays n",m.sum(),f"quoted {100*d.q[m].mean():.1f}% others {100*b[m].map(base).mean():.1f}%")
