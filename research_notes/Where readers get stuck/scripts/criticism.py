# what people criticise, by satz's AI score of the document
import pickle,re,numpy as np,collections,sys
from statsmodels.stats.proportion import proportion_confint as ci
C=pickle.load(open("cases.pkl","rb")); S=pickle.load(open("score.pkl","rb")); AI=re.compile(r"(?i)^\W{0,6}(?:\*\*[^*]{3,80}\*\*\s*(?:$|\n|[—:-]))|\b(?:severity|nitpick|P[0-3]\b|blocking:|suggestion \(|🔴|🟡|🟠|⚠️)|—")
K={"asks what it means":None,
"remove it, not needed":r"\b(?:remove|delete|drop|get rid of|cut) (?:this|that|it|these|the|here|entire|all)\b|\b(?:can|should|could|let'?s|we'?d|i'?d) (?:\w+ ){0,2}(?:remove|delete|drop)\b|\b(?:redundant|unnecessary|superfluous|not needed|no need|don'?t need|isn'?t needed|don'?t think we need|unneeded)\b",
"too long, repeats itself":r"\b(?:verbose|wordy|too long|too much (?:detail|text|info)|shorten|condense|trim|concise|repetitive|repeat(?:s|ed|ing)|duplicat\w+|already (?:said|mentioned|covered|stated|described|explained)|same (?:thing|info)\w* (?:as|twice))\b",
"filler, sales talk":r"\b(?:fluff|filler|marketing|buzzwords?|sales|salesy|slop|noise|flowery|hyperbol\w+)\b",
"written by AI":r"\b(?:llm|chatgpt|gpt|ai[- ](?:generated|written|slop|ism)|claude|copilot|hallucinat\w+|cursor)\b",
"too vague, too abstract":r"\b(?:vague|abstract|generic|hand-?wav\w+|be (?:more )?(?:specific|concrete|explicit|precise)|more (?:specific|concrete|explicit|precise)|example of)\b",
"wrong":r"\b(?:incorrect|not (?:true|correct|accurate|right)|wrong|inaccurate|outdated|out of date|doesn'?t exist|does not exist|no longer (?:true|the case)|isn'?t (?:true|correct|accurate|right))\b"}
P={k:v and re.compile("(?i)"+v) for k,v in K.items()}; is_=lambda k,c: bool(c["hit"]) if k=="asks what it means" else bool(P[k].search(c["say"]))
X=[c for c in C if S.get(c["id"]) is not None and c["say"] and len(c["say"])>=15 and not AI.search(c["say"])]
def table(X,nm):
    G=[("below 0",-999,0),("0 to 20",0,20),("20 to 40",20,40),("above 40",40,999)]; q=[[c for c in X if lo<=S[c["id"]]<hi] for _,lo,hi in G]
    print(f"\n{nm}\n{'':26}"+"".join(f"{g[0]:>18}" for g in G)); print(f"{'comments (repositories)':26}"+"".join(f"{f'{len(x)} ({len({c['repo'] for c in x})})':>18}" for x in q))
    for k in K:
        o=[]
        for x in q:
            n=len(x); m=sum(is_(k,c) for c in x); a,b=ci(m,n,method="wilson") if n else (0,0); o.append(f"{100*m/max(1,n):.1f}% [{100*a:.0f}-{100*b:.0f}]")
        print(f"{k:26}"+"".join(f"{s:>18}" for s in o))
if __name__=="__main__":
    table([c for c in X if not c["late"]],"2023 to September 2025"); table([c for c in X if c["late"]],"October 2025 to June 2026")
