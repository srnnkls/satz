from hard import *
part=sys.argv[1]; i0,W0=pickle.load(open("m0.pkl","rb")); s0=score(ids[i0],W0,A[a])
def rounds(name,pick,N=1000,C0=.0005,C1=.0007,R_=3):
    s=s0
    for r in range(R_):
        i,W=solve(pick(s),N,C0,C1); s=score(ids[i],W,A[a])
        if r in(0,R_-1): judge(i,W,f"{name} r{r+1}")
    return i,W
if part=="1":
    for sh in(.1,.25,.5,1.): i,W=solve(np.full(len(a),T0*sh/len(a)),1000,.0005,.0007); judge(i,W,f"all human, share {sh}")
    for sh in(.1,.25,.5,1.): rounds(f"tilt 7, share {sh}",lambda s:tilt(s,sh,7.))
if part=="2":
    for sh in(.1,.25,.5): rounds(f"top 500, share {sh}",lambda s:top(s,sh,500))
    for sh in(.1,.25,.5,1.): rounds(f"top 3000, share {sh}",lambda s:top(s,sh,3000))
if part=="3":
    for tau in(4.,12.,20.): rounds(f"tilt {tau:.0f}, share .5",lambda s:tilt(s,.5,tau))
    for N in(1500,2500,4000): rounds(f"tilt 7, share .5, N {N}",lambda s:tilt(s,.5,7.),N=N)
if part=="4":
    for c in(.0003,.0015,.004): rounds(f"tilt 7, share .5, C1 {c}",lambda s:tilt(s,.5,7.),C1=c)
    for c in(.0015,.004): rounds(f"tilt 7, .5, N 2500, C {c}",lambda s:tilt(s,.5,7.),N=2500,C0=c,C1=c)
