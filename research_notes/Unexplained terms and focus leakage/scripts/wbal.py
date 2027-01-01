# balance of cuts and additions per noun after a noun, in Wikipedia edits
import pickle,glob,collections,re,os,math
P="praise/md/"; H=collections.Counter(); DT=re.compile(r"(?i)\b(?:the|an?|its|each|this) ([a-z]+)(?=[.,;:)]| (?:is|was|are|were|of|has|and|or|that|which|can|will|to|in|for)\b)")
fs=[os.path.join(r,f) for r,_,F in os.walk(P) for f in F if f.endswith(".md")]+["vend/docs/human/"+f for f in os.listdir("vend/docs/human")]
for f in fs: H.update(w.lower() for w in DT.findall(open(f,errors="replace").read()))
A=dict(d=collections.Counter(),i=collections.Counter()); PX=dict(d=collections.defaultdict(collections.Counter),i=collections.defaultdict(collections.Counter)); EX=dict(d=collections.defaultdict(list),i=collections.defaultdict(list)); tot=collections.Counter()
FN=set("the a an and or but of in on at to for from with by as is are was were be been has have had that which who whom when where while if not it he she they his her their its this these those will would can could may might must also than then into onto over under between through during after before until since because so such only very more most some any all both each other no".split()); Z=set("is are was were has have had can could will would and or but of in on at to for from with by that which who when where while as than then if".split())|set(".,;:)")
AD=re.compile(r"(?:ed|al|ic|ive|able|ible|ous|ary|ent|est|ful|less|ing|ly|ish|ian|ese|can)$"); noun=lambda x:x.islower() and x not in FN and H[x]>=3 and not AD.search(x)
for f in glob.glob("wae/*.pkl"):
    k=f.split("/")[1][0]; n,C,E=pickle.load(open(f,"rb")); tot[k]+=n
    for (x,y,z),c in C.items():
        if noun(x) and z in Z and y not in FN and not y.endswith("ly"): A[k][y]+=c; PX[k][y][x]+=c
    for y,L in E.items():
        for x,t in L:
            if noun(x): EX[k][y].append((x,t))
pickle.dump((A,{k:{y:dict(c) for y,c in v.items()} for k,v in PX.items()},{k:{y:v[y][:60] for y in v} for k,v in EX.items()}),open("wae/bal.pkl","wb"))
b=sum(A["d"].values())/sum(A["i"].values()); print(dict(tot),"single nouns after a noun: cut",sum(A["d"].values()),"added",sum(A["i"].values()),f"overall cut/add {b:.2f}")
def row(y): d,i=A["d"][y],A["i"][y]; r=(d+1)/(i+1)/b; return f"{y}:{d}/{i}={r:.1f}"
print("ours:"," ".join(row(y) for y in "surface machinery posture story path layer flow loop side half boundary shape step gate contract ledger floor tier lane seam surfaces paths layers".split()))
N=[y for y in A["d"] if A["d"][y]+A["i"][y]>=60 and H[y]>=2 and not AD.search(y)]; lo=lambda y:(math.log((A["d"][y]+1)/(A["i"][y]+1)/b)-1.64*math.sqrt(1/(A["d"][y]+1)+1/(A["i"][y]+1)))
N.sort(key=lambda y:-lo(y)); print(len(N),"most cut:"," ".join(row(y) for y in N[:70])); print("most added:"," ".join(row(y) for y in sorted(N,key=lambda y:math.log((A["d"][y]+1)/(A["i"][y]+1)))[:50]))
