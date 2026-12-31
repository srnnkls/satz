import os
import re,numpy as np,pandas as pd; from cand2 import SENT,C,N
M=os.environ["WORK"]+"/m/"
MK=dict(SENT); MK.update({
"remark":C(r"\b(?:honest(?:ly|y)?|candid(?:ly|our)?|to be (?:clear|fair|precise|sure|honest)|pretend\w*|admittedly|it (?:must|should|needs to|has to) be (?:said|stated|admitted|noted|acknowledged)|worth (?:saying|stating|noting|naming|pausing|asking|being)|deserves? (?:a|an|to be|attention|mention)|the (?:real|hard|harder|deeper|central|key|crucial|genuine|interesting|honest) (?:question|point|problem|answer|issue|work|cost|test|risk|part|challenge|distinction))\b"),
"i_argue":C(r"\bI(?:'ll|'d| will| would| should| must| do| can| want to| mean to| need to| have to)?(?: not| never)? (?:\w+ly )?(?:grant|concede|argue|claim|think|believe|defend|pretend|mean|say|call|accept|endorse|reject)\b"),
"figure":C(r"\b(?:load-bearing|hinges?|does (?:real |the |its )?work|doing (?:real |the |its )?work|cuts? (?:against|both)|pulls? (?:apart|against)|turns? on|leans? on|bites?|ledger|currency|floor|scaffold\w*|bargain|wager|machinery|carr(?:y|ies) (?:the|weight)|earns? (?:its|the|their)|pays? for|buys? (?:you|us|time|nothing|a )|lives? (?:in|at|here|where)|sits? (?:in|at|on|between|above)|owns?|costs? (?:nothing|you|us|more))\b"),
"that_open":C(r"^(?:And |But |So )?(?:That|This|Those|These) (?:is|was|does|makes|means|leaves|gives|\w+s)\b"),
"ing_tail":C(r", (?:thereby |thus )?(?!during|including|according|regarding|nothing|something|everything|anything|being)\w{2,}ing\b[^;:]{8,}[.!?]?$"),
"simile":C(r"\blike (?:a|an)\b|\bas (?:if|though)\b"),"stock":C(r"\b(?:testament to|a sense of|a mix of|crucial|essential|valuable|comprehensive|ensur\w+|leverag\w+|robust|seamless\w*|enhanc\w+|foster\w*|journey|vibrant|delv\w+|underscor\w+|at its core|powerful)\b"),
"intens":C(r"\b(?:very|really|truly|deeply|remarkably|particularly|especially|highly|extremely|absolutely|completely|entirely|significantly|greatly|quite)\b"),"hedge":C(r"\b(?:perhaps|maybe|might|may|possibly|probably|seems?|somewhat|likely|generally|typically|often|usually|tends? to)\b"),
"summary":C(r"^(?:ultimately|overall|in (?:conclusion|summary|sum|short|the end|essence))\b"),"note":C(r"^(?:please )?note that\b|\bit is (?:important|worth|crucial|essential) to\b"),"additive":C(r"^(?:additionally|furthermore|moreover|in addition|also)\b"),"wordy":C(r"\b(?:in order to|due to the fact|a number of|a variety of|prior to|make use of|with regard to|is able to|are able to)\b"),"easy":C(r"\b(?:simply|easily|just|obviously)\b"),
"colon_first":C(r"^(?:\S+ ){0,3}\S+: \S"),"bracket":C(r"\([^()]*\s[^()]*\)"),"question":C(r"\?$"),"passive":C(r"\b(?:is|are|was|were|be|been|being) \w+(?:ed|en)\b"),"nominal3":C(r"\b\w{3,}(?:tion|sion|ment|ness|ity)s?\b.*\b\w{3,}(?:tion|sion|ment|ness|ity)s?\b.*\b\w{3,}(?:tion|sion|ment|ness|ity)s?\b")})
def marks(t,w):
    d={k:np.array([bool(r.search(s)) for s in t]) for k,r in MK.items()}; w=np.array(w); d["s25"]=w>25; d["s30"]=w>30; d["s35"]=w>35; d["s40"]=w>40; d["s45"]=w>45; return pd.DataFrame(d).astype(float)
S=pd.read_pickle(M+"../mine_edits/sent.pkl").reset_index(drop=True); S["text"]=S.sent.str.replace("’","'").str.strip(); q=S.nc>0; ok=(q|(~q&(S.npr==0)))&(S.text.str.split().str.len()>=4); A=S[ok].drop_duplicates("text"); A=A.assign(y=(A.nc>0).astype(int),g=A.task,w=A.text.str.split().str.len()).reset_index(drop=True)
B=pd.read_pickle(M+"docsent.pkl"); B=B.assign(y=B.cut.astype(int),g=B.repo).reset_index(drop=True)
FA=marks(A.text,A.w); FB_=marks(B.text,B.w)
def lift(F,y,w,g,wt=None):
    # odds against the base rate inside bands of sentence length, so that a mark is no stand-in for length
    band=pd.cut(w,[0,8,13,18,24,32,45,999],labels=False).to_numpy(); 
    if g is not None: base=y.groupby(g).transform("mean").to_numpy()
    o={}
    for c in F:
        m=F[c].to_numpy()>0; num=den=0; e=0;v=0
        for b in range(7):
            k=band==b; n=(m&k).sum()
            if n<1 or (k&~m).sum()<5: continue
            p=(y.to_numpy()[k&~m]).mean(); r=y.to_numpy()[m&k].sum(); e+=n*p; v+=n*p*(1-p); num+=r
        o[c]=(num/max(e,1e-9),(num-e)/np.sqrt(max(v,1e-9)),int(m.sum()))
    return o
if __name__=="__main__":
    # docs: compare within a file, since some commits rewrite everything
    r=B.groupby("pair").cut.transform("mean"); W=B[(r>.03)&(r<.8)]; FW=FB_.loc[W.index].reset_index(drop=True); W=W.reset_index(drop=True); print(len(A),A.y.mean().round(2),len(W),W.y.mean().round(2))
    a,b=lift(FA,A.y,A.w,None),lift(FW,W.y,W.w,None); T=pd.DataFrame({c:dict(essay_ratio=a[c][0],essay_z=a[c][1],essay_n=a[c][2],docs_ratio=b[c][0],docs_z=b[c][1],docs_n=b[c][2]) for c in FA}).T; T["sum_z"]=T.essay_z+T.docs_z; print(T.sort_values("sum_z",ascending=False).round(2).to_string())
