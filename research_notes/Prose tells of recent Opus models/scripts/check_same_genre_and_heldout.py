# usage: <load-bearing repo>/data/days
# Test 1: density score, Claude PRs vs human PRs of 2025 Q1, same cleaning, one PR per author, length-matched bins.
# Test 2: words picked on half the authors (log-odds vs human half A), scored on the other half.
import os,sys,glob,re,collections,random,math,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from practitioner_plain_verb_density import R,clean,auc
from multiprocessing import Pool
W=re.compile(r"[a-z][a-z'’-]*")
def one(f):
    m=f[-16:-9]; out=[]
    for l in open(f,encoding="utf-8"):
        r=json.loads(l) if l.strip() else {}
        b=r.get("body") or ""; a=r.get("author") or ""
        if "[bot]" in a or re.search(r"(?i)dependabot|renovate|snyk|<summary>Release notes",b): continue
        cc=bool(re.search(r"Generated with \[?Claude Code|claude\.com/claude-code|claude\.ai/code|co-authored-by: *claude",b,re.I))
        if m<="2025-03":
            if cc or re.search(r"(?i)copilot|cursor|devin|\bgpt|coderabbit",b): continue
            g="human"
        else:
            if not cc: continue
            mods={x[0].title()+" "+x[1].replace("-",".") for x in re.findall(r"(?i)Claude[ -](Opus|Fable)[ -](\d(?:[.-]\d)?)(?!\d)",b)}
            if len(mods)!=1: continue
            g=mods.pop()
        t=clean(b); ws=W.findall(t.lower()); n=len(ws)
        if n<100 or sum(w in("the","a","to","is","and","of","in") for w in ws)/n<.08: continue
        c={k:1000*len(R[k].findall(t))/n for k in("verbs","absolutes","so_clause")}
        out.append((g,a,n,sum(c.values()),c["verbs"],collections.Counter(ws)))
    return out
def rep(name,p,h):
    s=sorted(h); th=s[int(.99*len(s))]
    print(f"  {name:22s} AUC {auc(p,h):.3f}  TPR@1%FP {sum(x>th for x in p)/len(p):.2f}  (n={len(p)}/{len(h)}, p99={th:.1f})")
if __name__=="__main__":
    fs=[f for f in sorted(glob.glob(sys.argv[1]+"/*.jsonl")) if f[-16:-9]<="2025-03" or f[-16:-9]>="2026-02"]
    G=collections.defaultdict(dict); random.seed(5)
    with Pool(4) as p:
        for o in p.imap(one,fs,8):
            for g,a,*x in o: G[g].setdefault(a,x)
    H=list(G["human"].items()); random.shuffle(H); print({g:len(v) for g,v in G.items()})
    bin_=lambda n:0 if n<150 else 1 if n<250 else 2 if n<400 else 3
    hb=collections.defaultdict(list)
    for a,x in H: hb[bin_(x[0])].append(x)
    print("human PRs per length bin",{k:len(v) for k,v in sorted(hb.items())})
    for g in("Opus 4.6","Opus 4.7","Opus 4.8","Opus 5","Opus 5.5","Opus 5.6"):
        P=list(G[g].values()); 
        if len(P)<20: print(g,"too few",len(P)); continue
        print(g); rep("combo, all human PRs",[x[1] for x in P],[x[1] for _,x in H]); rep("verbs only",[x[2] for x in P],[x[2] for _,x in H])
        cnt=collections.Counter(bin_(x[0]) for x in P); m=min(len(hb[b])/c for b,c in cnt.items())
        hm=[x for b,c in cnt.items() for x in hb[b][:int(m*c)]]; rep("combo, length-matched",[x[1] for x in P],[x[1] for x in hm])
    # Test 2
    A,B=H[:len(H)//2],H[len(H)//2:]
    for g in("Opus 5","Opus 5.5"):
        P=list(G[g].items()); random.shuffle(P); res=[]
        for tr,te in((P[:len(P)//2],P[len(P)//2:]),(P[len(P)//2:],P[:len(P)//2])):
            df=collections.Counter(w for _,x in tr for w in x[3]); hf=collections.Counter(w for _,x in A for w in x[3])
            sc={w:math.log((c+.5)/(len(tr)+1))-math.log((hf[w]+.5)/(len(A)+1)) for w,c in df.items() if c>=.1*len(tr) and not re.search(r"claude|opus|fable|sonnet|anthropic|session|generated|code|trailer",w)}
            L=sorted(sc,key=sc.get,reverse=True)[:25]
            f=lambda x:1000*sum(x[3][w] for w in L)/x[0]
            res.append(L); print(g,"held-out authors"); rep("25 data-picked words",[f(x) for _,x in te],[f(x) for _,x in B])
            o="Opus 5.5" if g=="Opus 5" else "Opus 5"; rep(f"  same words on {o}",[f(x) for x in G[o].values()],[f(x) for _,x in B])
        print("   in both halves:"," ".join(sorted(set(res[0])&set(res[1]))))
