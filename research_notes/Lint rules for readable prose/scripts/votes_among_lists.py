import re,sys; sys.argv=["x"]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"votes.py")).read(); exec(src[:src.index('for name,d,ys in')])
it=re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*(?:\n(?!\s*(?:[-*+]|\d+[.)])\s|\s*$).*)*)",re.M)
def longest(t):
    t=re.sub(r"```.*?```"," ",t,flags=re.S); return max([len(re.sub(r"`[^`]*`","x",m).split()) for m in it.findall(t)] or [0])
for name,d,ys in(("votes",se,["y"]),("llm",hs,["y_helpfulness","y_coherence"])):
    d=d[d.words>=100].copy(); d["it"]=d.text.astype(str).map(longest); d["np"]=d.text.astype(str).map(lambda t:len(it.findall(t)))
    for y in ys:
        print("##",name,y); print("  has a list, against none          ",pair(d,d.np>=2,y))
        L=d[d.np>=2]
        for k in(40,60,80,100,150): print(f"  among answers with a list, item > {k:3d} words {100*(L.it>k).mean():5.1f}%",pair(L,L.it>k,y))
