# hits per 1,000 words in AI drafts before and after expert editing (LAMP, non-fiction), and in Opus/human same-brief pairs
import subprocess,json,os,collections
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
def run(d):
    r=subprocess.run([B,"lint","--format","json",d],cwd=S+"gram/cfg2",capture_output=True,text=True); return collections.Counter(x["rule"] for x in json.loads(r.stdout or "[]")),sum(len(open(f"{d}/{f}").read().split()) for f in os.listdir(d))
R={}
for n in("lampnf-pre","lampnf-post"):
    c=collections.Counter();w=0
    for h in("dev","test"): a,b=run(S+f"q/bench/{h}/{n}"); c+=a; w+=b
    R[n]=(c,w)
R["pair-human"]=run(S+"more/pairs/human"); R["pair-opus"]=run(S+"more/pairs/opus")
for r in sorted({r for c,_ in R.values() for r in c}): print(f"{r:16s}"," ".join(f"{k} {c[r]} ({1000*c[r]/w:.2f}/k)" for k,(c,w) in R.items()))
