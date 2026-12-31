# counts of candidate patterns per file, by satz, for all groups
import json,subprocess,re,pickle,sys,os,numpy as np,pandas as pd,importlib.util
from concurrent.futures import ThreadPoolExecutor
import os; S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]
BLOCK="[(list) (table) (code :inline false)]"
C={"h":"(heading)","sec-bare":f"(section > (heading) . {BLOCK})","sec-list":"(section > (heading) . (list))","sec-table":"(section > (heading) . (table))","sec-code":"(section > (heading) . (code :inline false))","sec-sec":"(section > (heading) . (section))","code":"(code :inline false)","code-code":"(section (code :inline false) . (code :inline false))","table":"(table)","table-table":"(section (table) . (table))","list":"(list)","split-h":'(heading :prose #"(?: [—–-] |: )\\S")',"long-h":"(heading :prosewords (> 7))","item":"(item)"}
P={"s":"(sentence)","eg":'(sentence :prose #"(?i)\\b(?:for example|for instance|e\\.g\\.|such as|suppose|imagine|say you|let.s say)\\b")',"you":'(sentence :prose #"(?i)\\byou\\b")',"cond":'(sentence :prose #"(?i)\\b(?:if|when|unless|once)\\b")',"abs":'(sentence :prose #"(?i)\\b(?:exactly|only|every|exact|entire|whole)\\b")',"code3":'(sentence :text #"(?s)`[^`]+`.*`[^`]+`.*`[^`]+`")'}
def q(d,C,pre=""):
    Q=pre+"(file :words (>= 1) @w) @f (group @f @w "+" ".join(f"(count {p} @{'k'+str(i)})" for i,p in enumerate(C.values()))+")"
    r=subprocess.run([B,"query","--json","--path",d,Q],capture_output=True,text=True)
    if r.returncode or not r.stdout: sys.exit(r.stderr[:800])
    return {os.path.relpath(x["f"]["address"],d):dict(w=float(x["w"]),**{n:float(x[f"k{i}"]) for i,n in enumerate(C)}) for x in json.loads(r.stdout)}
def groups():
    G={"p-"+n:S+"praise/md/"+n for n in sorted(os.listdir(S+"praise/md"))}; G.update({"fresh-"+g:S+"q/fresh/"+g for g in("OpusFable5x","Opus4x","humanbefore2022")}); G.update({h+"-"+g:S+f"q/bench/{h}/{g}" for h in("dev","test") for g in("docs-human","repo-human","readme-human","repo-opus4","repo-opus5")}); return G
def run(C,P,out,pre=""):
    J=groups(); f=lambda d:{k:{**v,**b.get(k,{})} for a,b in [(q(d,C,pre) if C else {},q(d,P,pre) if P else {})] for k,v in (a or b).items()}
    with ThreadPoolExecutor(4) as e: R=dict(zip(J,e.map(f,J.values())))
    pickle.dump(R,open(out,"wb")); return R
if __name__=="__main__": R=run(C,P,"cand1.pkl"); print({k:len(v) for k,v in R.items()})
