# one number from the tree: of the links between two content words, how many have no word that names them
import pickle,collections,numpy as np,sys,random; from sklearn.metrics import roc_auc_score
O=pickle.load(open("vend/syn1.pkl","rb")); G=("human","praised","proposal","gemini","C4","C5","C5.5","codex"); g=np.array([a[0] for a,S in O]); K=pickle.load(open("vend/gen3.pkl","rb"))[1]; k_=np.array([K[a[1]] for a,S in O])
REL={"that","which","who","whom","whose","where","when","why"}
def links(s):
    "yields (kind, marked?, i)"
    k=collections.defaultdict(list)
    for i,t in enumerate(s):
        if t[5]!=i: k[t[5]].append(i)
    for i,t in enumerate(s):
        d=t[4]; c=[s[j] for j in k[i]]
        if t[5]==i: continue
        if d=="prep" and any(x[4] in("pobj","pcomp") for x in c): yield("noun" if s[t[5]][2] in("NOUN","PROPN") else "verb",1,i,"prep")
        elif d=="compound" and t[2] in("NOUN","PROPN") and s[t[5]][2]=="NOUN": yield("noun",0,i,"compound")
        elif d=="poss" and t[2] in("NOUN","PROPN"): yield("noun",0,i,"possessive")
        elif d=="appos": yield("noun",0,i,"apposition")
        elif d=="npadvmod": yield("noun",0,i,"npadvmod")
        elif d=="relcl": m=any(s[j][1] in REL for j in range(min([i]+k[i]),i)) ; yield("noun",int(m),i,"relative clause")
        elif d=="acl": m=any(x[4]=="aux" and x[1]=="to" for x in c); yield("noun",int(m),i,"participle" if not m else "to after noun")
        elif d=="advcl": m=any(x[4]=="mark" or x[1] in REL for x in c) or any(x[4]=="aux" and x[1]=="to" for x in c); yield("clause",int(m),i,"adverbial clause")
        elif d=="xcomp" and t[2] in("VERB","AUX"): m=any(x[1]=="to" for x in c); yield("clause",int(m),i,"to after verb" if m else "xcomp bare")
        elif d=="ccomp": m=any(x[4]=="mark" or x[1] in REL|{"what","how","whether"} for x in c); yield("clause",int(m),i,"clause as object")
        elif d in("conj","parataxis"):
            h=s[t[5]]; m=any(x[4]=="cc" for x in [s[j] for j in k[t[5]]]+c)
            if t[2] in("VERB","AUX") and h[2] in("VERB","AUX"): yield("clause",int(m),i,"joined clause")
R=[]
for a,S in O:
    c=collections.Counter(); n=sum(map(len,S))
    for s in S:
        for kd,m,i,nm in links(s): c[kd,m]+=1; c[nm,m]+=1; c["all",m]+=1
    R.append((c,n))
def idx(k): return np.array([(c[k,0]+1)/(c[k,0]+c[k,1]+2) for c,n in R])
def show(name,v,neg="proposal"):
    print(f"{name:34s}"+" ".join(f"{q} {np.mean(v[g==q]):.3f}" for q in G)); print(" "*12+"AUC against human "+" ".join(f"{q} {roc_auc_score(np.r_[np.zeros((g=='human').sum()),np.ones((g==q).sum())],np.r_[v[g=='human'],v[g==q]]):.2f}" for q in G[1:])+" | against proposals "+" ".join(f"{q} {roc_auc_score(np.r_[np.zeros((g==neg).sum()),np.ones((g==q).sum())],np.r_[v[g==neg],v[g==q]]):.2f}" for q in G if q!=neg))
if __name__=="__main__":
    for k in("all","noun","verb","clause"):
        if k!="verb": show(f"links without a word, {k}",idx(k))
    v=idx("all"); 
    for kk in("plan","guide","other"): print("  ",kk," ".join(f"{q} {v[(g==q)&(k_==kk)].mean():.3f}" for q in G if ((g==q)&(k_==kk)).sum()>=12))
    c=max(np.quantile(v[g==q],.98) for q in("human","praised","proposal")); print(f"   above {c:.2f}:"," ".join(f"{q} {100*np.mean(v[g==q]>c):.0f}%" for q in G))
    print("per 1,000 words, by kind (named / not named):")
    for nm in("prep","to after noun","relative clause","compound","possessive","apposition","participle","to after verb","adverbial clause","clause as object","joined clause"): print(f"   {nm:18s}"+" ".join(f"{q} {np.mean([1000*c[nm,1]/n for (c,n),x in zip(R,g) if x==q]):.1f}/{np.mean([1000*c[nm,0]/n for (c,n),x in zip(R,g) if x==q]):.1f}" for q in G))
