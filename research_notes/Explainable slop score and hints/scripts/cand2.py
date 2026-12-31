import re,numpy as np; C=lambda p:re.compile(p,re.I)
N=r"\b(?:not|no|never|nothing|none|neither|nor|without|cannot|nobody|\w+n['’]t)\b"; L=r"^(?:[^\s:;—]+ ){4,}"; J=r"(?:;|—|:\s|\s[–-]\s|\([^()]*\s[^()]*\))"
SENT={"colon_mid":C(L+r"[^\s:;—]+: (?:\S+ ){3}"),"dash_mid":C(L+r"[^\s:;—]*\s?(?:—|–)\s?\S"),"dash_pair":C(r"(?:—|\s–\s).+(?:—|\s–\s)"),"semicolon":C(r"; "),
"neg2":C(f"{N}.*{N}"),"neg3":C(f"{N}.*{N}.*{N}"),"deny_say":C(r"\b(?:is|are|was|were|do|does|did|has|have|can|will|would|should)(?:n['’]t| not)\b[^.;:—]{2,80}(?:[;:—]|, (?:it|they|but|he|she|we|you)\b)"),"post_not":C(r", not (?:\w+)"),"not_but":C(r"\bnot (?:just |only |merely |simply )?[^.;:,]{2,60},? but\b"),"contrast_all":C(r", not \w|\bnot (?:just |only |merely |simply )?[^.;:,]{2,60},? but\b|\b(?:is|are|was|were|do|does|did|has|have|can|will|would|should)(?:n['’]t| not)\b[^.;:—]{2,80}(?:[;:—]|, (?:it|they|but)\b)"),
"rather":C(r"\b(?:rather than|instead of)\b"),"insert80":C(r"(?:—|\s[–-]\s)[^—]{80,}(?:—|\s[–-]\s).|\([^()]{80,}\)\s*\w"),"insert50":C(r"(?:—|\s[–-]\s)[^—]{50,}(?:—|\s[–-]\s).|\([^()]{50,}\)\s*\w"),"packed":C(f"{J}.*{J}.*{J}.*{J}|;.*;"),"joint3":C(f"{J}.*{J}.*{J}"),
"rel3":C(r"\b(?:which|that|who|whose|where)\b.*\b(?:which|that|who|whose|where)\b.*\b(?:which|that|who|whose|where)\b"),"rel2":C(r"\b(?:which|that|who|whose|where)\b.*\b(?:which|that|who|whose|where)\b"),"which_tail":C(r", which\b"),
"same":C(r"\bthe (?:same|very|other|one)\b"),"itself":C(r"\b(?:alone|itself|themselves|exactly|precisely|merely|simply|already|actually)\b"),"and_open":C(r"^(?:and|but|so|yet|or)\b"),"cleft":C(r"\bwhat (?:\w+ ){1,6}(?:is|are|was)\b|\bit is (?:\w+ ){1,4}that\b|^(?:the \w+ (?:\w+ ){0,4})is that\b"),"there_is":C(r"\bthere (?:is|are|was|were)\b"),"being":C(r"\bbeing\b"),"comma4":C(r",.*,.*,.*,"),"of3":C(r"\bof\b.*\bof\b.*\bof\b"),"this_bare":C(r"^(?:this|that|these|those) (?:is|are|was|means|makes|gives|allows|lets|keeps|will|can|has)\b"),"it_open":C(r"^it\b"),"semi_neg":C(N+r"[^.;]*; "),"abstract":C(r"\b(?:the|a|an|one|that|this|its|their) (?:\w+ )?(?:question|answer|point|cost|price|case|reason|difference|problem|gap|trade-?off|argument|choice|risk|fact|effect|part|kind|sort|way|thing|shape|edge|logic)\b"),"modal2":C(r"\b(?:can|could|may|might|would|should|must)\b.*\b(?:can|could|may|might|would|should|must)\b"),"if_when":C(r"^(?:if|when)\b"),"so_that":C(r"\bso that\b|\bso \w+ (?:can|does|is)\b")}
def f(d):
    w=max(1,d["w"]); t=d["s"]; o={k:1000*sum(bool(r.search(s)) for s,_ in t)/w for k,r in SENT.items()}; n=np.array([x for _,x in t] or [0]); p=np.array(d["p"] or [0]); b=np.array(d["big"] or [0])
    for k in(25,30,35,40,45,50): o[f"s{k}"]=1000*(n>k).sum()/w
    o["sx30"]=1000*np.clip(n-30,0,None).sum()/w/10
    for k in(60,80,100,120,150,200): o[f"p{k}"]=1000*(p>k).sum()/w
    o["px80"]=1000*np.clip(p-80,0,None).sum()/w/40
    for k in(40,60,80): o[f"i{k}"]=1000*(b>k).sum()/w
    return o
