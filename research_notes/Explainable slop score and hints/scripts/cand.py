import re,pickle,numpy as np,pandas as pd,sys
from base import P,acc,M; from si_fit import r as SR,m as MM,wc
from scipy.stats import spearmanr
C=lambda p:re.compile(p,re.I); N=r"\b(?:not|no|never|nothing|none|neither|nor|cannot|\w+n['’]t)\b"
PAT={
"colon_clause":C(r"[a-z]: (?!\")(?:[a-z]+ ){4}"),"colon_short_lead":C(r"^(?:[\w'’,-]+ ){1,9}[\w'’-]+: [a-z]"),"colon_any":C(r"\w: \w"),
"semi_contrast":C(N+r"[^.;]*;"),"semi_any":C(r";"),"dash_any":C(r"—|\s–\s"),
"not_but":C(r"\bnot (?:just |only |merely |simply )?[^.;:,]{2,60},? but\b"),"post_not":C(r", not (?:a|an|the|by|to|in|on|for|from|just|because|that|what|how|as|its|their|\w+ing|\w+)\b"),"deny_then_say":C(r"\b(?:is|are|was|were|do|does|did|has|have|can|will|would|should)(?:n['’]t| not)\b[^.;:—]{2,80}[;:—]"),
"rather_than":C(r"\brather than\b|\binstead of\b"),"open_neg":C(r"^(?:no|not|none|nothing|neither|never)\b"),"no_x":C(r"\bno \w+"),
"neg_any":C(N),"neg_2":C(N+".*"+N),
"cleft_what":C(r"\bwhat (?:\w+ ){1,6}(?:is|are|was|matters)\b"),"cleft_it":C(r"\bit is (?:\w+ ){1,4}that\b"),
"the_same":C(r"\bthe same\b"),"abstract_head":C(r"\b(?:the|a|an|one|that|this|its|their) (?:\w+ )?(?:question|answer|point|cost|price|case|reason|difference|problem|test|line|gap|trade-?off|claim|argument|choice|burden|risk|rule|fact|effect|result|part|kind|sort|way|thing|work|moment|space|shape|weight|edge|logic|bargain|promise)\b"),
"each_every":C(r"\b(?:each|every|any|all|whoever|whatever|anyone|everyone|nobody|someone)\b"),
"personif":C(r"\b(?:the|a|an|this|that|its) (?:\w+ )?\w+ (?:carries|asks|tells|knows|wants|decides|sits|lives|earns|buys|pays|refuses|invites|rewards|punishes|hides|owes|holds|keeps|leaves|makes|turns|does the|speaks|answers|promises|inherits|absorbs|swallows|vanish\w*|survives?)\b"),
"short_sent":C(r"^(?:\S+\s+){1,6}\S+$"),"if_then":C(r"^if\b"),"so_clause":C(r", so \b|; so\b"),"and_open":C(r"^(?:and|but|so|yet|or)\b"),
"tric_np":C(r"\b\w+(?: \w+){0,3}, \w+(?: \w+){0,3},? (?:and|or) \w+"),"apposition":C(r", (?:a|an|the) [^,.;:]{8,70}(?:,|\.$)"),"which_tail":C(r", which\b"),
"cant_do":C(r"\b(?:cannot|can['’]t|could not|does not|do not|did not|doesn['’]t|don['’]t|didn['’]t)\b"),"only":C(r"\bonly\b"),"still":C(r"\bstill\b"),"already":C(r"\balready\b"),"alone_itself":C(r"\b(?:alone|itself|themselves|exactly|precisely|merely|simply)\b"),"whose":C(r"\bwhose\b"),"where":C(r"\bwhere\b"),"who":C(r"\bwho\b"),
"concrete_num":C(r"\b\d"),"name":re.compile(r"(?<=[a-z,] )[A-Z][a-z]+"),"example":C(r"\b(?:for example|for instance|such as|e\.g\.)"),"we_you":C(r"\b(?:you|we|i|your|our|my)\b"),"quote":C(r"[\"“]")}
def para_feats(S,p):
    o={}; return o
def f(d):
    t=[s for s,_ in d["s"]]; w=max(1,d["w"]); n=max(1,len(t)); o={k:1000*sum(bool(r.search(s)) for s in t)/w for k,r in PAT.items()}
    # repeated content words: share of 60-word windows in which one word of 5+ letters stands four times
    W=[x for x in re.findall(r"[a-z']+",("\n".join(t)).lower())]; import collections
    q=[x if len(x)>=5 else None for x in W]; o["rep4_in_80"]=np.mean([max(collections.Counter(z for z in q[i:i+80] if z).values() or [0])>=4 for i in range(0,max(1,len(q)-79),20)] or [0]); o["rep_max"]=np.mean([max(list(collections.Counter(z for z in q[i:i+80] if z).values()) or [0]) for i in range(0,max(1,len(q)-79),20)] or [0])
    L=[a for _,a in d["s"]]; o["short_after_long"]=1000*sum(L[i]<=9 and L[i-1]>=22 for i in range(1,len(L)))/w; o["para120"]=1000*sum(x>120 for x in d["p"])/w; o["words_per_para"]=np.mean([x for x in d["p"] if x>=10] or [0]); return o
if __name__=="__main__":
    D=pickle.load(open(M+"feat_raw.pkl","rb")); q=P[(P.set=="slopbench")&~P.sealed].reset_index(drop=True); ids=set(q.a)|set(q.b); F=pd.DataFrame({i:f(D[i]) for i in ids}).T
    E=pickle.load(open(M+"feat_raw_si.pkl","rb")); e=SR[SR.domain=="essay"]; G=pd.DataFrame({i:f(E[i]) for i in e.index}).T; G=(G-G.groupby(e.scenario_id).transform("mean"))/G.std().replace(0,1); A=G.groupby(e.model).mean(); y=-MM.crowd_elo[A.index]; w=np.minimum(MM.crowd_games,100)[A.index]
    s=np.sign(np.array([D[a]["w"]-D[b]["w"] for a,b in zip(q.a,q.b)])); Z=(F.loc[q.a].reset_index(drop=True)-F.loc[q.b].reset_index(drop=True)).mul(s,axis=0); Y=(q.slop+q.rev+q.qual).astype(float)*s; R=Z-Z.groupby(q.cmp).transform("mean"); Yr=Y-Y.groupby(q.cmp).transform("mean")
    lp=P[(P.set=="lamp")&P.close]; ids2=set(lp.a)|set(lp.b); FL=pd.DataFrame({i:f(D[i]) for i in ids2}).T
    T=pd.DataFrame({"sb_pairs":{c:acc(F[c],q) for c in F},"sb_within":{c:spearmanr(R[c],Yr)[0] for c in F},"models87":{c:wc(A[c],y,w) for c in F},"lamp":{c:acc(FL[c],lp) for c in F},"per1000_opus":F.mean()}); T["m"]=(T.sb_pairs-.5)+T.sb_within+T.models87; print(T.sort_values("m",ascending=False).round(2).to_string())
