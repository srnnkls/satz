# which skeletons are new: hits outside the sentences that existing rules report; reader odds; pairs; grouped by shared sentences
import pickle,re,sys,os,json,subprocess,collections,random,numpy as np,pandas as pd,multiprocessing as mp
from mine import grams,skel; S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; sys.path.insert(0,S+"praise"); cwd=os.getcwd(); os.chdir(S+"praise"); from cand import groups; os.chdir(cwd)
T=pd.read_pickle("mine.pkl"); C=T[(T.lift>=5)&(T.o5_d>=7)&(T.praised_r<=T.o5_r/3)]; cs=set(C.index); print("candidates",len(cs))
def g1(t): return grams(t)&cs
def covered(gs):
    J=groups(); d=cwd+"/cfg"; os.makedirs(d,exist_ok=True); H="acting-thing trailing-so absent-subject unmet-noun joined-colon joined-dash stacked-negation denied-alternative joined-semicolon bracketed-remark absolute-word".split()
    open(d+"/satz.toml","w").write('[lint]\nenable = ["std/prose","std/clarity","std/grammar"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference","long-sentence","long-paragraph","packed-item","packed-cell","absolute-word"]\n'+"".join(f"[lint.config.{r}]\nmax = 0\nmin-words = 0\n"+("min-places = 1\n" if r in H[:4] else "") for r in H if r!="absolute-word"))
    o=set()
    for g in gs:
        r=subprocess.run([B,"lint","--format","json",J[g]],cwd=d,capture_output=True,text=True)
        if not r.stdout: sys.exit(r.stderr[:500])
        o|={(g,os.path.relpath(os.path.join(d,x["path"]),J[g]),x["line"]) for x in json.loads(r.stdout)}
    return o
if __name__=="__main__":
    D=pickle.load(open("dev.pkl","rb")); O=[(k[1],k[2],l,t) for k,v in D.items() if k[0]=="o5" for l,t in v]; cov=covered(["dev-repo-opus5","fresh-OpusFable5x"]); flag=np.array([(g,f,l) in cov for g,f,l,_ in O]); print("Opus sentences",len(O),"already reported",flag.mean().round(3))
    Q=pd.concat([pd.read_pickle(S+f"praise/rd/sq_dev/sent.pkl")]); Q["t"]=Q.sent.str.strip(); Q["q"]=Q.nc>0; Q=Q.groupby(["eid","para","pos","t"]).agg(q=("q","max"),w=("words","max")).reset_index(); Q["b"]=(Q.w//6).clip(upper=6)
    P={k:[] for k in("human","opus")}; w={}
    for k in P:
        n=0
        for f in os.listdir(S+f"more/pairs/{k}"):
            t=open(S+f"more/pairs/{k}/{f}").read(); n+=len(t.split()); t=re.sub(r"(?ms)^```.*?^```","",t); t=re.sub(r"`[^`]*`","",t); P[k]+=[s for l in t.split("\n") if not l.startswith(("#","|")) for s in re.split(r"(?<=[.!?])\s+",re.sub(r"^[\s>*\d.-]+|\*\*|\[|\]\([^)]*\)","",l)) if len(s.split())>=3]
        w[k]=n
    with mp.Pool(4) as p: HO=p.map(g1,[x[3] for x in O],400); HQ=p.map(g1,list(Q.t),200); HP={k:p.map(g1,v,100) for k,v in P.items()}
    idx=collections.defaultdict(list); [idx[g].append(i) for i,h in enumerate(HO) for g in h]; qi=collections.defaultdict(list); [qi[g].append(i) for i,h in enumerate(HQ) for g in h]; pc={k:collections.Counter(g for h in v for g in h) for k,v in HP.items()}
    base=Q.groupby("b").q.mean(); qq=Q.q.to_numpy(); ex=Q.b.map(base).to_numpy(); rows=[]
    for g in cs:
        i=np.array(idx[g]); j=np.array(qi[g],int); rows.append((g,len(i),(~flag[i]).mean(),len(set((O[a][0],O[a][1]) for a in i)),len(j),qq[j].mean()/ex[j].mean() if len(j)>=8 else np.nan,1000*pc["human"][g]/w["human"],1000*pc["opus"][g]/w["opus"]))
    R=pd.DataFrame(rows,columns="g n new docs nq quoted pair_h pair_o".split()).set_index("g").join(T[["o5_r","human_r","praised_r","o4_r","lift","o5_d","human_d"]])
    # greedy groups: the skeleton with the most unreported weight, then drop those that share most sentences with it
    R["w"]=R.n*R.new*np.log2(R.lift); R=R.sort_values("w",ascending=False); left=list(R.index); out=[]; sets={g:set(idx[g]) for g in left}
    while left and len(out)<int(sys.argv[1]):
        a=max(left[:1500],key=lambda g:R.w[g]); m=[g for g in left if g!=a and len(sets[g]&sets[a])>=.5*min(len(sets[g]),len(sets[a]))]; out.append((a,m)); D_=set(m)|{a}; left=[g for g in left if g not in D_]
    pickle.dump((R,out,[x[3] for x in O],{g:idx[g] for g in cs},flag),open("group.pkl","wb"))
    random.seed(1)
    for a,m in out:
        r=R.loc[a]; i=[x for x in idx[a] if not flag[x]] or idx[a]; print(f"{a}  | n={r.n:.0f} new {100*r.new:.0f}% docs {r.o5_d:.0f}/{r.human_d:.1f}% per1k o5 {r.o5_r:.2f} o4 {r.o4_r:.2f} h {r.human_r:.2f} pr {r.praised_r:.2f} lift {r.lift:.0f} | pairs {r.pair_h:.2f}/{r.pair_o:.2f} | read x{r.quoted:.1f} n{r.nq:.0f} | +{len(m)}")
        for x in random.sample(i,min(2,len(i))): print("      ",O[x][3][:170].replace("\n"," "))
