# slop as shipped: share of files reported, and how many of the marked passages std/clarity and std/grammar name in them
import json,subprocess,os,sys,collections,re
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; sys.path.insert(0,S+"praise"); os.chdir(S+"praise"); from lib import NAMED
D=S+"gram/cfg6"; os.makedirs(D,exist_ok=True); open(D+"/satz.toml","w").write('[lint]\nenable = ["std/grammar","std/clarity","slop"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
R={"joined-colon","joined-dash","stacked-negation","denied-alternative","announced-claim","interrupted-sentence","long-sentence","long-paragraph","acting-thing","trailing-so","absent-subject"}
for d in["q/fresh/OpusFable5x","q/fresh/Opus4x","q/fresh/humanbefore2022"]+[f"q/bench/{h}/{g}" for g in("repo-opus5","repo-opus4","pr-opus5","repo-human","docs-human","readme-human","web-human","wiki-human","paper-human","pr-human") for h in("test",)]+["more/pairs/opus","more/pairs/human"]+["praise/md/"+n for n in NAMED]:
    r=subprocess.run([B,"lint","--format","json",S+d],cwd=D,capture_output=True,text=True); X=json.loads(r.stdout or "[]"); n=sum(f.endswith(".md") for _,_,fs in os.walk(S+d) for f in fs)
    sl={x["path"]:float(re.search(r"has ([\d.]+) marked",x["message"])[1]) for x in X if x["rule"]=="slop"}; named=collections.Counter(x["path"] for x in X if x["rule"] in R)
    if d[:6]!="praise" or sl: print(f"{d:28s} n={n:4d} slop {len(sl):4d} {100*len(sl)/n:5.1f}%",f"files with a named place {sum(named[p]>0 for p in sl)}/{len(sl)}" if sl else "")
