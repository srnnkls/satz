# sentences of a hunk: every running sentence up to the commented line, with its place, and whether the comment points at it
import re
HEAD=re.compile(r"^\s*(?:#+\s|=+\s|\.\. |:\w+:|\[\w+|//|---+\s*$|===+\s*$|\|)"); ITEM=re.compile(r"^(\s*(?:>\s*)*(?:[-*+.]+|\d+[.)])\s+(?:\[[ xX]\]\s*)?|\s*(?:>\s*)+)")
END=re.compile(r"(?<=[.!?:;])(?<!e\.g\.)(?<!i\.e\.)(?<!etc\.)(?<!vs\.)[\"')*_`\]]*\s+(?=[\"'(*_`\[]*[A-Z0-9`\[<])")
def clean(t):
    t=re.sub(r"<!--.*?-->|!\[[^\]]*\]\([^)]*\)|\{\{.*?\}\}|\{%.*?%\}"," ",t); t=re.sub(r"\[([^\]]*)\]\([^)\s]*(?:\s[^)]*)?\)",r"\1",t); t=re.sub(r"\[([^\]]*)\]\[[^\]]*\]",r"\1",t); t=re.sub(r":\w+:`([^`<]*)(?:<[^>]*>)?`",r"`\1`",t); t=re.sub(r"(?:https?://|link:|xref:)\S+"," Foo ",t)
    return t
def plain(t): # for the tagger
    t=clean(t); t=re.sub(r"`+[^`]+`+"," Foo ",t); t=re.sub(r"<[^>\n]+>"," ",t); t=re.sub(r"[*_]{1,3}(\S[^*_\n]*?)[*_]{1,3}",r"\1",t); return " ".join(t.split())
words=lambda t: len(re.findall(r"[A-Za-z][\w'’-]*",t))
def units(head,hunk,k,rst=False):
    "-> (doc lines, [dict(text, line, off, target, new)])"
    L=[(x[:1],x[1:]) for x in hunk if x[:1] in ("+"," ","")]; n=len(L); tgt=set(range(n-k,n)); fence=None; front=False; paras=[]; cur=[]
    for i,(s,t) in enumerate(L):
        m=re.match(r"\s*(```+|~~~+|----+\s*$|\.\.\.\.+\s*$)",t)
        if i==0 and t.strip() in("---","+++") and re.match(r"@@ -\S+ \+1\b",head): front=True; continue
        if front:
            if t.strip() in("---","+++"): front=False
            continue
        if fence:
            if t.strip().startswith(fence): fence=None
            continue
        if m: fence=m.group(1).strip()[:3]; paras.append(cur); cur=[]; continue
        if not t.strip() or HEAD.match(t) or (rst and re.match(r"\s{3,}\S",t) and not cur) or re.match(r"(?: {4}|\t)\S",t) and not cur and not ITEM.match(t): paras.append(cur); cur=[]; continue
        it=ITEM.match(t)
        if it: paras.append(cur); cur=[]
        cur.append((i,len(it.group(0)) if it else len(t)-len(t.lstrip())))
    paras.append(cur); U=[]
    for P in paras:
        if not P: continue
        T="";M=[]
        for i,o in P:
            x=L[i][1][o:]; M.append((len(T),i,o)); T+=x+" "
        cuts=[0]+[m.end() for m in END.finditer(T)]+[len(T)]
        for a,b in zip(cuts,cuts[1:]):
            x=T[a:b].strip()
            if not x: continue
            at=[q for q in M if q[0]<=a][-1]; lines={q[1] for q in M if q[0]<b}&{q[1] for j,q in enumerate(M) if (M[j+1][0] if j+1<len(M) else len(T))>a}
            U.append(dict(text=x,line=at[1]+1,col=a-at[0]+at[2]+1,lines=sorted(lines),target=bool(lines&tgt),new=all(L[j][0]=="+" for j in lines)))
    return [t for s,t in L],U
