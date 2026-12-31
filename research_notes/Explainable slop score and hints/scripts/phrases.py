import re,yaml
def tables(p): return yaml.safe_load(open(p).read().split("---\n")[1])["data"]
def lit(t): return re.escape(t.replace("’","'")).replace("'","['’]")
def alts(D,n): return "(?:"+"|".join(entry(D,e) for e in sorted(map(str,D[n]),key=len,reverse=True))+")"
def entry(D,e):
    e=e.strip(); st="^" if e[0]=="^" else ""; e=e.lstrip("^"); w=e.split(); o=""
    for i,x in enumerate(w):
        if x=="...": o+=r"(?:\S*\w\s+){0,3}?"; continue
        o+="".join(alts(D,y[1:-1]) if y[:1]=="{" else lit(y) for y in re.split(r"(\{[\w-]+\})",x) if y)+(r"\s+" if i<len(w)-1 else "")
    B=lambda c:r"\b" if c.isalnum() or c=="_" else ""
    return st+B(e[0])+o+B(e[-1])
def rx(D,n): return re.compile("(?i)"+alts(D,n))
