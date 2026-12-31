from pres import *
MIX["claude .7"]={"claude":.7,"gpt":.12,"gemini":.1,"deepseek":.05,"qwen":.02,"grok":.01}
header()
for N in(800,400,1500):
    o=fitp("claude .7",need=3,occ=4,sizes=(N,),C0=.0005,C1=.001 if N<1500 else .0005,show=False)[N]; J,W=o[:2]
    mk=lambda w:(lambda A,m:np.asarray(B(A)[:,J]@w).ravel())
    report(mk(W),f"{len(J)} weights"); a=np.abs(W); report(mk(np.sign(W)),f"{len(J)} two lists, +-1")
    q=np.sign(W)*np.digitize(a,np.quantile(a,[.5,.85]))+np.sign(W); report(mk(q),f"{len(J)} +-1,2,3")
    for D in(3,5): q=np.sign(W)*np.clip(np.round(a/np.median(a)*D/2),1,D); report(mk(q),f"{len(J)} integers to {D}")
