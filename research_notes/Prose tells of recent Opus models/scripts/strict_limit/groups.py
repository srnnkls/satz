import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from recall import *
for name,f,T in(("current",new,20),("new",n3,30),("new",n3,35),("new",n3,50)):
    print(name,T,"|"," ".join(f"{g} {int((x>T).sum())}/{len(x)} {100*np.mean(x>T):.2f}%" for g,x in ((f"{g} {l}-{'' if u>9999 else u}",grp2(f,[g],l,u)) for g in("pr-human","held","docs-human") for l,u in((100,300),(300,10**9)))),"| repo",int((out[name][2]>T).sum()),"/",len(hi))
