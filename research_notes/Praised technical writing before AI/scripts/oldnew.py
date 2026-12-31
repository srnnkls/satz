import json,subprocess,collections; from concurrent.futures import ThreadPoolExecutor
import os; S=os.environ["WORK"]+"/"; N=os.environ["SATZ"]; O=S+"praise/oldt/release/satz"
R=["joined-colon","joined-dash","stacked-negation","denied-alternative","slop"]
D=[S+f"q/bench/{h}/{g}" for h in("dev","test") for g in("docs-human","repo-human","repo-opus4","repo-opus5")]+[S+"q/fresh/OpusFable5x"]
def f(a):
    b,d=a; r=subprocess.run([b,"lint","--format","json","--enable",",".join(R),"--disable","duplicate-heading,duplicate-content,similar-content,semantic-content,outdated-reference",d],capture_output=True,text=True)
    return [(x["rule"],x["path"],x["line"],x["column"],x["message"]) for x in json.loads(r.stdout)]
with ThreadPoolExecutor(3) as e: a=list(e.map(f,[(N,d) for d in D])); b=list(e.map(f,[(O,d) for d in D]))
print("identical:",[sorted(x)==sorted(y) for x,y in zip(a,b)],"findings",sum(map(len,a)),collections.Counter(r for x in a for r,*_ in x))
