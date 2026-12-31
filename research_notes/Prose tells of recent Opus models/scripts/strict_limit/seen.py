import glob,re,pickle
name=lambda t:re.sub(r"\W+"," ",t.replace("\u2019","'")).strip().lower()[:160]
S=set()
for f in glob.glob("../v2/text/human/*/*.md"): S.add(name(open(f).read()))
import json,pickle as p
P,ht,held,ess=p.load(open("../learned/vdata.pkl","rb")); S|={name(t) for t in held}|{name(t) for t in (ht.values() if isinstance(ht,dict) else ht) if isinstance(t,str)}
print(len(S)); pickle.dump(S,open("seen.pkl","wb"))
