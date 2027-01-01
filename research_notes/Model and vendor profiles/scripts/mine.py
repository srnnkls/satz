# phrases of one vendor or generation in documentation: found on half of the repositories, checked on the other half
import json,os,re,hashlib,numpy as np,sys
from sklearn.feature_extraction.text import CountVectorizer
meta=json.load(open("meta.json")); K=sorted(meta); T=[]
def prose(t):
    t=re.sub(r"(?s)\A---\n.*?\n---\n","",t); t=re.sub(r"(?s)(```|~~~).*?(?:\1|$)"," ",t); t=re.sub(r"`[^`\n]*`"," code ",t); t=re.sub(r"(?m)^\s*\|.*$"," ",t); t=re.sub(r"(?m)^#+.*$"," . ",t); t=re.sub(r"!?\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"https?://\S+|<[^>]+>"," ",t); return t.replace("’","'").replace("*","").lower()
T=[prose(open(f"docs/{k}.md",errors="replace").read()) for k in K]; g=np.array([k.split("/")[0] for k in K]); dev=np.array([int(hashlib.sha1(meta[k]["repo"].encode()).hexdigest(),16)%2==0 for k in K])
V=CountVectorizer(ngram_range=(1,4),min_df=12,binary=True,token_pattern=r"[a-z][a-z'-]*|[—;:,.()]",max_features=400000); X=V.fit_transform(T).tocsc(); N=np.array(V.get_feature_names_out()); print(X.shape)
rate=lambda m:np.asarray(X[np.flatnonzero(m)].mean(axis=0)).ravel()
C5=np.isin(g,["claude-opus-5","claude-fable-5","claude-sonnet-5"]); C55=np.isin(g,["claude-opus-5.5","claude-opus-5.6","claude-sonnet-5.5","claude-sonnet-5.6","claude-haiku-5.5","claude-fable-5.2"]); H=g=="human"; GE=g=="gemini"; CL=np.char.startswith(g,"claude"); CX=g=="codex"
def show(name,IN,OUT,lo=.06,lift=3,top=70):
    a,c=rate(IN&dev),rate(IN&~dev); ok=np.ones(len(N),bool)
    for o in OUT: ok&=(a/(rate(o&dev)+.005)>=lift)
    k=np.flatnonzero(ok&(a>=lo)); b=[rate(o&~dev) for o in OUT]; good=[j for j in k if all(c[j]/(x[j]+.005)>=lift*.75 for x in b) and c[j]>=lo*.7]; good.sort(key=lambda j:-c[j]/(max(x[j] for x in b)+.01))
    out=[]; 
    for j in good:
        if any(N[j] in o and abs(c[j]-co)<.02 for o,co in out): continue
        out.append((N[j],c[j]))
    print(f"\n{name}: {(IN&dev).sum()}+{(IN&~dev).sum()} documents, {len(k)} found, {len(good)} hold | "+"; ".join(f"{n} {100*x:.0f}/"+"/".join(f"{100*b_[list(N).index(n)]:.0f}" for b_ in b) for n,x in out[:top]))
show("Gemini against human and Claude",GE,[H,CL]); show("Claude 5.5 against human and Claude 5",C55,[H,C5]); show("Claude 5 against human and Claude 5.5",C5,[H,C55]); show("Codex against human and Claude",CX,[H,CL],lo=.1)
