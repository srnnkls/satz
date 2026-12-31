from lib import *
A=load("cand3.pkl"); A=A[A.genre.isin(["guide","readme"])&(A.w>=300)]
sh={"bare":("h",4),"split":("h",4),"semi":("s",10),"abs":("s",10),"br":("s",10)}
for k,(n,m) in sh.items():
    A["r"]=(100*A[k]/A[n]).where(A[n]>=m); d=A[A.half=="dev"]
    q=d[d.cls=="human"].r.quantile([.8,.9,.95]).round(1).tolist(); qp=d[d.cls=="praised"].r.quantile([.8,.9,.95]).round(1).tolist()
    print(k,"human p80/90/95",q,"praised",qp)
    for t in sorted({round(q[2]),round(qp[2]),round(q[1])}): print("   limit",t,{h[0]+"-"+c:round(100*(x.r>t).mean(),1) for (h,c),x in A.groupby(["half","cls"]) if c!="other"})
print("files with an alert",{c:round(100*(x.alert>0).mean(),1) for c,x in A.groupby("cls")})
for w in(500,800,1200): x=A[A.w>=w]; print("no example",w,{h[0]+"-"+c:(len(y),round(100*(y.eg==0).mean(),1)) for (h,c),y in x.groupby(["half","cls"])})
d=A[A.half=="dev"]; W=[c for c in A if c.startswith("w_")]
print(pd.DataFrame({c:[100*(x[w]/x.s.clip(lower=1)).mean() for w in W] for c,x in d.groupby("cls")},index=W).round(2).assign(ratio=lambda t:t.opus5/t[["praised","human"]].max(axis=1)).sort_values("ratio",ascending=False).round(2).to_string())
