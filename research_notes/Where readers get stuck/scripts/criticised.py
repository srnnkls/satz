import pickle,re,random,collections
C=pickle.load(open("cases.pkl","rb")); S=pickle.load(open("score.pkl","rb")); AI=re.compile(r"(?i)^\W{0,6}(?:\*\*[^*]{3,80}\*\*\s*(?:$|\n|[—:-]))|\b(?:severity|P[0-3]\b|blocking:|suggestion \(|🔴|🟡|🟠|⚠️)|—")
U=r"(?:whole |entire |last |first |second )?(?:line|sentence|paragraph|section|part|bullet|note|bit|phrase|clause|text|block)"
Q={"remove":rf"\b(?:remove|delete|drop|cut|get rid of) (?:this|that|the|these|those) {U}|\b(?:remove|delete|drop) this\b\s*[.!]?\s*$|\b(?:this|that|it|{U}) (?:is|are|seems?|feels?|looks?) (?:\w+ )?(?:redundant|unnecessary|superfluous|not needed|unneeded)|\b(?:don'?t|do not) (?:think (?:we|you) )?need (?:this|that|to (?:say|mention|include|explain))|\bdoesn'?t add (?:any|much)|\bno need (?:for this|to (?:say|mention|include|explain))",
"repeat":r"\b(?:verbose|wordy|too long|shorten|condense|more concise|repetitive|repeat(?:s|ed|ing)|duplicat(?:es|ion|ed) (?:of |the |what|from|info)|already (?:said|mentioned|covered|stated|described|explained)|fluff|filler|marketing|buzzwords?|slop|flowery)\b",
"vague":r"\b(?:too|very|bit|little|quite|rather|somewhat|pretty|kinda|is|feels|seems|sounds) (?:vague|abstract|generic|hand-?wavy)|\b(?:be|being) (?:\w+ )?(?:more )?(?:specific|concrete|explicit|precise)\b|\bmore (?:specific|concrete|explicit|precise)\b"}
ids={c["id"] for c in pickle.load(open("kept.pkl","rb")) if c["kind"]!="other"}; G=collections.defaultdict(list); random.seed(6); random.shuffle(C)
for c in C:
    if c["id"] in ids or c["hit"] or not c["say"] or len(c["say"])<8 or len(c["say"])>500 or AI.search(c["say"]) or not re.search(r"(?i)\.(md|mdx|markdown)$",c["path"]): continue
    k=next((k for k,q in Q.items() if re.search("(?i)"+q,c["say"])),None) or "other"; G[k].append(c)
K=[]
for k,n in (("remove",900),("repeat",700),("vague",500),("other",900)):
    for c in G[k][:n]: c.update(kind=k,phrase=None); K.append(c)
random.shuffle(K); n=(len(K)+2)//3
for i in range(3): pickle.dump(K[i*n:i*n+n],open(f"k2_{i}.pkl","wb"))
print({k:len(v) for k,v in G.items()}); 
for k in("remove","repeat","vague"):
    for c in G[k][:6]: print(k,"|"," ".join(c["say"].split())[:110],"| >"," ".join(u["text"] for u in c["U"] if u["target"])[:120])
