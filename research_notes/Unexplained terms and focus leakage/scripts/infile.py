# by noun Y: of the files with an unused pair "the X Y" (X stands alone), how many also write "the X" or "the Xs" alone; against what X's own frequency in files of that length predicts
import os,sys,pickle,collections,re,math,random; sys.path.insert(0,"vend"); import nmod as M,feat2 as F2
t=open(os.environ["REPO"]+"/crates/satz/std/terms.md").read(); tab=lambda n:(re.findall(rf"(?m)^  {n}: \[(.*)\]$",t) or [""])[0].split(", "); AB=sorted({M.sing(w) if w!="halves" else "half" for w in tab("abstract")+tab("padding")}); PL=set(tab("plain"))
AI=("C4","C5","C5.5","codex"); FE=re.compile(r"(?ms)^ *(```|~~~).*?^ *\1|^---\n.*?^---$"); D=r"(?:the|an?|its|your|this|each|every|any|no|these|those|all|our|two|three)"
Z="|".join(sorted(M.Z)); H=re.compile(r"\b"+D+r" ([a-z][a-z-]+)(?= (?:"+Z+r")\b|[.,;:!?)]|$)",re.M); P=re.compile(r"\b([a-z][a-z-]+s)(?= (?:"+Z+r")\b|[.,;:!?)]|$)",re.M)
S=collections.defaultdict(lambda:[0,0,0.]); ex=collections.defaultdict(list); heads={}; df=collections.Counter(); nf=0; R=[r for r in pickle.load(open("vend/apply.pkl","rb")) if r[0] in AI and r[3]>=300]
for g,f,s,n,O in R:
    low=FE.sub("",open(f,errors="replace").read()).lower(); h=set(H.findall(low))|{M.sing(w) for w in P.findall(low)}; h|={M.sing(w) for w in h}; heads[f]=h; df.update(h); nf+=1
for g,f,s,n,O in R:
    seen=set()
    for x,y,c,ctx in O:
        x=x.lower(); ys=M.sing(y) if y!="halves" else "half"
        if c or x in PL or "-" in x or (x,ys) in seen or not M.isn(y): continue
        v=F2.f2(x,y,False)
        if v[0]<=0 or v[1]>math.log(10): continue
        seen.add((x,ys)); hit=x in heads[f] or M.sing(x) in heads[f]; q=S[ys]; q[0]+=1; q[1]+=hit; q[2]+=max(df[x],df[M.sing(x)])/nf
        if hit: ex[ys].append(x)
ALL=[sum(q[i] for q in S.values()) for i in(0,1,2)]; print("all nouns",ALL[0],f"{ALL[1]/ALL[0]:.2f} expected {ALL[2]/ALL[0]:.2f}")
row=lambda y:f"{y} {S[y][1]/S[y][0]:.2f} (n={S[y][0]}, chance {S[y][2]/S[y][0]:.2f})"
print("ours:"); [print("  ",row(y),"e.g.",", ".join(random.Random(1).sample(ex[y],min(7,len(ex[y]))))) for y in sorted(AB,key=lambda y:-(S[y][1]/max(1,S[y][0]))) if S[y][0]>=8]
L=[y for y in S if S[y][0]>=35 and y not in AB]; L.sort(key=lambda y:-S[y][1]/S[y][0]); print("other nouns, high:","; ".join(row(y) for y in L[:45])); print("low:","; ".join(row(y) for y in L[-25:]))
