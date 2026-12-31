from hard import *
i,W=solve(np.full(len(a),T0*.5/len(a)),2500,.0002,.0002); W=np.round(W,1); k=np.abs(W)>=.1; i,W=i[k],W[k]; J=ids[i]; o=np.argsort(-W); pickle.dump(([str(V[j]) for j in J],W),open("final_v3.pkl","wb")); print(len(J),"entries",(W>0).sum(),"up; range",W.max(),W.min(),"median size",np.median(np.abs(W)))
judge(i,W,"rounded",(.005,.001,.0003,.0001,.00005))
s=score(J,W,A[b]); n_=hn[b]; dv=[(score(J,W,cut(g,100)[0]),cut(g,100)[1]) for g in HUM]; al=np.concatenate([s]+[x for x,_ in dv]); an=np.concatenate([n_]+[m_ for _,m_ in dv])
print("limit: hits among",len(al),"human texts (part B and dev), and by length 100-199, 200-299, 300-499, 500-999, 1000+",[int(((an>=l)&(an<h_)).sum()) for l,h_ in((100,200),(200,300),(300,500),(500,1000),(1000,1e9))])
for T in(25,30,35,40,45,50,55,60,65,70): print(T,int((al>T).sum()),f"{100*np.mean(al>T):.4f}%","|",*[f"{100*np.mean(al[(an>=l)&(an<h_)]>T):.3f}" for l,h_ in((100,200),(200,300),(300,500),(500,1000),(1000,1e9))])
x=np.sort(al)[::-1]; q=[(p,x[int(p*len(x))]) for p in(.003,.001,.0003)]; sl=(q[2][1]-q[0][1])/np.log(q[0][0]/q[2][0]); print("tail falls by e every",round(sl,2),"points; expected limit for .01%, .004%, .001%:",[round(q[1][1]+sl*np.log(.001/p),1) for p in(.0001,.00004,.00001)])
print("names per flagged AI file by weight:",{t:(int((W>=t).sum()),float(np.median(np.concatenate([np.asarray((B(cut(g,100)[0])[:,J[W>=t]]).sum(1)).ravel()[score(J,W,cut(g,100)[0])>30] for g in AI["repo Claude"]])))) for t in(3,3.5,4,4.5,5,5.5,6)})
print("top",[f"{V[J[j]]} {W[j]}" for j in o[:50]]); print("bottom",[f"{V[J[j]]} {W[j]}" for j in o[::-1][:50]])
