import sys,re,io,contextlib; sys.path.insert(0,"vend")
with contextlib.redirect_stdout(io.StringIO()): import gen4 as Q
import numpy as np; from multiprocessing import Pool
import nmod as M
Q.C=300; G=Q.G; g_=Q.g_; R=Q.R
Z="|".join(sorted(z for z in M.Z if re.match(r"[a-z]+$",z)))
OUT=re.compile(r"\b(?:the|an?|its|each|every|this|any|no)\s+(?:[a-z-]+\s+)?([a-z]{3,})\s+(of|for|from|between|that|which|in|with|to)\s+(?:the|an?|its|each|every|this|any|your|all)\s+[a-z]",re.I)
import gen1 as E
def f(r):
    raw=open(r[1],errors="replace").read(); t=E.MASK.sub(" \x00 ",raw.lower()); c=sum(M.isn(m[1]) for m in OUT.finditer(t)); return 1000*c/r[3],1000*len(re.findall(r"`[^`\n]+`",raw))/r[3]
if __name__=="__main__":
    with Pool(4) as p: A=np.array(p.map(f,R,chunksize=50))
    v=Q.dens(Q.comp); u=Q.dens(lambda o:o[9]>0 and M.isn(o[2]) and o[2] not in Q.PL); h=np.array([r[2] for r in R]); sw=A[:,1]>=10
    print("relation written out per 1,000:"," ".join(f"{g} {A[g_==g,0].mean():.1f}" for g in G))
    print("share of compounds that nobody else uses:"," ".join(f"{g} {100*v[g_==g].sum()/(v+u)[g_==g].sum():.0f}%" for g in G))
    print("software texts only (10+ code spans per 1,000 words):"," ".join(f"{g} {v[(g_==g)&sw].mean():.2f} ({((g_==g)&sw).sum()})" for g in G))
    for c in(4,5,6,7,8):
        n=np.array([len({(o[2],o[3]) for o in r[4] if Q.comp(o)}) for r in R]); print(f"above {c}, 3+:"," ".join(f"{g} "+"/".join(f"{100*np.mean((v>c)[(g_==g)&(h==s)]&(n>=3)[(g_==g)&(h==s)]):.0f}" for s in(True,False)) for g in G))
    # the 34-noun rule on the proposals, for comparison
    a=[len({(o[2],o[3]) for o in r[4] if o[9]==0 and Q.comp(o) and o[3] in Q.AB}) for r in R]; a=np.array(a); print("one or more with the 34 nouns:"," ".join(f"{g} {100*np.mean(a[g_==g]>0):.0f}%" for g in G))
    ex=lambda P:Q.dens(P); i=ex(lambda o:Q.comp(o) and o[3] in Q.AB); print("share of the surplus over proposals that the 34 nouns cover:",{g:round(100*(i[g_==g].mean()-i[g_=="proposal"].mean())/(v[g_==g].mean()-v[g_=="proposal"].mean())) for g in("C4","C5","C5.5","codex")})
