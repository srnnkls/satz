import os,subprocess
import pickle,re,pandas as pd,sys,random; from phrases import *
R=pickle.load(open("base2.pkl","rb")); T=pd.read_pickle("sq_dev/sent.pkl"); q=T.nc>0; good=T.pref&~q&(T.npr==0)
S={"quoted":list(T[q].sent.str.strip().unique()),"unquoted":list(T[good].sent.str.strip().unique())}
S["model"]=[s for g in("fresh-OpusFable5x","fresh-Opus4x","dev-repo-opus5","dev-repo-opus4","dev-pr-opus5") for d in R[g].values() for s,_ in d["s"]]
S["human"]=[s for g,F in R.items() if "human" in g for d in F.values() for s,_ in d["s"]]
new=tables(os.environ["REPO"]+"/crates/satz/std/clarity.md"); old=subprocess.run(["git","-C",os.environ["REPO"],"show","7391ea0:crates/satz/std/clarity.md"],capture_output=True,text=True).stdout; N={k:len(v) for k,v in S.items()}; print(N)
for name,tab in dict(announced="remarks",additive="openers",bare="comparisons",hedged="hedges",unnamed="unnamed",eased="ease").items():
    b=old[old.index(f"(define ({name})"):]; b=b[:b.index("\n(rule")]; o=re.compile(re.findall(r'#"(.*?)"[) ]',b)[0]); n=rx(new,tab); dig=(lambda s:not re.search(r"\d",s)) if name=="bare" else (lambda s:True)
    print("==",name)
    for k,v in S.items():
        A={s for s in v if o.search(s) and dig(s)}; B={s for s in v if n.search(s) and dig(s)}; ca,cb=sum(s in A for s in v),sum(s in B for s in v); print(f"  {k:9s} old {ca:4d} ({ca/N[k]*1e4:6.2f})  new {cb:4d} ({cb/N[k]*1e4:6.2f})  lost {len(A-B)} gained {len(B-A)}")
        if len(sys.argv)>1 and k in sys.argv[1:]:
            for t,X in(("-",A-B),("+",B-A)):
                X=sorted(X); random.Random(0).shuffle(X)
                for s in X[:14]: m=(o if t=="-" else n).search(s); print("   ",t,s[max(0,m.start()-50):m.start()].replace("\n"," ")+"⟦"+m.group()+"⟧"+s[m.end():m.end()+50].replace("\n"," "))
