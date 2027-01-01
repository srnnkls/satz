# edits in the history of software documentation up to November 2022 that cut or add one noun after a word, or swap "X Y" for "X" or "Xs"
import subprocess,sys,re,collections,pickle,os
from multiprocessing import Pool
DOC=["*.md","*.rst","*.txt","*.adoc","*.mdx","*.markdown"]; W=re.compile(r"[A-Za-z][A-Za-z-]*"); CL=lambda s:re.sub(r"[`*_\[\]()\"“”]","",s)
def one(d):
    p=subprocess.Popen(["git","--git-dir","hist/"+d,"log","-p","--no-merges","--until=2022-11-30","--word-diff=porcelain","-U0","--format=@@@%h","--diff-filter=M","--",*DOC],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,errors="replace")
    O=[]; h=""; ctx=""; buf=[]; n=0
    def flush(buf):
        # segments of one line: (sign, text)
        for i,(s,t) in enumerate(buf):
            prev=buf[i-1][1] if i and buf[i-1][0]==" " else ""; 
            nx=next((b for b in buf[i+1:i+3] if b[0]==" "),(" ",""))[1]; alt=buf[i+1] if i+1<len(buf) else ("","")
            if s in "+-" and len(buf)<60:
                if s=="-" and alt[0]=="+": yield "r",prev,t,alt[1],nx
                elif not(s=="+" and i and buf[i-1][0]=="-"): yield s,prev,t,"",nx
    for l in p.stdout:
        l=l.rstrip("\n")
        if l.startswith("@@@"): h=l[3:]; n+=1; buf=[]; continue
        if l.startswith(("@@","diff ","index ","--- ","+++ ")): buf=[]; continue
        if l=="~":
            for k,a,t,r,z in flush(buf):
                a,t,r,z=map(CL,(a,t,r,z)); ta=t.strip().split()
                if k in "+-" and len(ta)==1 and W.fullmatch(ta[0].rstrip(".,;:")):
                    w=a.split()
                    if w and W.fullmatch(w[-1]): O.append((k,w[-1].lower(),ta[0].rstrip(".,;:").lower(),d,h,(a[-90:]+" {"+k+t.strip()+"} "+z[:60])))
                elif k=="r":
                    x=t.strip().rstrip(".,;:").split(); y=r.strip().rstrip(".,;:").split()
                    def chk(L,S,sg):
                        if len(L)==2 and len(S)==1 and W.fullmatch(L[0]) and W.fullmatch(L[1]) and S[0].lower() in(L[0].lower(),L[0].lower()+"s",L[0].lower()+"es"): O.append((sg,L[0].lower(),L[1].lower(),d,h,(a[-90:]+" {-"+t.strip()+"}{+"+r.strip()+"} "+z[:60])))
                    chk(x,y,"-"); chk(y,x,"+")
            buf=[]; continue
        if l and l[0] in "+- ": buf.append((l[0],l[1:]))
        elif buf==[] : continue
    return d,n,O
if __name__=="__main__":
    D=sorted(os.listdir("hist")); D=[d for d in D if d.endswith(".git")]; D.sort(key=lambda d:-sum(os.path.getsize(os.path.join(r,f)) for r,_,F in os.walk("hist/"+d) for f in F)); A=[]
    with Pool(4) as p:
        for d,n,O in p.imap_unordered(one,D): A+=O; print(d,n,len(O),flush=True)
    pickle.dump(A,open("hist/edits.pkl","wb"))
