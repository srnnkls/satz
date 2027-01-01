# passages of documentation where an edit cut or added one noun after a word: old and new words, and the places
import subprocess,sys,re,collections,pickle,os
from multiprocessing import Pool
DOC=["*.md","*.rst","*.txt","*.adoc","*.mdx","*.markdown","*.rest"]; MK=re.compile(r"[*_\"“”]|\]\([^)]*\)|\[|:[a-z:~]+:(?=`)"); BOT=re.compile(r"(?i)\bbot\b|dependabot|weblate|transifex")
def norm(s): return " ".join(MK.sub("",s).split())
TK=re.compile(r"`+[^`]*`+|[A-Za-z][A-Za-z'-]*|\S")
def tok(s): return TK.findall(norm(s))
def one(a):
    d,lo,ids=a; env={**os.environ,"GIT_NO_LAZY_FETCH":"1"}
    tmp=f"hist2/ids/{d.split('/')[-1]}.{lo}"; open(tmp,"w").write("\n".join(ids)+"\n")
    p=subprocess.Popen(["git","--git-dir",d,"log","--stdin","--no-walk=unsorted","-p","-U0","--no-color","--format=@@@%h %aI","--diff-filter=M","--",*DOC],stdin=open(tmp),stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,errors="replace",env=env)
    O=[]; h=""; m=[]; q=[]; n=0
    def done():
        # a hunk: join its old and new lines (rewrapped text), then compare the words
        if not m or not q or len(m)+len(q)>24: return
        A=tok(" ".join(m)); B=tok(" ".join(q))
        if abs(len(A)-len(B))>6 or A==B or len(A)>400: return
        import difflib
        s=difflib.SequenceMatcher(None,A,B,autojunk=False)
        if s.ratio()<.5: return
        E=[]
        for t,i1,i2,j1,j2 in s.get_opcodes():
            if t=="delete" and i2-i1==1: L,i,k=A,i1,"-"; S=B; nx=j1
            elif t=="insert" and j2-j1==1: L,i,k=B,j1,"+"; S=A; nx=i1
            elif t=="replace" and {i2-i1,j2-j1}=={1,2}:
                if i2-i1==2: L,i,S,nx,k=A,i1+1,B,j2,"-"
                else: L,i,S,nx,k=B,j1+1,A,i2,"+"
                o=S[nx-1].lower().strip("`"); x=L[i-1].lower().strip("`")
                if o not in(x,x+"s",x+"es",x[:-1]+"ies"): continue
            else: continue
            if i<1 or not re.fullmatch(r"[a-z][a-z-]+",L[i]): continue
            E.append((k,i))
        if E: O.append((d.split("/")[-1],h,A,B,E))
    for l in p.stdout:
        if l.startswith("@@@"): done(); m=[]; q=[]; h=l[3:].strip(); n+=1
        elif l.startswith(("@@","diff ")): done(); m=[]; q=[]
        elif l.startswith(("--- ","+++ ","index ")): pass
        elif l[0]=="-": m.append(l[1:])
        elif l[0]=="+": q.append(l[1:])
    done(); p.wait(); return d,lo,n,O
def good(d):
    # commits whose changed documentation files are all here
    env={**os.environ,"GIT_NO_LAZY_FETCH":"1"}; r=subprocess.run(["git","--git-dir",d,"log","--raw","--no-abbrev","--no-merges","--until=2022-11-30","--no-renames","--format=@%H","--diff-filter=M","--",*DOC],capture_output=True,text=True,errors="replace",env=env).stdout
    C={}; c=None
    for l in r.splitlines():
        if l.startswith("@"): c=l[1:]; C[c]=[]
        elif l.startswith(":"): f=l.split(); C[c]+=f[2:4]
    B={b for v in C.values() for b in v}; o=subprocess.run(["git","--git-dir",d,"cat-file","--batch-all-objects","--unordered","--batch-check=%(objectname)"],capture_output=True,text=True,env=env).stdout
    miss=B-set(o.split()); G=[c for c,v in C.items() if v and not miss&set(v)]; return d,len(C),G
if __name__=="__main__":
    os.makedirs("hist2/ids",exist_ok=True); R=[]; S=collections.Counter()
    with Pool(4) as p:
        J=[]
        for d,n,G in p.imap_unordered(good,sys.argv[2:]): print(d,n,"commits,",len(G),"complete",flush=True); J+=[(d,i,G[i:i+700]) for i in range(0,len(G),700)]
        for d,lo,n,O in p.imap_unordered(one,J): R+=O; S[d]+=len(O)
    pickle.dump(R,open(sys.argv[1],"wb")); print(len(R),S.most_common(40))
