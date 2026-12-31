# the sealed human half, opened once with the frozen model and limits
import pickle,numpy as np,hashlib,json,re,sys
from scipy.stats import beta
Z=json.load(open("frozen.json")); assert hashlib.sha1(open("final_v3.pkl","rb").read()).hexdigest()==Z["model_sha1"]
V=[str(v) for v in pickle.load(open("../v2/feat.pkl","rb"))[0]]; ix={v:i for i,v in enumerate(V)}; R,A=pickle.load(open("sealed.pkl","rb")); A=(A>0).astype(np.float32).tocsr(); n=np.array([r[3] for r in R]); dom=np.array([r[1] for r in R])
def sc(f): v,W=pickle.load(open(f,"rb")); return np.asarray(A[:,[ix[x] for x in v]]@np.asarray(W)).ravel()
s=sc("final_v3.pkl"); o=sc("../v2/final_v2.pkl"); np.save("sealed_scores.npy",s)
def ci(k,m): return (0 if k==0 else beta.ppf(.025,k,m-k+1)),beta.ppf(.975,k+1,m-k)
def show(name,x,T): k=int((x>T).sum()); l,h=ci(k,len(x)); print(f"{name:26s} max {T}: {k:4d} of {len(x)} = {100*k/len(x):.4f}%  (95%: {100*l:.4f} to {100*h:.4f})")
for T in(25,30,35,40,45,50,55,60,65,70): show("new model",s,T)
for T in(20,30,40,45,50): show("current model",o,T)
print("max of new",s.max(),"of current",round(float(o.max()),1))
for l,h in((100,200),(200,300),(300,500),(500,10**9)):
    k=(n>=l)&(n<h); [show(f"new, {l}-{h if h<10**9 else ''} words",s[k],T) for T in(30,50,65)]
print("by source at 30 and 50, 65")
for d in sorted(set(dom),key=lambda d:-np.mean(s[dom==d]>30)): x=s[dom==d]; print(f"  {d:18s} {len(x):5d}  {100*np.mean(x>30):5.2f}%  {int((x>50).sum())}  {int((x>65).sum())}  max {x.max():.0f}")
for i in np.argsort(-s)[:6]: src,d,k,w=R[i]; t=open(f"text/sealed/{src}_{d}_{int(k)//600}/{k}.md").read(); print("---",d,k,round(float(s[i]),1),w,"|",re.sub(r"\s+"," ",t)[:220])
