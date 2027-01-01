import pickle,random,collections
P=pickle.load(open("parsed.pkl","rb")); P.update({k:v for k,v in pickle.load(open("parsed2.pkl","rb")).items() if k not in P}); random.seed(2)
def kids(T): 
    k=collections.defaultdict(list); [k[t[5]].append(i) for i,t in enumerate(T) if t[5]!=i]; return k
def rel(T):  # object relative without a relative word, subject a noun
    k=kids(T); o=[]
    for i,t in enumerate(T):
        if t[4]!="relcl": continue
        s=[j for j in k[i] if T[j][4] in("nsubj","nsubjpass")]
        if not s or any(T[j][1] in("that","which","who","whom","whose","where","when","why","what","how") for j in k[i]) or any(T[x][1] in("that","which","whose","whom","who","where","when") for j in k[i] for x in k[j]): continue
        if s[0]>t[5] : o.append("noun" if T[s[0]][2] in("NOUN","PROPN") else "pron")
    return o
def ap(T): 
    k=kids(T); return ["a" for i,t in enumerate(T) if t[4]=="ROOT" and t[2]=="NOUN" and any(T[j][4]=="appos" and any(T[x][4]=="det" for x in k[j]) for j in k[i])]
def bare(T): l=[t for t in T if t[2]!="PUNCT"]; return ["b"] if l and l[0][4]=="nsubj" and l[0][2]=="NOUN" else []
def vconj(T):
    k=kids(T); return ["c" for i,t in enumerate(T) if t[4]=="conj" and t[2] in("VERB","AUX") and any(T[j][4] in("nsubj","nsubjpass","expl") for j in k[i])]
def twoverb(T):
    k=kids(T); return ["d" for i,t in enumerate(T) if t[4]=="conj" and t[2] in("VERB","AUX") and not any(T[j][4] in("nsubj","nsubjpass","expl") for j in k[i])]
if __name__=="__main__":
    G=["dev-repo-human","dev-docs-human","test-repo-human","pair-human","pair-opus","dev-repo-opus4","dev-repo-opus5","test-repo-opus5","fresh-OpusFable5x","fresh-humanbefore2022","sb-dev-unquoted","sb-dev-quoted","sb-test-unquoted","sb-test-quoted"]
    print("per 1,000 words: relative without 'that', noun subject | pronoun subject | noun with an explaining noun | opens with a bare noun | clause joined with own subject | second verb, same subject")
    for g in G:
        w=sum(len(s[3]) for s in P[g])/1000; n=collections.Counter(x for s in P[g] for f in(rel,ap,bare,vconj,twoverb) for x in f(s[3])); print(f"{g:24s}"+" ".join(f"{n[x]/w:6.2f}" for x in("noun","pron","a","b","c","d")))
    def show(f,g,n,key=None):
        h=[s for s in P[g] if (key in f(s[3]) if key else f(s[3]))]; random.shuffle(h)
        for s in h[:n]: print("   ",g," ".join(t[0] for t in s[3])[:200])
    for g in("pair-opus",): show(ap,g,10)
    for g in("pair-opus","dev-repo-opus5"): show(rel,g,10,"noun")
    for g in("pair-opus",): show(bare,g,8)
