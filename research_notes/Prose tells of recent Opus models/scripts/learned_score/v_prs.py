# one PR per author in 2026 whose attribution line names exactly one vendor's tool, no other vendor named anywhere; attribution lines removed; 100+ words
import json,glob,re,collections,pickle,sys
from concurrent.futures import ProcessPoolExecutor
ATT=re.compile(r"(?im)^.*(?:co-authored-by|generated (?:with|by)|created (?:with|by)|written (?:with|by)|assisted-by|made with).*$")
N={"GPT/Codex":r"\bcodex\b|\bgpt-?[56]|chatgpt|openai","Gemini":r"\bgemini\b","DeepSeek":r"deepseek","Claude":r"claude|anthropic","Copilot":r"copilot","other":r"\bcursor\b|devin|jules|\bgrok|qwen|kimi|\bglm"}
N={k:re.compile(v,re.I) for k,v in N.items()}
def day(f):
    o=[]
    for l in open(f):
        x=json.loads(l); b=x.get("body") or ""; a=" ".join(ATT.findall(b))
        if not a: continue
        h=[k for k,p in N.items() if p.search(a)]
        if len(h)!=1 or h[0] not in("GPT/Codex","Gemini","DeepSeek"): continue
        if any(p.search(b) for k,p in N.items() if k!=h[0]): continue
        t=re.sub(r"```.*?(```|$)|<!--.*?-->"," ",ATT.sub("",b),flags=re.S)
        if len(t.split())>=100: o.append((h[0],x["author"],t))
    return o
if __name__=="__main__":
    S=collections.defaultdict(dict)
    with ProcessPoolExecutor(2) as e:
        for o in e.map(day,sorted(glob.glob("../repos/louisabraham_load-bearing/data/days/2026-*.jsonl")),chunksize=8):
            for k,a,t in o: S[k].setdefault(a,t)
    print({k:len(v) for k,v in S.items()}); pickle.dump({k:list(v.values()) for k,v in S.items()},open("prs.pkl","wb"))
