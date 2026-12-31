from pres import *
MIX["claude .8"]={"claude":.8,"gpt":.1,"gemini":.05,"deepseek":.03,"qwen":.02}; MIX["even"]={"claude":.35,"gpt":.3,"gemini":.2,"deepseek":.1,"qwen":.05}
a=sys.argv[1]; header()
if a=="1": [fitp(m,sizes=(800,)) for m in("claude only","claude .8","even")]
if a=="2": [fitp("claude .6",need=k,occ=o,sizes=(800,)) for k,o in((9,8),(5,5),(3,4))]
if a=="3": [fitp("claude .6",sizes=(800,),C0=c0,C1=c1,name=f"C {c0} {c1}") for c0,c1 in((.001,.003),(.003,.03),(.01,.1))]
