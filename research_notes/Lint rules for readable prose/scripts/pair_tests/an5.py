import os
import sys,os,re,json,gzip,numpy as np,pandas as pd
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import feats as F
from model2vec import StaticModel
from scipy.stats import spearmanr
R=os.environ['WORK']+'/r_measures/'; F.load(R+'data/gh/concreteness/Concreteness_ratings_Brysbaert_et_al_BRM.txt')
d=pd.DataFrame([json.loads(l) for l in gzip.open(R+'data/sts/test.jsonl.gz')]); pos=(d.score>=4).to_numpy()
for m in ('potion2','potion'):
    M=StaticModel.from_pretrained(R+'models/'+m); A,B=M.encode(list(d.sentence1)),M.encode(list(d.sentence2)); c=(A*B).sum(1)/np.linalg.norm(A,axis=1)/np.linalg.norm(B,axis=1)
    print(m,'STS-B test Spearman',round(spearmanr(c,d.score)[0],3),{t:f'P{pos[c>=t].mean():.2f} R{(c[pos]>=t).mean():.2f}' for t in (.7,.8,.85,.9,.95)})
M=StaticModel.from_pretrained(R+'models/potion'); D=pd.read_pickle(R+'out/designdocs.pkl')
import glob; S=os.environ['WORK']+'/'; T=[open(f,errors='ignore').read() for f in glob.glob(S+'human/rfcs/text/*.md')+glob.glob(S+'human/proposal/design/*.md')]
rows=[];he=[]
for t in T:
    H,P,L,seq,_=F.blocks(t); s=[x for b in P+L for x in F.sents(F.clean(b)) if len(F.W.findall(x))>=6]
    n=sum(len(F.W.findall(x)) for x in s)
    if not(100<=n<=5000) or len(s)<5: continue
    E=M.encode(s); E/=np.maximum(np.linalg.norm(E,axis=1,keepdims=True),1e-9); C=np.tril(E@E.T,-1); q=C.max(1); r={f'sent>={c}':(q>=c).sum()*1000/n for c in(.7,.8,.85,.9,.95)}
    p=[F.clean(b) for b in P if len(F.W.findall(b))>=20]
    if len(p)>=3: E=M.encode(p); E/=np.maximum(np.linalg.norm(E,axis=1,keepdims=True),1e-9); q=np.tril(E@E.T,-1).max(1); r|={f'para>={c}':(q>=c).any()*1. for c in(.8,.85,.9,.95)}
    e=[]
    for (a,x),(b,y) in zip(seq,seq[1:]):
        if a=='h' and b=='p':
            hx={F.lemma(w) for w in re.findall(r"[a-z][a-z'\-]+",x.lower()) if w not in F.FW}; ys=F.sents(F.clean(y))
            if len(hx)>=2 and ys: e.append(len(hx&{F.lemma(w) for w in re.findall(r"[a-z][a-z'\-]+",ys[0].lower())})/len(hx))
    he+=e; r['echo_all']=np.mean([v>=.99 for v in e]) if len(e)>=3 else np.nan; r['words']=n; rows.append(r)
X=pd.DataFrame(rows); print('RFCs+Go proposals, n',len(X)); print('sentences per 1,000 words whose nearest EARLIER sentence reaches the cutoff; para = share of docs with any such paragraph'); print(X.describe(percentiles=[.5,.95,.99]).loc[['mean','50%','95%','99%']].T.round(2).to_string()); print('sections with 2+ content words in heading:',len(he),'all heading words in first sentence:',round(np.mean([v>=.99 for v in he]),3))
