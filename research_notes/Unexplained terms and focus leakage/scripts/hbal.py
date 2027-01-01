import pickle,collections,re,math
A=pickle.load(open("hist/edits.pkl","rb")); src=open("vend/wbal.py").read(); ns={}
exec(src.split("A=dict(d=")[0],ns); H=ns["H"]; FN=set(re.search(r'FN=set\("([^"]+)"',src)[1].split()); AD=re.compile(r"(?:ed|al|ic|ive|able|ible|ous|ary|ent|est|ful|less|ing|ly)$"); noun=lambda x:x not in FN and H[x]>=3 and not AD.search(x)
seen=set(); D=collections.Counter(); I=collections.Counter(); E=collections.defaultdict(list)
for k,x,y,d,h,t in A:
    key=(k,x,y,d); 
    if key in seen or not noun(x) or not noun(y): continue
    seen.add(key); (D if k=="-" else I)[y]+=1; E[k,y].append((x,d,t))
b=sum(D.values())/sum(I.values()); print(len(A),"noun after noun, each pair once per project: cut",sum(D.values()),"added",sum(I.values()),f"{b:.2f}"); row=lambda y:f"{y}:{D[y]}/{I[y]}"
G="surface machinery posture story path layer flow loop side half boundary shape step process mechanism system model logic functionality object name value type file command option method function class field page section API instance".lower().split(); print("ours:"," ".join(map(row,G)))
N=[y for y in set(D)|set(I) if D[y]+I[y]>=12]; z=lambda y:math.log((D[y]+.5)/(I[y]+.5)/b)/math.sqrt(1/(D[y]+.5)+1/(I[y]+.5)); N.sort(key=lambda y:-z(y)); print(len(N),"cut more:"," ".join(f"{row(y)}({z(y):.1f})" for y in N[:45])); print("added more:"," ".join(f"{row(y)}({z(y):.1f})" for y in N[::-1][:45]))
for y in "surface machinery story path layer flow loop side half boundary shape".split():
    for k in "-+": [print(k,y,"|",re.sub(r"\s+"," ",t)[:170]) for x,d,t in E[k,y][:5]]
pickle.dump((D,I,dict(E)),open("hist/bal.pkl","wb"))
