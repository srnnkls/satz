import pickle,re,collections; from images import I
D=pickle.load(open("../skel/dev.pkl","rb")); r=re.compile(r"\b("+"|".join(re.escape(x) for x in sorted(I,key=len,reverse=True))+r")\b",re.I); C=collections.defaultdict(collections.Counter); W=collections.Counter(); ex=collections.defaultdict(list)
for (c,g,f),v in D.items():
    for _,t in v:
        W[c]+=len(t.split())
        for m in r.finditer(t): C[m[1].lower()][c]+=1; ex[m[1].lower(),c].append(t[max(0,m.start()-45):m.end()+35].replace("\n"," "))
T=sorted(C,key=lambda w:-(C[w]["praised"]/W["praised"]+C[w]["human"]/W["human"]))
for w in T[:22]: print(f"{w:16s} per 100k: praised {1e5*C[w]['praised']/W['praised']:.1f} human {1e5*C[w]['human']/W['human']:.1f} o4 {1e5*C[w]['o4']/W['o4']:.1f} o5 {1e5*C[w]['o5']/W['o5']:.1f} |",(ex[w,"praised"]+ex[w,"human"])[0])
print("never in Opus texts:",[w for w in I if not C[w]["o5"] and not C[w]["o4"]])
