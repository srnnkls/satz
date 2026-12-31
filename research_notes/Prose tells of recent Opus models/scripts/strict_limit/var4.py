from hard import *
part=sys.argv[1]; i0,W0=pickle.load(open("m0.pkl","rb")); s0=score(ids[i0],W0,A[a]); U=lambda sh:np.full(len(a),T0*sh/len(a))
bal=np.zeros(len(a)); da=dom[a]
for d in set(da): bal[da==d]=1/np.sqrt((da==d).sum())
bal*=T0/bal.sum()
def go(name,w,N,C0,C1): i,W=solve(w,N,C0,C1); judge(i,W,name,(.001,.0003,.0001,.00005)); return i,W
if part=="1":
    for N in(1500,2500,4000): go(f"even .5, N {N}",U(.5),N,.0005,.0007)
    for N in(1000,1500,2500): go(f"even .5, N {N}, C .0003",U(.5),N,.0003,.0003)
if part=="2":
    for sh in(.25,.5): go(f"even {sh} + top 3000 .1",U(sh)+top(s0,.1,3000),1000,.0005,.0007)
    go("even .5 + top 3000 .05",U(.5)+top(s0,.05,3000),1000,.0005,.0007); go("even .5 + top 8000 .15",U(.5)+top(s0,.15,8000),1000,.0005,.0007); go("even .5+top 3000 .1, N 1500",U(.5)+top(s0,.1,3000),1500,.0005,.0007); go("even .5+top 3000 .1, N 2500",U(.5)+top(s0,.1,3000),2500,.0005,.0007)
if part=="3":
    for sh in(.25,.5): go(f"by domain {sh}",bal*sh,1000,.0005,.0007)
    for c in(.0002,.0004,.0012): go(f"even .5, C1 {c}",U(.5),1000,.0005,c)
    go("even .5, N 700",U(.5),700,.0005,.0007)
if part=="4":
    for c0,c1 in((.0002,.0002),(.0002,.0005),(.0001,.0003),(.0001,.0001)): go(f"even .5, N 1000, C {c0} {c1}",U(.5),1000,c0,c1)
    go("even .5, N 2500, C .0002",U(.5),2500,.0002,.0002); go("even .5+top .1, N 1500, C .0002",U(.5)+top(s0,.1,3000),1500,.0002,.0002)
