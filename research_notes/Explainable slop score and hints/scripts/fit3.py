from three import *; import fit as FM, collections
rem={"remark":None,"i_argue":None,"figure":None,"ing_tail":None,"passive":None,"that_open":None}
import sent1 as S1
if not os.path.exists("tab3.pkl"):
    def t3(raw,ids): return pd.DataFrame({i:{k:1000*sum(bool(S1.MK[k].search(s.replace("’","'"))) for s,_ in raw[i]["s"])/max(1,raw[i]["w"]) for k in rem} for i in ids}).T
    pickle.dump((t3(D,list(GB.index)),t3(E,list(GS.index)),t3(RD,list(GD.index))),open("tab3.pkl","wb"))
for g,h in zip((GB,GS,GD),pickle.load(open("tab3.pkl","rb"))):
    for c in rem: g[c]=h[c]
for c in rem: FM.CAP[c]=max(g[c].quantile(.95) for g in(GB,GS,GD))+1e-9; FM.SC[c]=pd.concat([g[c] for g in(GB,GS,GD)]).std()+1e-9
CA=["p150","s35","s45","neg2","neg3","deny_say","post_not","colon_mid","dash_mid","dash_pair","semicolon","rel2","rel3","which_tail","insert50","and_open","same","abstract","modal2","rather","itself","remark","figure","i_argue","passive","that_open"]
tk=np.array(sorted(sb.group.unique())); lb=np.array(sorted(set(si.la)|set(si.lb))); rp=np.array(sorted(dp.repo.unique()))
parts=lambda t,l,r:[(GB,sb[sb.group.isin(t)]),(GS,si[si.la.isin(l)&si.lb.isin(l)]),(GD,dp[dp.repo.isin(r)])]
if __name__=="__main__":
    print(pd.DataFrame({c:zs(c) for c in rem}).T.round(2).to_string())
    rg=np.random.default_rng(2); cnt=collections.Counter(); W=[]
    for i in range(80): w=fitc(parts(*(set(rg.choice(v,len(v)//2,replace=False)) for v in(tk,lb,rp))),CA,l1=.02,l2=.02); W.append(w); cnt.update(c for c,x in zip(CA,w) if x>.03)
    m=np.mean(W,0); print("kept of 80:",{c:(cnt[c],round(float(m[i]),2)) for i,c in sorted(enumerate(CA),key=lambda z:-cnt[z[1]])})
    mD=near(GD,dp,.35)
    def cv(c,flat=False,seed=0):
        r=np.random.default_rng(seed); f=[{x:i%5 for i,x in enumerate(r.permutation(v))} for v in(tk,lb,rp)]; o=[[],[],[],[],[]]
        for i in range(5):
            tr=[(GB,sb[sb.group.map(f[0])!=i]),(GS,si[(si.la.map(f[1])!=i)&(si.lb.map(f[1])!=i)]),(GD,dp[dp.repo.map(f[2])!=i])]; w=np.ones(len(c)) if flat else fitc(tr,c)
            te=[(GB,sb[sb.group.map(f[0])==i]),(GB,near(GB,sb[sb.group.map(f[0])==i],.25)),(GS,near(GS,si[(si.la.map(f[1])==i)|(si.lb.map(f[1])==i)])),(GD,dp[dp.repo.map(f[2])==i]),(GD,mD[mD.repo.map(f[2])==i])]
            for j,(F,q) in enumerate(te):
                if len(q): o[j].append((ev(F,q,c,w),q.w.sum()))
        return [sum(a*b for a,b in z)/sum(b for _,b in z) for z in o]
    print("%-34s essays  equal-length  models(eq)  docs  docs(eq)"%"")
    for n,c,fl in(("score",["score"],True),("packed+joint (old marks)",["packed","which_tail"],True),("all candidates",CA,False),("all, weights 1",CA,True),("kept in 60+ of 80",[c for c in CA if cnt[c]>=60],False),("same, weights 1",[c for c in CA if cnt[c]>=60],True),("same + score",[c for c in CA if cnt[c]>=60]+["score"],False),("p150 s35",["p150","s35"],True),("p150 s35 neg2 colon",["p150","s35","neg2","colon_mid"],True),("p150 s35 neg2 colon dash_pair deny",["p150","s35","neg2","colon_mid","dash_pair","deny_say"],True)):
        z=np.mean([cv(c,fl,s) for s in range(4)],0); print("%-34s"%n,"  ".join("%.3f"%x for x in z),c if len(c)<13 else "")
