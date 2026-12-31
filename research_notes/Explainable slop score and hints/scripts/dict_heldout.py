# held-out look: sentences of the second half of the essays, and documents of the test split
import subprocess
import pickle,re,pandas as pd,glob,os; from phrases import *
D=tables(os.environ["REPO"]+"/crates/satz/std/clarity.md"); new=rx(D,"remarks"); old=subprocess.run(["git","-C",os.environ["REPO"],"show","7391ea0:crates/satz/std/clarity.md"],capture_output=True,text=True).stdout; b=old[old.index("(define (announced)"):]; old=re.compile(re.findall(r'#"(.*?)"[) ]',b)[0])
def show(n,L,R=None):
    c=[sum(1 for s in L if r.search(s)) for r in(old,new)]; print(f"{n:34s} sentences {len(L):6d}  old {c[0]:4d} {c[0]/len(L)*1e4:7.2f}  new {c[1]:4d} {c[1]/len(L)*1e4:7.2f} per 10k"); return c[0]/len(L),c[1]/len(L)
for h in("dev","sealed"):
    T=pd.read_pickle(f"sq_{h}/sent.pkl"); q=T.nc>0; good=T.pref&~q&(T.npr==0)&~T.sent.isin(set(T.sent[q])); a=show(h+" quoted",list(T[q].sent.unique())); u=show(h+" unquoted",list(T[good].sent.unique())); print(f"   ratio old {a[0]/u[0]:.2f} new {a[1]/u[1]:.2f}")
R=pickle.load(open("base2.pkl","rb")); print(sorted((k,len(v)) for k,v in R.items()))
def docs(d): 
    out=[]
    for f in glob.glob(d+"/**/*.md",recursive=True): 
        t=re.sub(r"```.*?```","",open(f,errors="ignore").read(),flags=re.S); out+=[s for s in re.split(r"(?<=[.!?])\s+|\n\n+|\n(?=[-*|#])",re.sub(r"`[^`\n]*`","`",t)) if len(s.split())>3]
    return out
for g in sorted(os.listdir(os.environ["WORK"]+"/q/bench/test")): show("test "+g,docs(os.environ["WORK"]+"/q/bench/test/"+g))
