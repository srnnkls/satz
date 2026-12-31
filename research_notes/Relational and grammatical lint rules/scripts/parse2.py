import pickle,re,sys,os,json,pandas as pd,multiprocessing as mp,subprocess,warnings; warnings.filterwarnings("ignore")
from parse import clean,work,S
J={}
for h in("dev","test"):
    T=pd.read_pickle(S+f"praise/rd/sq_{h}/sent.pkl"); T["t"]=T.sent.str.strip(); q=T.nc>0; bad=set(T.t[q]); good=T.pref&~q&(T.npr==0)&~T.t.isin(bad)
    for n,m in(("quoted",q),("unquoted",good)):
        U=T[m].drop_duplicates("t"); J[f"sb-{h}-{n}"]=[(r.eid,(r.para,r.pos,r.n,r.task),"s",clean(r.t)) for r in U.itertuples()]
SAT=os.environ["SATZ"]
def sents(d,ids=None):
    r=json.loads(subprocess.run([SAT,"query","--json","--path",d,"(sentence :prosewords (>= 4)) @s"],capture_output=True,text=True).stdout)
    out=[]
    for i,x in enumerate(r):
        f=x["s"]["address"].split("#")[0].split("/")[-1].replace(".md",""); 
        if ids is None or f in ids: out.append((f,i,"s",clean(x["s"]["text"])))
    return out
for g in("human","opus"): J["pair-"+g]=sents(S+f"more/pairs/{g}")
for h in("dev","test"):
    for p in("pre","post"): J[f"lampnf-{h}-{p}"]=sents(S+f"q/bench/{h}/lampnf-{p}")
print({g:len(l) for g,l in J.items()}); print(J["pair-opus"][:2])
jobs=[(g,l[i:i+3000]) for g,l in J.items() for i in range(0,len(l),3000)]; R={}
with mp.Pool(3) as p:
    for g,o in p.imap(work,jobs): R.setdefault(g,[]).extend(o)
pickle.dump(R,open(S+"gram/parsed2.pkl","wb"))
