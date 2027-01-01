# three checks of the share of unnamed links: pairs from one brief, readers' quotes, professional edits
import pickle,collections,math,sys,io,contextlib,numpy as np; sys.path.insert(0,"vend"); from scipy.stats import wilcoxon,mannwhitneyu; from sklearn.metrics import roc_auc_score
with contextlib.redirect_stdout(io.StringIO()): import syn3 as Y
P=pickle.load(open("gram/parsed.pkl","rb")); P2=pickle.load(open("gram/parsed2.pkl","rb")); P.update({k:v for k,v in P2.items() if k not in P})
low=lambda s:[(a,b.lower(),c,d,e,(h if h<len(s) else i)) for i,(a,b,c,d,e,h) in enumerate(s)]
def L(s): return [(nm,m,kd) for kd,m,i,nm in Y.links(low(s))]
def docs(g): D=collections.defaultdict(list); [D[x[0]].append(x[3]) for x in P[g]]; return D
SK={"all":lambda nm,kd:True,"without apposition":lambda nm,kd:nm!="apposition","nouns":lambda nm,kd:kd=="noun","nouns without apposition":lambda nm,kd:kd=="noun" and nm!="apposition","clauses":lambda nm,kd:kd=="clause"}
def ix(ls,f): u=sum(1 for nm,m,kd in ls if f(nm,kd) and not m); n=sum(1 for nm,m,kd in ls if f(nm,kd)); return (u+1)/(n+2)
print("== pairs from one brief")
A={d:[x for s in S for x in L(s)] for d,S in docs("pair-human").items()}; B={d:[x for s in S for x in L(s)] for d,S in docs("pair-opus").items()}
for k,f in SK.items():
    a=[ix(v,f) for v in A.values()]; b=[ix(v,f) for v in B.values()]; co=sorted(set(A)&set(B)); print(f"  {k:26s} human {np.mean(a):.3f} Opus {np.mean(b):.3f} AUC {roc_auc_score([0]*len(a)+[1]*len(b),a+b):.2f} | same brief, Opus higher in {sum(ix(B[d],f)>ix(A[d],f) for d in co)} of {len(co)}, p={wilcoxon([ix(B[d],f)-ix(A[d],f) for d in co]).pvalue:.4f}")
print("== professional edits of AI drafts (before -> after)")
for h in("dev","test"):
    X,Z=docs(f"lampnf-{h}-pre"),docs(f"lampnf-{h}-post"); co=sorted(set(X)&set(Z)); X={d:[x for s in X[d] for x in L(s)] for d in co}; Z={d:[x for s in Z[d] for x in L(s)] for d in co}
    for k,f in SK.items(): d=np.array([ix(Z[c],f)-ix(X[c],f) for c in co]); d0=d[d!=0]; print(f"  {h:5s}{k:26s} {np.mean([ix(X[c],f) for c in co]):.3f} -> {np.mean([ix(Z[c],f) for c in co]):.3f} | down {np.sum(d<0)} up {np.sum(d>0)} p={wilcoxon(d0).pvalue:.3f}")
print("== sentences readers quoted as bad against the others, same length")
def mh(Q,U,t):
    st=collections.defaultdict(lambda:[0,0,0,0])
    for S,o in((Q,0),(U,1)):
        for s in S: n=sum(x[2]!="PUNCT" for x in s); st[min(n//5,8)][o+(0 if t(s) else 2)]+=1
    n=d=v1=v2=v3=0
    for a,b,c,e in st.values():
        N=a+b+c+e; n+=a*e/N; d+=b*c/N; p,q,r,s=(a+e)/N,(b+c)/N,a*e/N,b*c/N; v1+=p*r; v2+=p*s+q*r; v3+=q*s
    return n/d,math.log(n/d)/math.sqrt(v1/(2*n*n)+v2/(2*n*d)+v3/(2*d*d)),sum(x[0]+x[1] for x in st.values())
Q=[x[3] for h in("dev","test") for x in P[f"sb-{h}-quoted"]]; U=[x[3] for h in("dev","test") for x in P[f"sb-{h}-unquoted"]]; print("  ",len(Q),"quoted",len(U),"others")
T={f"{k}: more than half unnamed":(lambda s,f=f:(lambda l:len(l)>=2 and sum(1-m for m in l)>len(l)/2)([m for nm,m,kd in L(s) if f(nm,kd)])) for k,f in SK.items()}
for nm0 in("compound","possessive","apposition","participle","prep","relative clause","clause as object","joined clause","adverbial clause","to after verb"):
    for m0 in(0,1): T[f"{nm0} {'named' if m0 else 'unnamed'}"]=lambda s,a=nm0,b=m0:any(nm==a and m==b for nm,m,kd in L(s))
for k,t in T.items():
    try: o,z,n=mh(Q,U,t)
    except ZeroDivisionError: continue
    if n>=40: print(f"  {k:46s} OR {o:.2f} z={z:5.1f} n={n}")
