import re,pickle,os,numpy as np,pandas as pd; from cand2 import C,N
NG=r"\b(?:not|no|never|nothing|none|neither|nor|without|cannot|nobody|\w+n['’]t)\b"; AUX=r"(?:is|are|was|were|do|does|did|has|have|had|can|could|will|would|should|must|need)"
INTRO=re.compile(r"\b(?:following|follows?|below|example|examples|like this|one of|note|see|values?|options?|includes?|included|including)\b[^:]{0,40}$",re.I)
def cln(s,na,nb,strict=True):
    i=s.find(": ")
    if i<0 or "{" in s[:i]: return False
    x,y=s[:i],s[i+2:]
    if len(x.split())<na or len(y.split())<nb: return False
    if not strict: return True
    return not INTRO.search(x) and not re.search(r"^[^:;.]*,[^:;.]*,[^,:;.]*\b(?:and|or)\b",y)
PT={
"colon":lambda s:cln(s,4,5),
"colon_all":lambda s:cln(s,4,3,False),
"dash":lambda s:bool(re.search(r"\w[^\w\s]*(?: ?— ?| – )[^\w\s]*\w",s)) and len(re.split(r"—| – ",s,maxsplit=1)[0].split())>=3,
"neg2":lambda s:len(re.findall(NG,s,re.I))>=2,
"neg2b":lambda s:len(re.findall(NG,re.sub(r"\bnot only\b|\bno longer\b|\bno one\b|\bif not\b|\bwhether or not\b|\bneither\b[^.;]*?\bnor\b|\b(?:cannot|can['’]t|not) (?=\w+ without)","NEG not ",s,flags=re.I) if False else re.sub(r"\bneither\b([^.;]*?)\bnor\b",r"neither\1",s,flags=re.I),re.I))>=2,
"notY":lambda s:bool(re.search(r", (?:and |but )?not (?!only|just|to mention|that|because|least|unlike|surprising|yet|all|every|always|necessarily|sure)[^.;:,]{1,70}(?:[.;:,)—!?]|$)",s,re.I)),
"deny":lambda s:bool(re.search(r"\b"+AUX+r"(?:n['’]t| not) [^.;:—,]{2,80}(?:[;:—]|, but) *(?:it|they|this|that|he|she|we|you|rather|instead)\b",s,re.I)) or bool(re.search(r"\bnot (?:just |only |merely |simply )?[^.;:,—]{2,60},? but\b",s,re.I)),
"insert":lambda s:bool(re.search(r"(?:—|\s–\s)[^—–]{45,}(?:—|\s–\s).|\([^()]{60,}\),? \w",s)),
"figure":lambda s:bool(re.search(r"\b(?:load-bearing|hinges? on|do(?:es|ing)? (?:the |real |all the |its )work|cuts? (?:against|both ways)|turns? on (?:a|the|whether|how|what)|leans? on|bites?|ledger|the floor|earns? (?:its|the|their)|pays? for (?:it|the|its)|buys? (?:you|us|time|nothing|little|a )|carr(?:y|ies) the|rests? on|the shape of|the price of|surfaces?|the (?:gap|seam|trap|hazard) )\b",s,re.I)),
"candor":lambda s:bool(re.search(r"\b(?:to be (?:clear|honest|fair|precise)|honest(?:ly)?|candid(?:ly)?|admittedly|pretend\w*|worth (?:saying|stating|naming|noting|knowing|pausing)|(?:must|should|has to) be (?:said|stated|admitted|noted)|the (?:real|hard|harder|deeper|genuine|honest|interesting|whole) (?:question|point|problem|answer|issue|work|cost|test|risk|part|reason|difference|distinction))\b",s,re.I)),
}
LEN=[35,40,45,50]
def ff(d):
    w=max(1,d["w"]); S=[(s.replace("’","'"),n) for s,n in d["s"]]; M={k:np.array([g(s) for s,_ in S],bool) if S else np.zeros(0,bool) for k,g in PT.items()}; o={k:1000*v.sum()/w for k,v in M.items()}
    n=np.array([x for _,x in S] or [0.]); p=np.array(d["p"] or [0.])
    for k in LEN: o[f"s{k}"]=1000*(n>k).sum()/w
    for k in(100,120,150): o[f"p{k}"]=1000*(p>k).sum()/w
    o["semi"]=1000*sum("; " in s for s,_ in S)/w; o["two"]=1000*(sum(M[k].astype(int) for k in("colon","dash","neg2","notY","deny"))>=2).sum()/w if S else 0
    return o
CO=list(PT)+[f"s{k}" for k in LEN]+["p100","p120","p150","semi","two"]
