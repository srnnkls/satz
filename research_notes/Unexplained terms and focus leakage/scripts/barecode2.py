# code names after a determiner without a noun: what editors did, and how often the documents never say what the name is
import sys,pickle,collections,re,random,os; sys.path.insert(0,"vend"); import nmod as M
C=pickle.load(open("vend/add.pkl","rb")) if os.path.exists("vend/add.pkl") else []
AUX=set("is are was were has have had can cannot could will would does do did must should may might".split()); cl=lambda z:"verb" if z in AUX else "of" if z=="of" else "end" if not z[:1].isalpha() else "and/or" if z in("and","or") else "other"
c=collections.Counter((cl(x[7]),x[0]) for x in C if x[3]); print("share added by what follows:",{k:f"{c[k,1]}/{c[k,1]+c[k,0]}={c[k,1]/(c[k,1]+c[k,0]):.2f}" for k in("verb","end","and/or","of","other")})
sh=lambda s:"call" if "(" in s else "option" if s.startswith("-") else "path/file" if re.search(r"[/.]",s) else "Upper" if s[:1].isupper() else "lower"
c=collections.Counter((sh(x[1]),x[0]) for x in C if x[3]); print("by shape:",{k:f"{c[k,1]}/{c[k,1]+c[k,0]}={c[k,1]/(c[k,1]+c[k,0]):.2f}" for k in("call","option","path/file","Upper","lower")})
FE=re.compile(r"(?ms)^ *(```|~~~).*?^ *\1|^---\n.*?^---$"); TB=re.compile(r"(?m)^\s*\|.*$|^#+ .*$"); DT="[Tt]he|[Aa]n?|[Tt]his|[Ee]ach|[Ee]very|[Ii]ts|[Yy]our"
Z="|".join(sorted(M.Z|{"here","there","only","already","itself","alone","still","never","also","where","plus"})); B=re.compile(r"(?<![\w`])(?:"+DT+r")\s+(`[^`\n]{1,50}`)(?=\s+(?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might)\b)",re.M); K=re.compile(r"(`[^`\n]{1,50}`)\s+(?!(?:"+Z+r")\b)([a-z][a-z-]+)"); K2=re.compile(r"\b([a-z][a-z-]+)(?: (?:called|named))?\s+(`[^`\n]{1,50}`)")
DET=set("the a an this each every its your and or of in on at to for from with by as is are was were if when that which not no use uses using via set sets run runs call calls see add adds".split()); S=collections.defaultdict(lambda:[0,0,0,0]); E=collections.defaultdict(list)
for g,f,s,n,O in pickle.load(open("vend/apply.pkl","rb")):
    if n<300: continue
    raw=FE.sub("",open(f,errors="replace").read()); t=TB.sub("",raw); tb="\n".join(TB.findall(raw)); kind={a for a,b in K.findall(t)}|{b for a,b in K2.findall(t) if M.h[a]>=30 and a not in DET}|set(re.findall(r"`[^`\n]{1,50}`",tb))
    defd=set(re.findall(r"(?m)^\s*(?:[-*+]|\d+\.)\s+\**(`[^`\n]{1,50}`)",t))|set(re.findall(r"(`[^`\n]{1,50}`)\**(?: is an? |, an? | \()",t))
    b=[m for m in B.finditer(t) if m[1] not in kind|defd]; seen=set(); b=[m for m in b if not(m[1] in seen or seen.add(m[1]))]
    q=S[g]; q[0]+=1; q[1]+=bool(b); q[2]+=len(b)>=2; q[3]+=len(b)
    E[g]+=[t[max(0,m.start()-70):m.end()+45].replace("\n"," ") for m in b][:2]
for g,q in S.items(): print(f"{g:8s} files {q[0]} with one {100*q[1]/q[0]:.0f}% two {100*q[2]/q[0]:.0f}% per file {q[3]/q[0]:.2f}")
random.seed(8); [print("##",g,*random.sample(E[g],12),sep="\n  ") for g in("praised","C5","C5.5")]
