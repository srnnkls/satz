# nouns that people use with "the" although nothing introduced them: number of dev human documents per noun
import json,subprocess,os,sys,collections,pickle
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from cand import groups,B; from lib import *
from concurrent.futures import ThreadPoolExecutor
AUX="is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|and|or|but|so|then|never|also|still|already|itself|themselves|if|when|because|before|after|while|once|unless|until"
Q=r'(sentence :prose #"\b[Tt]he (?<w>[a-z]{4,})(?:[.,;:)!?]|$| (?:'+AUX+r')\b| [—–])" :prose (new ?w)) @s'
J=groups(); dev=[g for g in J if g in("dev-docs-human","dev-repo-human","dev-readme-human","fresh-humanbefore2022") or g in NAMED and not hsh(g)]
def q(d):
    r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[:500])
    return [(x["?w"],x["s"]["address"].split("#")[0]) for x in json.loads(r.stdout or "[]")]
with ThreadPoolExecutor(4) as e: R=dict(zip(dev,e.map(q,[J[g] for g in dev])))
def key(w): return w[:-3]+"y" if len(w)>4 and w.endswith("ies") else (lambda x:x[:-1] if len(x)>3 and x.endswith("e") else x)(w[:-1] if len(w)>3 and w.endswith("s") and not w.endswith("ss") else w)
D=collections.defaultdict(set); surf=collections.defaultdict(collections.Counter)
for g,v in R.items():
    for w,f in v: D[key(w)].add((g,f)); surf[key(w)][w]+=1
pickle.dump((dict(D),dict(surf)),open(S+"gram/fam.pkl","wb"))
for n in(3,4,5,6,8): print(n,sum(len(s)>=n for s in D.values()))
print(sorted((max(surf[k],key=surf[k].get) for k in D if len(D[k])>=5)))
