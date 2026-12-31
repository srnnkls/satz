# what fills each slot of a phrase family: sentences readers quoted (first half only), model docs, human docs
import pickle,re,collections,pandas as pd,sys
R=pickle.load(open("base2.pkl","rb")); norm=lambda s:s.replace("’","'").lower()
T=pd.read_pickle("sq_dev/sent.pkl"); q=T.nc>0; good=T.pref&~q&(T.npr==0)
S={"quoted":[norm(x) for x in T[q].sent.unique()],"unquoted":[norm(x) for x in T[good].sent.unique()]}
S["model"]=[norm(s) for g in("fresh-OpusFable5x","fresh-Opus4x","dev-repo-opus5","dev-repo-opus4","dev-pr-opus5") for d in R[g].values() for s,_ in d["s"]]
S["human"]=[norm(s) for g,F in R.items() if "human" in g for d in F.values() for s,_ in d["s"]]
MOVE="question|point|problem|answer|issue|cost|risk|reason|difference|distinction|test|limit|work|value|gap|story|lesson|takeaway|insight|catch|trade-off|tradeoff|truth|part|thing|claim|objection|worry|move|case|version|reading|challenge|concern|fact|conclusion|argument|number|way|result|line"
GRADE="honest|real|hard|harder|hardest|deeper|deepest|genuine|interesting|true|key|central|crucial|core|main|important|critical|main|essential|practical|bigger|bigger|biggest|simple|short|plain|decisive|sharper|sharpest|strongest|only|right|obvious|hidden|actual|fundamental|serious|difficult|tempting|natural|uncomfortable|usual"
FAM={"the GRADE move":rf"\bthe (?:more |most )?([a-z-]+) (?:{MOVE})\b","the grade MOVE":rf"\bthe (?:honest|real|hard|harder|hardest|deeper|genuine|interesting|key|crucial|central) ([a-z-]+)\b","to be X":r"(?:^|[,;:(—] ?)to be ([a-z]+)(?:[,:]| about)","worth Xing":r"\b(?:worth|deserves?) ([a-z]+)\b","must be Xed":r"\b(?:must|should|has to|needs to|can) be ([a-z]+ed|said|known) (?:that|here|plainly)\b","ADV,":r"^([a-z]+ly),","I will not X":r"\b(?:not|n't) ([a-z]+) (?:that|to|otherwise)\b","let me/us X":r"\blet (?:me|us|'s)? ?([a-z]+)\b","it is X to":r"\bit is ([a-z]+) (?:to|that)\b","this is X":r"\b(?:that|this|which) is (?:exactly |precisely |also )?(the [a-z]+|why|what|where|how)\b"}
N={k:len(v) for k,v in S.items()}; print(N)
for f,p in FAM.items():
    r=re.compile(p); C={k:collections.Counter(m for s in v for m in set(r.findall(s))) for k,v in S.items()}; W=set().union(*[set(c) for c in C.values()])
    L=sorted(W,key=lambda w:-((C["model"][w]/N["model"]*1e4)+20*C["quoted"][w]/N["quoted"]*1e2)); print("\n==",f,{k:round(1000*sum(1 for s in v if r.search(s))/N[k],2) for k,v in S.items()},"per 1,000 sentences")
    print("  ".join(f"{w} {C['quoted'][w]}/{C['unquoted'][w]}|{C['model'][w]}/{C['human'][w]}" for w in L[:60]))
