# a verb list for clauses without "that", and how well word patterns find what the parser finds
import pickle,collections,re,random,json
P=pickle.load(open("parsed.pkl","rb")); P.update({k:v for k,v in pickle.load(open("parsed2.pkl","rb")).items() if k not in P})
from depex import rel,kids
G=[g for g in P if not g.startswith("sb-")]; z=collections.Counter(); n=collections.Counter(); rv=collections.Counter()
for g in G:
    for s in P[g]:
        for t in s[3]:
            w=t[0].lower()
            if t[3]=="VBZ": z[w]+=1
            elif t[3] in("NNS","NNPS","NN","NNP"): n[w]+=1
        k=kids(s[3])
        for i,t in enumerate(s[3]):
            if t[4]=="relcl" and t[3]=="VBZ": rv[t[0].lower()]+=1
V=sorted(w for w,c in z.items() if c>=8 and c/(c+n[w])>=.6 and w.isalpha() and len(w)>3 and w not in("does","this")); print(len(V),V[:400])
json.dump(V,open("relverbs.json","w"))
