# usage: <dir with clones of python/peps, rust-lang/rfcs, golang/proposal>  <Clark et al. toolkit>/src/ai_intelligibility/data/sample/documents.jsonl.gz
# Density score in the genre the linter targets: human design docs by source, chunks ~250 words and whole docs; and Clark sample essays by Opus 5/5.5.
import sys,re,glob,os,json,gzip,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from practitioner_plain_verb_density import R
K=("verbs","absolutes","so_clause"); N=lambda t:len(re.findall(r"[A-Za-z][A-Za-z'’-]*",t))
sc=lambda t:1000*sum(len(R[k].findall(t)) for k in K)/max(N(t),1)
q=lambda s,p:round(sorted(s)[int(p*len(s))],1)
H=sys.argv[1]
for name,g,lim in(("peps","peps/peps/pep-*.rst",680),("rfcs","rfcs/text/*.md",3000),("go","proposal/design/*.md",50000)):
    docs=[]
    for f in glob.glob(f"{H}/{g}"):
        m=re.search(r"(\d+)",os.path.basename(f))
        if not m or not 0<int(m[1])<=lim: continue
        t=open(f,errors="ignore").read(); t=re.sub(r"(?s)```.*?(?:```|$)"," ",t); t=re.sub(r"(?m)^(?: {3,}|\t).*$"," ",t); t=re.sub(r"``[^`]*``|`[^`\n]*`"," X ",t); t=re.sub(r"https?://\S+"," ",t)
        if N(t)>=300: docs.append(t)
    s=[sc(t) for t in docs]; print(f"{name:5s} whole docs>=300w n={len(s)} median {q(s,.5)} p95 {q(s,.95)} p99 {q(s,.99)}")
d=[json.loads(l) for l in gzip.open(sys.argv[2],"rt")]
by=collections.defaultdict(list)
for x in d: by[x["model"],x["setting"]].append(x["text"])
for m in("opus-5","opus-5-5","fable-5"):
    for st in("essay","chat","code"):
        t=by[m,st]; w=sum(map(N,t)); print(m,st,"docs",len(t),"words",w,"pooled score",round(1000*sum(len(R[k].findall(x)) for x in t for k in K)/w,1),"em/1k",round(1000*sum(x.count("—") for x in t)/w,2),"rather than/1k",round(1000*sum(len(re.findall("rather than",x)) for x in t)/w,2))
