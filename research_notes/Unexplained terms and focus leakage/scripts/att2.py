# in how many posts people wrote "X noun", from JSON lines on stdin
import sys,re,json,collections,pickle
N="ceiling contract envelope floor gate guard harness invariant lane ledger oracle posture probe rail receipt rung seam surface sweep tier trap verdict machinery story path layer flow loop side half boundary shape pass route window budget step mechanism core hook edge tail claim".split()
P="|".join(sorted({w for n in N for w in(n,n+"s",n+"es",n[:-1]+"ies" if n.endswith("y") else n)},key=len,reverse=True)); R=re.compile(r"\b(?:the|an?|this|that|your|its|each|every|any|no|my|their|our|one|another) ([a-z]{2,}(?:-[a-z]+)*) ("+P+r")\b"); S={}
for n in N:
    for w in(n,n+"s",n+"es",n[:-1]+"ies"): S.setdefault(w,n)
STOP=set("the a an this that these those its their our your my his her each every any no some all both one two three four five and or of in on at to for from with by as is are was were be if it we you they not but so than then when which who what how into onto over under between through also just still already has have had do does did can will would should must may might there here".split())
C=collections.Counter(); n=c=0
for l in sys.stdin:
    try: d=json.loads(l)
    except Exception: continue
    t=" ".join(x if isinstance(x,str) else " ".join(x) for x in (d.get("texts") or d.get("set") or list(d.values())) if isinstance(x,(str,list))) if isinstance(d,dict) else " ".join(x for x in d if isinstance(x,str))
    n+=1; c+=len(t); C.update({(x,S[y]) for x,y in R.findall(t.lower()) if x not in STOP})
pickle.dump((n,c,C),open(sys.argv[1],"wb")); print(sys.argv[1],n,c//10**6,"M characters",len(C),flush=True)
