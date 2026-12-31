# per verb: "det ... verb-s" per 100,000 words, dev half only; people as subject left out
import re,pickle,sys,os,collections,random
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from lib import *
V="carries refuses answers says sits earns lands stands pays wins survives decides speaks loses lives holds spends wants knows tells sees asks owns buys hides admits insists trusts forgets remembers cares learns believes thinks travels dies stays agrees disagrees keeps reaches costs arrives waits reads draws picks leaves touches names counts claims promises fights speaks deserves serves watches notices feeds kills steals eats hands swallows drags pulls pushes throws falls runs walks hears listens argues complains blames rests sleeps wakes breaks bites teaches suffers saves guards owes judges chooses treats respects honours honors enjoys accepts rejects demands expects gives gets takes puts goes comes brings means shows turns moves rules settles closes opens drives marks meets".split()
V=list(dict.fromkeys(V)); DET="the|a|an|each|every|this|that|its|their|our|your|one|another|any"
PER="who|user|developer|reader|author|maintainer|person|team|reviewer|contributor|engineer|customer|admin|administrator|operator|programmer|writer|client|company|someone|anyone|everyone|nobody|one|community|student|researcher|owner|human|he|she|it|you|agent|manager|group|vendor|member|player|caller|man|woman|child|attacker|visitor|buyer|seller|guest|teacher|which|that|what|partner|organization|government|court|law"
P=re.compile(rf"(?i)\b(?:{DET})\s+(?:\S*\w\s+){{1,3}}?(?P<v>{'|'.join(V)})\b"); N=re.compile(rf"(?i)\b(?:{PER})\s+(?:{'|'.join(V)})\b"); hs=lambda n:hsh(n)
G={"human":["dev-docs-human","dev-repo-human","dev-readme-human","fresh-humanbefore2022"],"praised":[n for n in NAMED if not hs(n)],"o5":["dev-repo-opus5","fresh-OpusFable5x"],"o4":["dev-repo-opus4","fresh-Opus4x"]}
C={k:collections.Counter() for k in G}; W=collections.Counter(); dc=collections.defaultdict(set); ex=collections.defaultdict(list)
for k,gs in G.items():
    for g in gs:
        D=pickle.load(open(f"dump/{g}.pkl","rb"))
        for f,rows in D.items():
            for r in rows:
                if r[2]!="sentence": continue
                t=r[7] or r[5]; W[k]+=len(t.split())
                if N.search(t): continue
                for m in P.finditer(t): C[k][m["v"].lower()]+=1; dc[k,m["v"].lower()].add((g,f)); ex[k,m["v"].lower()].append(re.sub(r"\s+"," ",t[max(0,m.start()-10):m.end()+45]))
r=lambda k,v:1e5*C[k][v]/W[k]; random.seed(3)
for x,v in sorted([((r("o5",v)+.3)/(max(r("human",v),r("praised",v))+.3),v) for v in V],reverse=True):
    if C["o5"][v]>=8: print(f"{v:10s} x{x:5.1f} o5 {r('o5',v):6.1f} o4 {r('o4',v):5.1f} human {r('human',v):5.1f} praised {r('praised',v):5.1f} docs {len(dc['o5',v]):3d}/{len(dc['human',v]):3d}/{len(dc['praised',v]):3d} | {' | '.join(random.sample(ex['o5',v],2))[:130]}")
