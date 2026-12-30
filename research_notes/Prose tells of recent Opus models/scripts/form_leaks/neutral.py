# usage: neutral.neutral(text): running sentences only. Headings, lists, tables, quotes, code, links, emphasis, dashes and punctuation style removed.
import re
def sentences(t):
    t=re.sub(r"(?s)\A---\n.*?\n---\n","",t); t=re.sub(r"(?s)```.*?(```|$)|~~~.*?(~~~|$)|<!--.*?-->","\n\n",t); out=[]
    for p in re.split(r"\n\s*\n",t):
        if re.match(r"\s*([-*+]\s|[#|>:<]|\d+[.)]\s|!\[|\[!|\{|\$)",p) or re.match(r" {4}|\t",p): continue
        if re.search(r"(?m)^\s*([-*+]|\d+[.)])\s|^\s*\||^=+$|^-+$|^#",p): continue
        p=re.sub(r"!\[[^\]]*\]\([^)]*\)"," ",p); p=re.sub(r"\[([^\]]*)\]\([^)]*\)|\[([^\]]*)\]\[[^\]]*\]",lambda m:m[1] or m[2] or "",p); p=re.sub(r"<[^>]+>|https?://\S+"," ",p); p=re.sub(r"`[^`]*`","Foo",p); p=re.sub(r"[*_]{1,3}(?=\S)|(?<=\S)[*_]{1,3}","",p); p=" ".join(p.split())
        for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z\"'(])",p):
            if s.endswith(":"): s=s[:-1]
            s=re.sub(r"\s*(—|–|--|;)\s*",", ",s); s=re.sub(r"[()\"“”!?…]","",s).strip(" .,")
            if 5<=len(s.split())<=45: out.append(s+".")
    return out
def neutral(t,n):
    o=[]; k=0
    for s in sentences(t):
        o.append(s); k+=len(s.split())
        if k>=n: return "\n\n".join(" ".join(o[i:i+4]) for i in range(0,len(o),4))+"\n"
