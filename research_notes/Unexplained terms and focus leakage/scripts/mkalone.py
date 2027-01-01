import sys,re; sys.path.insert(0,"vend"); import nmod as M,feat2 as F2
def info(w): return F2.f2(w,"surface",False)[0],M.h[w]+M.X[w],(M.h[w]+1)/(4*M.u[w]+20)
L=sorted(w for w in set(M.h)|set(M.X) if re.fullmatch(r"[a-z]{3,}",w) and info(w)[0]>0 and info(w)[1]>=300 and info(w)[2]>.05 and w not in M.FN and w not in M.ADV and not w.endswith("ly")); print(len(L),sum(map(len,L))+2*len(L),file=sys.stderr)
# a plural goes with its singular, since tables are matched as written: keep both
print("  alone: ["+", ".join(L)+"]")
