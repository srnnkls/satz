# grammar shapes from the parses: a verb or noun with the order of its dependents, and head-child pairs; rates per 1,000 sentences
import pickle,collections,sys,os,numpy as np,pandas as pd,multiprocessing as mp
def feats(T):
    k=collections.defaultdict(list); [k[t[5]].append(i) for i,t in enumerate(T) if t[5]!=i]; o=set()
    for i,t in enumerate(T):
        h=T[t[5]] if t[5]!=i else None; up=h[4] if h else "-"; me=f"{t[4]}:{t[2]}"
        o.add(f"1 {up}>{me}")
        c=[(j,T[j][4]) for j in k[i] if T[j][4] not in("punct","det","aux","auxpass","case","compound","amod","nummod","neg","advmod","poss","dep","meta")]
        if c: o.add(f"2 {me}["+" ".join(d if j<i else "_"+d for j,d in c)[:60]+"]")
        full=[(j,T[j][4]) for j in k[i] if T[j][4] not in("punct",)]
        if t[2] in("NOUN","PROPN") and full: o.add(f"3 {t[4]}:N["+" ".join(d if j<i else "_"+d for j,d in full)[:60]+"]")
        if h and h[5]!=t[5]: o.add(f"4 {T[h[5]][4] if h[5]!=t[5] else '-'}>{up}>{t[4]}")
        if h and t[4] in("conj","relcl","advcl","ccomp","acl","appos","pcomp","parataxis"):
            s=[T[j][4] for j in k[i]]; o.add(f"5 {up}>{t[4]}:{t[2]}"+(" +subj" if any(x.startswith("nsubj") for x in s) else "")+(" +mark" if "mark" in s else "")+(" end" if max([i]+k[i])>=len(T)-3 else ""))
    l=[t for t in T if t[2]!="PUNCT"]
    if l: o.add(f"6 last:{l[-1][4]}:{l[-1][2]}"); o.add(f"6 first:{l[0][4]}:{l[0][2]}"); o.add(f"7 last:{l[-1][1] if l[-1][2] in('PRON','ADV','AUX','ADP','DET','PART') else l[-1][2]}")
    return o
def one(a): return a[0],collections.Counter(f for s in a[1] for f in feats(s[3])),len({s[0] for s in a[1]}),len(a[1]),collections.Counter(f for d,f in {(s[0],f) for s in a[1] for f in feats(s[3])})
if __name__=="__main__":
    P=pickle.load(open("parsed.pkl","rb")); 
    try: P.update({k:v for k,v in pickle.load(open("parsed2.pkl","rb")).items() if k not in P})
    except FileNotFoundError: pass
    for g,v in P.items(): print(g,len(v),end="; ")
    print()
    C={"o5":["dev-repo-opus5"],"human":["dev-repo-human","dev-docs-human"],"praised":[g for g in P if g[:2]=="p-"],"o4":["dev-repo-opus4"],"ph":["human","pair-human"],"po":["opus","pair-opus"]}
    J=[(c,P[g][i:i+1500]) for c,gs in C.items() for g in gs if g in P for i in range(0,len(P[g]),1500)]
    R={c:[collections.Counter(),0,0,collections.Counter()] for c in C}
    with mp.Pool(4) as p:
        for c,x,d,n,dc in p.imap_unordered(one,J): R[c][0].update(x); R[c][1]+=d; R[c][2]+=n; R[c][3].update(dc)
    T=pd.DataFrame({c:{f:1000*v/max(r[2],1) for f,v in r[0].items()} for c,r in R.items()}).fillna(0); T["lift"]=(T.o5+.5)/(np.maximum(T.human,T.praised)+.5); T["pl"]=(T.po+1)/(T.ph+1); T=T[T.o5>=4]; T.to_pickle("depmine.pkl")
    pd.set_option("display.width",200); U=T[(T.lift>=1.7)&(T.pl>=1.5)].sort_values("lift",ascending=False); print(len(T),len(U)); print(U.head(90).round(1).to_string())
