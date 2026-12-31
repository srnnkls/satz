# retraining with hard human texts: mined on part A of the mining half, judged on part B
import sys,os,time; sys.path.insert(0,"../v2"); H3=os.getcwd(); os.chdir("../v2")
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): 
    from dom import *; import fit,pres
art=np.array([bool(re.search(r"\bhttps?\b|\bwww\b|^x$|\bcom\b",v)) for v in V]); w0=weights(MIX["claude .7"]); XE,nE,yE,wE,_=extra(.5,w0.sum()); BX=B(X); ok,sg=fit.lean(BX,w0,(),3,4); ok&=~art; ids=np.where(ok)[0]; sg=sg[ok]
me=json.load(open("meta_train.json")); os.chdir(H3)
R,A=pickle.load(open("mine.pkl","rb")); A=B(A); hn=np.array([r[3] for r in R],float); dom=np.array([r[1] for r in R]); meta={(m[1],m[2],str(m[3])):m[4] for f in __import__("glob").glob("meta/*.pkl") for m in pickle.load(open(f,"rb"))}; ga=np.array([int(meta[(r[0],r[1],r[2])])%2 for r in R]); SW=int(os.environ.get("SWAP","0")); a=np.where(ga==SW)[0]; b=np.where(ga==1-SW)[0]
BP=sp.vstack([BX[:,ok],B(XE)[:,ok],A[a][:,ok]]).tocsr(); NN=np.r_[n,nE,hn[a]]; YY=np.r_[y,yE,np.zeros(len(a))]; T0=w0.sum(); base=np.r_[w0,wE]
FL=lambda nn:np.c_[nn/1000,np.log(np.maximum(nn,50)/300)]
u=base/base.sum(); mu=BP[:len(base)].T@u; sd=np.sqrt(np.maximum(mu-mu**2,1e-9)); Z=sp.hstack([BP@sp.diags(1/sd),sp.csr_matrix(FL(NN))]).tocsr(); K=len(ids)
def solve(wh,N,C0,C1,idx=None):
    """wh: weights of part A's human texts. two rounds: choose N entries, then their weights"""
    w=np.r_[base,wh]; tr=np.where((w>0)&(NN>=100))[0]; idx=np.arange(K) if idx is None else idx
    f=lambda C,I:LogisticRegression(C=C,max_iter=250).fit(Z[tr][:,np.r_[I,K,K+1]],YY[tr],sample_weight=w[tr]).coef_[0][:-2]
    c=f(C0,idx); g=c*sg[idx]>0; idx=idx[np.argsort(-np.abs(c)*g)[:min(N,g.sum())]]; c=f(C1,idx); g=c*sg[idx]>0; idx=idx[g]; W=c[g]/sd[idx]; W*=10/np.abs(W).max(); return idx,W
AI={"repo Claude":[k for k in G if k.startswith("repo ") and k[5:] not in("codex","copilot","gemini","cursor")],"repo 4.x":[k for k in G if re.match(r"repo opus 4",k)],"PRs":[k for k in G if k.startswith("PR opus")],"essays":[k for k in G if k.startswith("essay")]}
def score(J,W,M_): return np.asarray(B(M_)[:,J]@W).ravel()
def judge(idx,W,name,ps=(.005,.001,.0003,.0001)):
    J=ids[idx]; hb=score(J,W,A[b]); dv={g:score(J,W,cut(g,100)[0]) for g in HUM}; al=np.sort(np.concatenate([hb,*dv.values()]))[::-1]
    S={k:np.concatenate([score(J,W,cut(g,300)[0]) for g in L]) for k,L in AI.items()}; S["PRs short"]=np.concatenate([score(J,W,cut(g,100,300)[0]) for g in AI["PRs"]]); S["essays short"]=np.concatenate([score(J,W,cut(g,100,300)[0]) for g in AI["essays"]])
    print(f"{name:34s} {len(idx):5d}",end="",flush=False)
    for p in ps: t=al[int(p*len(al))]; print(f" | {p:.2%} T{t:5.1f}: "+" ".join(f"{100*np.mean(x>t):3.0f}" for x in S.values()),end="")
    print(flush=True); return S
def tilt(s,share,tau): e=np.exp((s-s.max())/tau); return e/e.sum()*T0*share
def top(s,share,k): w=np.zeros(len(s)); w[np.argsort(-s)[:k]]=1; return w/w.sum()*T0*share
if __name__=="__main__":
    print("candidates",K,"part A",len(a),"part B",len(b),"| order:",list(AI)+["PRs short","essays short"])
    v2,W2=pickle.load(open("../v2/final_v2.pkl","rb")); pos={x:i for i,x in enumerate(V)}; cx={j:i for i,j in enumerate(ids)}; judge(np.array([cx[pos[x]] for x in v2 if pos[x] in cx]),np.array([w for x,w in zip(v2,W2) if pos[x] in cx]),"current model")
    s0=np.zeros(len(a)); t=time.time(); z=np.zeros(len(a)); i,W=solve(z,1000,.0005,.0007); judge(i,W,"refit, no new texts"); print(round(time.time()-t),"s"); pickle.dump((i,W),open("m0.pkl","wb"))
