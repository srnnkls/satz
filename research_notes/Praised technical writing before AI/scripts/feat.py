import pickle,re,os,sys,numpy as np,pandas as pd
from multiprocessing import Pool
D="dump/"; IMP="add|avoid|be|begin|build|call|change|check|choose|click|clone|close|configure|connect|consider|copy|create|declare|define|delete|deploy|disable|do|don't|download|edit|enable|ensure|enter|execute|export|find|fix|follow|generate|get|give|go|import|include|insert|install|keep|launch|leave|let|look|make|modify|move|note|open|pass|pick|press|print|provide|pull|push|put|read|refer|remember|remove|rename|replace|restart|return|review|run|save|see|select|send|set|specify|start|stop|store|supply|switch|take|test|treat|try|type|update|use|verify|visit|wait|write"
C=re.compile; I=re.I
W={ # counts per 1,000 words in sentences' prose
"you":C(r"\b(?:you|your|yours|you're|you'll|you've)\b",I),"we":C(r"\b(?:we|our|us|let's|we'll|we're|we've)\b",I),"I":C(r"\bI(?:'\w+)?\b"),"for example":C(r"\b(?:for example|for instance|e\.g\.|such as)\b",I),"because/since/so that":C(r"\b(?:because|since|so that|therefore|thus|hence|that is why|this is why)\b",I),"if":C(r"\bif\b",I),"when":C(r"\bwhen\b",I),"can":C(r"\b(?:can|could)\b",I),"must/should":C(r"\b(?:must|should|need to|needs to|have to|has to)\b",I),"may/might":C(r"\b(?:may|might)\b",I),"will":C(r"\b(?:will|'ll|won't)\b",I),"not/n't/no":C(r"\b(?:not|no|never|cannot|none|nothing|without)\b|n't\b",I),"contraction":C(r"\w'(?:s|t|re|ll|ve|d|m)\b",I),"digit tokens":C(r"\b\d[\d.,]*\b"),"(":C(r"\("),"em dash":C(r"—|\s--?\s|\s–\s"),"colon mid":C(r":\s+\w"),"semicolon":C(r";"),"!":C(r"!"),"?":C(r"\?"),"hyphen compound":C(r"\b[a-z]+-[a-z]+(?:-[a-z]+)*\b",I),"3+ hyphen compound":C(r"\b[a-z]+-[a-z]+-[a-z]+(?:-[a-z]+)*\b",I),"note that/please":C(r"\b(?:note that|please|keep in mind|be aware)\b",I),"simply/just/easy":C(r"\b(?:simply|just|easy|easily|obviously|of course|trivial(?:ly)?|straightforward)\b",I),"called/known as":C(r"\b(?:called|known as|means|refers to|stands for)\b",I),"of":C(r"\bof\b",I),"which/that is":C(r"\b(?:which|who|whose)\b",I),"passive":C(r"\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en|wn|lt|pt|nt|ut)\b",I),"ACRONYM":C(r"\b[A-Z]{2,6}s?\b"),"path:line/#id/hash":C(r"#\d{2,}|\b[0-9a-f]{7,40}\b"),"suppose/imagine":C(r"\b(?:suppose|imagine|let's say|say you|assume|consider)\b",I),"however/but":C(r"\b(?:however|but|although|though|yet)\b",I),"very/quite":C(r"\b(?:very|quite|really|rather|pretty|fairly)\b",I),"we'll see/next":C(r"\b(?:later|earlier|above|below|next section|following section|previous)\b",I),"history":C(r"\b(?:previously|used to|no longer|formerly|as of|until now|now)\b",I),"exactly/only/every":C(r"\b(?:exactly|only|every|entire|exact|whole|single|same)\b",I)}
S={ # share of sentences
"starts imperative":C(rf"^(?:(?:then|next|first|now|finally|to [^,]{{3,60}}|if [^,]{{3,80}}|when [^,]{{3,80}}),? )?(?:{IMP})\b",I),"starts If/When":C(r"^(?:if|when|once|after|before|unless)\b",I),"imperative, condition after":C(rf"^(?:{IMP})\b.*\b(?:if|when|unless)\b",I),"starts To …,":C(r"^to \w+[^,]{2,80},",I),"bare This":C(r"^(?:this|that|these|those|it)\s+(?:is|are|was|means|makes|allows|will|can|gives|lets|has|ensures|keeps|happens|works|does|would|should|may|also|ensures|avoids|prevents|provides|enables)\b",I),"This + noun":C(r"^(?:this|these|that|those)\s+(?!is|are|was|means|makes|allows|will|can|gives|lets|has|ensures|keeps|happens|works|does|would|should|may|also|avoids|prevents|provides|enables)\w+",I),"X is a":C(r"^(?:\S+ ){1,5}(?:is|are) (?:an?|the|used|one)\b",I),"starts And/But/So":C(r"^(?:and|but|so|or)\b",I),"starts The":C(r"^the\b",I),"starts You":C(r"^you\b",I),"starts We":C(r"^we\b",I),"starts There is/It is":C(r"^(?:there (?:is|are)|it is|it's)\b",I),"connective":C(r"^(?:however|therefore|thus|also|additionally|moreover|instead|otherwise|for example|for instance|in addition|similarly|consequently|as a result|in other words|finally|then|likewise|conversely|first|second|next)\b",I),"question":C(r"\?$"),"ends with :":C(r":$")}
def doc(L):
    s=[t for t in L if t[2]=="sentence"]; sent=[(t[7],t[6]) for t in s if t[7].strip()]; P=[x[0] for x in sent]; n=[float(a.get("prosewords",0)) for _,a in sent]; w=sum(n)
    if w<200: return None
    f={"_w":w}; T="\n".join(P)
    for k,r in W.items(): f[k]=1000*len(r.findall(T))/w
    for k,r in S.items(): f["% "+k]=100*np.mean([bool(r.search(x)) for x in P])
    a=np.array(n); g=a[a>0]; f["words/sentence"]=g.mean(); 
    for c in(20,25,30,40): f[f"% sentences >{c}"]=100*(g>c).mean()
    f["% sentences <=6"]=100*(g<=6).mean()
    raw=[t[5] for t in s]; cs=[len(re.findall(r"`[^`]+`",x)) for x in raw]; f["code spans"]=1000*sum(cs)/w; f["% sentences 3+ code spans"]=100*np.mean([c>=3 for c in cs])
    para=[t for t in L if t[2]=="paragraph"]; items=[t for t in L if t[2]=="item"]; code=[t for t in L if t[2]=="code" and (t[4]>t[3])]; H=[t for t in L if t[2]=="heading"]; ls=[t for t in L if t[2]=="list"]; tb=[t for t in L if t[2]=="table"]
    inl=set(); 
    for t in items: inl.update(range(t[3],t[4]+1))
    pt=[t for t in para if t[3] not in inl]; pw=np.array([float(t[6].get("prosewords",0) or len(t[7].split())) for t in pt]) if pt else np.array([0.]); pw=pw[pw>0] if (pw>0).any() else np.array([0.])
    f["words/paragraph"]=pw.mean(); f["% paragraphs >100"]=100*(pw>100).mean(); f["% words in list items"]=100*min(1,sum(len(t[7].split()) for t in para if t[3] in inl)/w)
    f["items"]=1000*len(items)/w; iw=[len(t[5].split()) for t in items]; f["words/item"]=np.mean(iw) if iw else np.nan; f["headings"]=1000*len(H)/w; f["code blocks"]=1000*len(code)/w; f["tables"]=1000*len(tb)/w; f["bold"]=1000*sum(len(re.findall(r"\*\*[^*\n]+\*\*|__[^_\n]+__",t[5])) for t in para)/w; f["links"]=1000*sum(len(re.findall(r"\]\(|\]\[",t[5])) for t in para)/w
    f["words/heading"]=np.mean([len(t[7].split()) for t in H]) if H else np.nan
    if H:
        f["% headings with —/:"]=100*np.mean([bool(re.search(r"—|–|: |\(",t[5])) for t in H]); f["% -ing headings"]=100*np.mean([bool(re.match(r"\w+ing\b",t[7])) for t in H]); f["% imperative/How to headings"]=100*np.mean([bool(re.match(rf"(?:how to|{IMP})\b",t[7],re.I)) for t in H]); f["% question headings"]=100*np.mean(["?" in t[7] for t in H]); f["% headings with code"]=100*np.mean(["`" in t[5] for t in H])
    B=sorted([t for t in L if t[2] in("paragraph","heading","table") and t[3] not in inl]+code+[t for t in ls if (t[3]-1) not in inl],key=lambda t:(t[3],-t[4])); prev=None; c={"hh":0,"hl":0,"hc":0,"ht":0,"cc":0,"pc":0,"pc:":0,"cp":0,"pl":0,"pl:":0}
    for t in B:
        if prev is not None:
            a,b=prev[2],t[2]; k={"heading":"h","paragraph":"p","code":"c","list":"l","table":"t"}; z=k[a]+k[b]
            if z in c: c[z]+=1
            if z in("pc","pl") and re.search(r":\**\s*$",prev[5]): c[z+":"]+=1
        prev=t
    q=lambda x,y:100*x/y if y>=2 else np.nan
    f["% headings straight to heading"]=q(c["hh"],len(H)); f["% headings straight to list/table/code"]=q(c["hl"]+c["ht"]+c["hc"],len(H)); cb=c["hc"]+c["cc"]+c["pc"]; f["% code blocks after a paragraph"]=q(c["pc"],cb); f["% those ending in :"]=q(c["pc:"],c["pc"]); f["% code followed by text"]=q(c["cp"],len(code)); f["% lists after a paragraph"]=q(c["pl"],c["pl"]+c["hl"]); f["% list intros ending in :"]=q(c["pl:"],c["pl"])
    ps=[t for t in L if t[2] in("paragraph",) and t[3] not in inl]; f["first paragraph words"]=len(ps[0][7].split()) if ps else np.nan
    return f
def one(g):
    F=pickle.load(open(D+g+".pkl","rb")); R=[(k,doc(v)) for k,v in F.items()]; return g,{k:f for k,f in R if f}
if __name__=="__main__":
    G=[x[:-4] for x in os.listdir(D)]
    with Pool(4) as p: R=dict(p.imap_unordered(one,G,chunksize=1))
    pickle.dump(R,open("feat.pkl","wb")); print({k:len(v) for k,v in R.items()})
