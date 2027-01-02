# counter-test: comments whose cause is known. Does the matching measure point at the commented sentence?
import warnings; warnings.filterwarnings("ignore")
import pickle,re,numpy as np,measure,sentences; from multiprocessing import Pool
Q={"sentence too long":(r"\b(?:long|run-?on) sentence|sentence is (?:\w+ )?(?:too |very |quite )?long|split (?:this|the|it)?\b.{0,20}\bsentence|break (?:this|it|the sentence) (?:up|into)|two sentences",["len","clauses","depth"]),
"passive":(r"\bpassive\b|\bactive voice",["passive"]),
"spell out the acronym":(r"\b(?:spell|expand|write) (?:\w+ ){0,3}out\b.{0,40}|\bacronym|\babbreviation",["acr","acrnew"]),
"what does 'it' refer to":(r"\bwhat (?:does|is) [\"'`“*]?(?:it|this|that|they)[\"'`”*]? (?:refer|here)|\bpronoun|\b(?:ambiguous|unclear|vague) [\"'`“]?(?:it|this|they)\b|avoid (?:using )?[\"'`“]?(?:it|this)\b",["pron","pronsubj"]),
"future tense":(r"\b(?:future|present) tense",["modal"]),
"code format":(r"\b(?:code (?:font|format|style)|back-?ticks?|monospace)",["code"])}
if __name__=="__main__":
    C=pickle.load(open("cases.pkl","rb")); S={}
    for n,(q,ks) in Q.items(): S[n]=[c for c in C if c["say"] and len(c["say"])<500 and re.search("(?i)"+q,c["say"])][:260]
    A=list({c["id"]:c for v in S.values() for c in v}.values())
    with Pool(3,measure.init) as p: sentences.R=dict(p.imap_unordered(measure.one,A,chunksize=20))
    for n,(q,ks) in Q.items():
        o=[]
        for k in ks: w=sentences.paired(S[n],k); o.append(f"{k} {100*w.mean():.0f}% (z {(w.mean()-.5)/(w.std()/np.sqrt(len(w))):+.1f}, n {len(w)})")
        print(f"{n:26}","; ".join(o))
