import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from recall import *
for name,T in(("current",20),("new",35),("new",38),("new",40),("new",45)): sh,G,hr,dv=out[name]; f=n3 if name=="new" else new; print(f"{name} {T}: sealed {100*np.mean(sh>T):.3f}% | "+" ".join(f"{g} {100*np.mean(x>T):.0f}" for g,x in G.items())+f" | repo {int((hr>T).sum())}/{len(hr)} dev {int((dv>T).sum())} long PRs {int((grp2(f,['pr-human'],300,B)>T).sum())}/932")
nm=np.array([w for w in W3]); print({t:int((nm>=t).sum()) for t in(3.5,4,4.5,5)}); x=(AA>0).astype(np.float32).tocsr()[ai][:,J3]; s=np.asarray(x@W3).ravel()>40; print("names per flagged repo doc",{t:np.percentile(np.asarray(x[s][:,np.where(W3>=t)[0]].sum(1)).ravel(),[25,50,75,95]).tolist() for t in(4,4.5,5)})
