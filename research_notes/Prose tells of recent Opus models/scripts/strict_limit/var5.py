from hard import *
part=sys.argv[1]; U=lambda sh:np.full(len(a),T0*sh/len(a)); P=(.005,.001,.0003,.0001,.00005)
go=lambda name,w,N,C0,C1:judge(*solve(w,N,C0,C1),name,P)
if part=="1": go("no new texts, N 1000",U(0.),1000,.0005,.0007); go("no new texts, N 2500, C .0002",U(0.),2500,.0002,.0002); go("even .5, N 1500, C .0002",U(.5),1500,.0002,.0002)
if part=="2":
    for sh in(.5,1.): go(f"even {sh}, N 2500, C .0002",U(sh),2500,.0002,.0002)
    go("even .5, N 2500, C .0001",U(.5),2500,.0001,.0001)
if part=="3":
    r=np.random.default_rng(1)
    for f in(.12,.5): k=r.random(len(a))<f; go(f"only {f:.0%} of the new texts",U(.5)*k/k.mean(),2500,.0002,.0002)
    go("even .5, N 3500, C .0002",U(.5),3500,.0002,.0002)
