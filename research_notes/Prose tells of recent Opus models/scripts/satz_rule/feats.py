import re,pickle,numpy as np,scipy.sparse as sp
RUN=re.compile(r"\w+"); APO=re.compile(r"\w+(?:'\w+)*")
def grams(s):
    # words and pairs a sentence holds, matched as satz's (word ...) does: whole words, any case, a pair apart by whitespace only
    s=s.lower().replace("\u2019","'"); o=set(RUN.findall(s)); o.update(APO.findall(s)); T=s.split(); prev=None
    for t in T:
        r=[m for m in APO.finditer(t)]; w=[m for m in RUN.finditer(t)]
        first={x[0].group() for x in (r,w) if x and x[0].start()==0}
        if prev: o.update(f"{a} {b}" for a in prev for b in first)
        prev={x[-1].group() for x in (r,w) if x and x[-1].end()==len(t)}
    return o
def doc(ss):
    out=[]; [out.extend(grams(s)) for s in ss]; return out
