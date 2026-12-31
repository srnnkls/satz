import sys; sys.path[:0]=["../v2"]; import os; os.chdir("../v2"); 
from banv import V,J,W,new; from common import *; os.chdir("../h3")
R,A=pickle.load(open("mine.pkl","rb")); s=new(A,None); dom=np.array([r[1] for r in R]); n=np.array([r[3] for r in R])
if __name__=="__main__":
    print("mining half, current model",len(s)); 
    for T in(20,30,40,45,50,60): print(T,int((s>T).sum()),f"{100*np.mean(s>T):.3f}%","300+:",int((s[n>=300]>T).sum()),f"{100*np.mean(s[n>=300]>T):.3f}%")
    for d in sorted(set(dom),key=lambda d:-np.mean(s[dom==d]>20)): x=s[dom==d]; print(f"{d:18s} n {len(x):5d} median words {np.median(n[dom==d]):5.0f} | above 20 {100*np.mean(x>20):5.2f}% 30 {100*np.mean(x>30):5.2f}% 40 {int((x>40).sum()):3d} 50 {int((x>50).sum()):3d} | max {x.max():.0f}")
    for i in np.argsort(-s)[:14]: src,d,k,w=R[i]; t=open(f"text/mine/{src}_{d}_{int(k)//600}/{k}.md").read(); print("\n---",d,k,"score",round(float(s[i])),"words",w,"|",re.sub(r"\s+"," ",t)[:330])
