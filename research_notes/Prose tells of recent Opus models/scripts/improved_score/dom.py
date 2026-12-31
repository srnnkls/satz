from pres import *
MIX["claude .7"]={"claude":.7,"gpt":.12,"gemini":.1,"deepseek":.05,"qwen":.02,"grok":.01}
def extra(share,total):
    nm,m,A=pickle.load(open("new.pkl","rb"))["train"]; ix={a:i for i,a in enumerate(nm)}; me=json.load(open("meta_train.json")); I=[];Y=[];K=[]
    for d in me:
        if d["name"] not in ix or m[ix[d["name"]]]<100: continue
        c=d["credit"]
        if d["period"]=="pair-new": 
            if c.startswith("claude") and "+" not in c: I.append(ix[d["name"]]);Y.append(1);K.append("pair")
        elif d["period"]=="pair-old" or (c=="none" and d["period"] in("-2014","2015-18","2019-22","2022-24")): I.append(ix[d["name"]]);Y.append(0);K.append("human")
        elif d["kind"]=="doc" and d["period"]=="2025-26" and (c.startswith("claude") or c in("codex","copilot","gemini","cursor")): I.append(ix[d["name"]]);Y.append(1);K.append(re.sub("claude:","",c) if "opus" in c else re.sub("claude:","",c).split(" ")[0])
    K=np.array(K);Y=np.array(Y);w=np.zeros(len(Y)); g=collections.Counter(K)
    val=lambda k:{"copilot":.5,"cursor":.5,"gemini":.3,"haiku":.3}.get(k,1.)
    sq={k:val(k)*np.sqrt(c) for k,c in g.items() if k!="human"}; t=sum(sq.values())
    for k in g: w[K==k]=(.5 if k=="human" else .5*sq[k]/t)/g[k]
    return A[I],m[I],Y,w*total*share,dict(g)
if __name__=="__main__":
    a=sys.argv[1]; header()
    for sh in {"1":(0.,.2),"2":(.5,1.)}[a]:
        w=weights(MIX["claude .7"]); e=extra(sh,w.sum()); 
        if sh==.2: print(e[4],e[0].shape)
        for N,c0,c1 in((1500,.0005,.0005),(800,.0005,.001)): fitp("claude .7",need=3,occ=4,sizes=(N,),C0=c0,C1=c1,extra=e[:4] if sh else None,name=f"repo share {sh}")
