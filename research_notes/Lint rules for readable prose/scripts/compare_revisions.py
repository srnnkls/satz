# run from the repository root
import json,subprocess,re,os,collections,sys
S=os.environ["WORK"]+"/q/"; B=os.environ["SATZ"]
c=S+"loop/all/"; os.makedirs(c+".git",exist_ok=True); open(c+"satz.toml","w").write('[lint]\nenable = ["std/clarity","std/prose","std/cohesion","std/typeset","std/ai-text"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n[lint.config.ai-wording]\nmax = -100000\n')
CL=set(re.findall(r"^## (\S+)",open("crates/satz/std/clarity.md").read(),re.M))
base=os.environ.get("L","loop"); arms=sys.argv[1:] or ["orig","lint","plain"]; T={}
for a in arms:
    F=[f"{S}{base}/{a}/{i}.md" for i in range(10)]; L=json.loads(subprocess.run([B,"lint","--format","json","--values"]+F,cwd=c,capture_output=True,text=True).stdout); sc=[]; cl=collections.Counter(); ot=collections.Counter()
    for x in L:
        if x["rule"]=="ai-wording": sc.append(float(x["values"]["@score"]))
        elif x["rule"]=="slop": pass
        elif x["rule"] in CL: cl[x["rule"]]+=1
        else: ot[x["rule"]]+=1
    t=[open(f).read() for f in F]; T[a]=t; w=sum(len(x.split()) for x in t); p=" ".join(t); r=lambda q:1000*len(re.findall(q,p))/w
    print(f"{a:6s} words {w}  AI score mean {sum(sc)/10:.0f} (max {max(sc):.0f}, min {min(sc):.0f})  clarity findings {sum(cl.values())}  other findings {sum(ot.values())}\n   clarity {dict(cl)}\n   other {dict(ot)}\n   per 1,000 words: semicolon {r(';'):.1f}  em dash {r('—'):.1f}  brackets {r(chr(92)+'('):.1f}  colon {r(':'+chr(92)+'s'):.1f}  negation {r(r'(?i)'+chr(92)+'b(?:not|no|never|nothing|none|without|cannot)'+chr(92)+'b'):.1f}  rather than/instead of {r('rather than|instead of'):.1f}  ', not' {r(', not '):.1f}")
fact=lambda t:collections.Counter(re.findall(r"`[^`\n]+`|https?://[^\s)>\]]+|\b\d[\d.,]*\d\b|\b\d\b",t))
for a in arms[1:]:
    for i in range(10):
        lost=fact(T["orig"][i])-fact(T[a][i]); new=set(fact(T[a][i]))-set(fact(T["orig"][i])); gone=[k for k in lost if k not in fact(T[a][i])]
        if gone or new: print(a,i,"gone:",gone[:6],"new:",list(new)[:6])
