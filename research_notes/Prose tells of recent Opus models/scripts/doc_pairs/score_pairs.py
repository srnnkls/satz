# pairs with both sides only; every score's limit was fixed on held-out human texts of other genres before these documents existed
import collections,subprocess
from docs_common import *
B={b["id"]:b for b in json.load(open("briefs.json"))}; ids=[i for i in sorted(B) if os.path.exists(f"pairs/opus/{i}.md")]
rd=lambda s,i:prose(open(f"pairs/{s}/{i}.md",errors="replace").read()); O=[rd("opus",i) for i in ids]; H=[rd("human",i) for i in ids]
print("pairs",len(ids),"| prose words, median: Opus",np.median([L(t) for t in O]),"human",np.median([L(t) for t in H])); hd=[(f,window(prose(t))) for k,f,t in D]; src={os.path.realpath(B[i]["src"]) for i in ids}; hd=[x for f,x in hd if L(x)>=100 and os.path.realpath(f) not in src]
def grams(t,n=8): w=re.findall(r"[a-z0-9']+",t.lower()); return [tuple(w[i:i+n]) for i in range(len(w)-n+1)]
def cov(o,h):
    # share of the Opus words that lie in a run of 8 or more words also found in the original
    g=set(grams(h)); w=re.findall(r"[a-z0-9']+",o.lower()); m=np.zeros(len(w),bool)
    for i,x in enumerate(grams(o)):
        if x in g: m[i:i+8]=True
    return m.mean() if len(w) else 0
C=np.array([cov(o,h) for o,h in zip(O,H)]); print("copied from the original (runs of 8+ words): median %.2f, over 10%%: %d of %d"%(np.median(C),sum(C>.1),len(C)),[(i,round(float(x),2)) for i,x in zip(ids,C) if x>.1])
def auc(p,n): n=np.sort(n); return np.mean((np.searchsorted(n,p,"left")+np.searchsorted(n,p,"right"))/2/len(n))
rng=np.random.default_rng(0)
for name,f in(("Haiku-heavy Claude score","claude.pkl"),("Opus+Sonnet","mix_1.pkl"),("Haiku large","mix_2.pkl"),("Haiku large + Opus+Sonnet x3","mix_3.pkl")):
    v,c,lim=pickle.load(open(f,"rb")); s=lambda t:c.decision_function(v.transform([nq(z) for z in t])); o,h,w,d=s(O),s(H),s([window(t) for t in O]),s(hd); l1=np.quantile(d,.99); k=np.mean(o>lim); ci=np.quantile([np.mean(rng.choice(o,len(o))>lim) for _ in range(2000)],[.025,.975])
    print(f"{name:30s} Opus docs flagged {k:.2f} [{ci[0]:.2f}, {ci[1]:.2f}] | own human originals {np.mean(h>lim):.2f} | Opus above its original {np.mean(o>h):.2f} | AUC vs {len(d)} human docs, same length {auc(w,d):.3f}, caught at 1% of human docs {np.mean(w>l1):.2f}")
    cl=C<=.1; print(f"      without copied ones (n={cl.sum()}): flagged {np.mean(o[cl]>lim):.2f}, caught at 1% of human docs {np.mean(w[cl]>l1):.2f}, above original {np.mean(o[cl]>h[cl]):.2f}")
    if f=="claude.pkl":
        g=collections.defaultdict(list)
        for i,a in zip(ids,o): g[B[i]["type"].split(" for ")[0].split(" (")[0].replace("page of the ","")[:20] if "page" not in B[i]["type"] else "manual page"].append(a>lim)
        print("   by kind",{k:f"{sum(x)}/{len(x)}" for k,x in g.items()}); print("   missed:",[(i,B[i]["title"][:34],round(float(a),2)) for i,a in zip(ids,o) if a<=lim])
