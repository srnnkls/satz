import glob,gzip,json,re,pickle,collections,random
from units import units,words,plain; from asks import strip,hit
EN=re.compile(r"(?i)\b(?:the|a|is|are|to|of|and|for|in|it|this|that|what|you|not)\b")
def case(r):
    k=1
    if r["ostart"] and r["oline"] and 0<r["oline"]-r["ostart"]<=12: k=r["oline"]-r["ostart"]+1
    if r.get("side")=="LEFT" or not r["hunk"] or r["hunk"][-1][:1]=="-": return None
    doc,U=units(r["head"],r["hunk"],k,r["path"].lower().endswith(".rst")); T=[u for u in U if u["target"]]
    if not T or sum(words(plain(u["text"])) for u in T)<6: return None
    t=" ".join(plain(u["text"]) for u in T)
    if len(EN.findall(t))<max(1,words(t)/12): return None
    return dict(r,say=strip(r["body"]),doc=doc,U=U,full=bool(re.match(r"@@ -0,0 \+1\b",r["head"])) and not r["cut"],late=r["_late"])
if __name__=="__main__":
    seen=set(); C=[]; late=set(open("late.txt").read().split()); n=0
    for f in sorted(glob.glob("arc/*.gz")):
        for l in gzip.open(f,"rt"):
            r=json.loads(l); n+=1
            if r["id"] in seen or len(r["body"])<8: continue
            seen.add(r["id"]); r["_late"]=f[4:-3]>="2025-10"; c=case(r)
            if c and (len(EN.findall(c["say"]))>0 or not c["say"]): C.append(c)
    for c in C: c["hit"]=hit(c["say"]) if c["say"] else None
    pickle.dump(C,open("cases.pkl","wb")); print(n,"comments,",len(C),"on running English text;",len({c["repo"] for c in C}),"repositories; possibly stuck:",sum(bool(c["hit"]) for c in C),collections.Counter(c["hit"] for c in C if c["hit"]),"late:",sum(bool(c["hit"]) and c["late"] for c in C),"new file:",sum(bool(c["hit"]) and c["full"] for c in C))
