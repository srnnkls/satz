import os
import re,numpy as np,pickle
C=lambda p:re.compile(p,re.I)
NEG=r"\b(?:not|no|never|nothing|none|neither|nor|without|cannot|nobody|\w+n['’]t)\b"
J=r"(?:;|—|:\s|\s[–-]\s|\([^()]*\s[^()]*\))"
OCC={ # occurrences per 1,000 words
"semicolon":C(r";"),"colon":C(r":\s"),"dash":C(r"—|\s[–-]\s"),"bracket":C(r"\([^()]*\s[^()]*\)"),"comma":C(r","),"negation":C(NEG),
"digit":C(r"\b\d[\d.,]*\b"),"ing_tail":C(r", (?:thereby |thus |while |further )?\w+ing\b"),"nominal":C(r"\b\w{3,}(?:tion|sion|ment|ness|ity|ance|ence)s?\b"),"ly":C(r"\b\w{3,}ly\b"),"of":C(r"\bof\b"),"the":C(r"\bthe\b"),"this_noun":C(r"\bth(?:is|ese) \w+"),
"you":C(r"\byou(?:r|rs)?\b"),"we_i":C(r"\b(?:i|we|my|our)\b"),"contraction":C(r"\b\w+['’](?:s|re|ve|ll|d|t|m)\b"),"modal":C(r"\b(?:can|could|may|might|would|should|must)\b"),"be":C(r"\b(?:is|are|was|were|be|been|being)\b"),"passive":C(r"\b(?:is|are|was|were|be|been|being) \w+(?:ed|en)\b"),"because":C(r"\b(?:because|since|so that|therefore|so)\b"),"but":C(r"\b(?:but|however|although|though|yet|while|whereas)\b"),"example":C(r"\b(?:for example|for instance|such as|e\.g\.)"),
"which_that":C(r"\b(?:which|that|who|whose|where)\b"),"long_word":C(r"\b\w{11,}\b"),"and":C(r"\band\b"),"or":C(r"\bor\b"),"as":C(r"\bas\b"),"it":C(r"\bit\b"),"without":C(r"\bwithout\b"),"rather":C(r"\b(?:rather than|instead of)\b"),"whether":C(r"\bwhether\b"),"hedge":C(r"\b(?:perhaps|maybe|likely|probably|often|sometimes|generally|usually|typically|tend to|seems?)\b"),"intens":C(r"\b(?:very|really|truly|highly|extremely|significantly|crucial|essential|vital|key|important|critical)\b"),"like_sim":C(r"\b(?:like a|as if|as though)\b")}
SEN={ # sentences that match, per 1,000 words
"packed":C(f"{J}.*{J}.*{J}.*{J}|;.*;"),"interrupted":C(r"(?:—|\s[–-]\s)[^—]{80,}(?:—|\s[–-]\s).|\([^()]{80,}\)\s*\w"),
"contrast":C(NEG+r"[^.;:]{0,60}(?:[;—:]|, but\b|\bbut\b)|, not \w"),"neg3":C(f"{NEG}.*{NEG}.*{NEG}"),"question":C(r"\?$"),"tricolon":C(r"\b\w+, (?:\w+ ){1,4}?(?:and|or) \w+"),"open_the":C(r"^the\b"),"open_this":C(r"^th(?:is|ese|at|ose)\b"),"open_a":C(r"^an? "),"open_it":C(r"^it\b"),"open_ing":C(r"^\w+ing\b"),"open_sub":C(r"^(?:if|when|where|once|because|since|although|while|as|unless|even)\b"),"open_and":C(r"^(?:and|but|so|or|yet)\b"),"additive":C(r"^(?:additionally|furthermore|moreover|in addition|also)\b"),"summary":C(r"^(?:overall|in (?:summary|conclusion|short)|ultimately|to (?:summarize|sum up)|by )"),"note":C(r"^(?:note that|it (?:is|['’]s) (?:important|worth|crucial|essential))"),"semi_pair":C(r";"),"serves":C(r"\b(?:serves? as|stands? as|acts? as|plays? an?|testament|underscor|highlight|foster|leverag|navigat|landscape|realm|delve|tapestry)"),
"abstract_sub":C(r"^(?:the|an?|this|that|each|every|such) (?:\w+ ){0,3}?\w*(?:tion|ment|ness|ity|ance|ence|cy|ism|ure|al|th) (?:\w+ ){0,2}?\w+s\b"),"same_way":C(r"\b(?:the same|the one|the other|the very|the point|the question|the cost|what \w+ \w+ is)\b")}
def feats(d):
    S=d["s"]; w=max(1,d["w"]); t=[s for s,_ in S]; j="\n".join(t); L=np.array([n for _,n in S if n>=3] or [1]); P=np.array([n for n in d["p"] if n>=10] or [1]); f={k:1000*len(r.findall(j))/w for k,r in OCC.items()}; f.update({k:1000*sum(bool(r.search(s)) for s in t)/w for k,r in SEN.items()})
    W=re.findall(r"[a-z']+",j.lower()); k=50
    f.update(sent_mean=L.mean(),sent_cv=L.std()/L.mean(),long30=1000*(L>30).sum()/w,long40=1000*(L>40).sum()/w,short8=1000*(L<=8).sum()/w,para_mean=P.mean(),para100=1000*(P>100).sum()/w,para150=1000*(P>150).sum()/w,word_len=np.mean([len(x) for x in W] or [0]),
     mattr=np.mean([len(set(W[i:i+k]))/k for i in range(0,len(W)-k+1,10)] or [.8]),items=1000*d["shape"]["item"]/w,cells=1000*d["shape"]["cell"]/w,headings=1000*d["shape"]["heading"]/w,bold=1000*d["shape"]["strong"]/w,item60=1000*sum(x>60 for x in d["big"])/w,cell25=1000*sum(x>25 for x in d["big"])/w,score=d["score"],logw=np.log(w))
    return f
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor; import pandas as pd
    M=os.environ["WORK"]+"/m/"; D=pickle.load(open(M+"feat_raw.pkl","rb")); K=list(D)
    with ProcessPoolExecutor(4) as e: R=list(e.map(feats,[D[k] for k in K],chunksize=400))
    X=pd.DataFrame(R,index=K); X.to_pickle(M+"X.pkl"); print(X.shape); print(X.isna().sum().sum())
