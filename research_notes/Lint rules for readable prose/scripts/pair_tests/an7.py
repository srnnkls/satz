import os
"""Rule-shaped tests: does a file with at least one hit lose to a length-matched answer to the same question?"""
import sys,os,re,glob,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import feats as F
from multiprocessing import Pool
R=os.environ['WORK']+'/r_measures/'; O=R+'out/'; rng=np.random.default_rng(0)
SPEC=re.compile(r'\d|["“`]|[a-z,;:)] [A-Z][A-Za-z]|\w_\w|\w\(\)|https?:|\]\(')
def hits(md):
    H,P,L,seq,_=F.blocks(md); ps=[F.sents(re.sub(r'\*\*|__','',b)) for b in P]; W=lambda s:len(F.W.findall(s)); allS=[s for p in ps for s in p]+[s for b in L for s in F.sents(b)]; n=sum(map(W,allS)); r={'words':n}
    if n<50: return r
    pw=[sum(map(W,p)) for p in ps]
    for t in (100,150,200): r[f'para>={t}']=sum(w>=t for w in pw)
    for t in (30,40,50): r[f'sent>={t}']=sum(W(s)>=t for s in allS)
    r['para>=40 no specific']=sum(w>=40 and not any(SPEC.search(s) for s in p) for w,p in zip(pw,ps)); r['para>=60 no specific']=sum(w>=60 and not any(SPEC.search(s) for s in p) for w,p in zip(pw,ps))
    k=b=0
    for s in allS:
        k=0 if SPEC.search(s) or W(s)<5 else k+1; b=max(b,k)
    r['run>=5 vague sents']=int(b>=5); r['run>=8 vague sents']=int(b>=8)
    op=[[F.W.findall(s)[0].lower() for s in p if W(s)>0] for p in ps]; r['3 same openers in a row']=sum(1 for o in op for i in range(len(o)-2) if o[i]==o[i+1]==o[i+2]); r['same, not I/you/the']=sum(1 for o in op for i in range(len(o)-2) if o[i]==o[i+1]==o[i+2] and o[i] not in('i','you','the','it','we'))
    sg=[set(zip(*[[w.lower() for w in F.W.findall(s)][i:] for i in range(3)])) for s in allS]; r['sent pair shingles>=.5']=sum(1 for i in range(len(sg)) if len(sg[i])>=4 and any(len(sg[i]&sg[j])/len(sg[i]|sg[j])>=.5 for j in range(i) if len(sg[j])>=4)) if len(sg)<400 else np.nan
    r['one-sentence paras >=8 & >=80%']=int(len(ps)>=8 and np.mean([len(p)==1 for p in ps])>=.8)
    r['no para break >=250w']=int(n>=250 and len(P)+len(L)<=2)
    c=[{w.lower() for w in F.W.findall(s)}-F.FW for s in allS]; seen=set(); low=0
    for s,x in zip(allS,c):
        if len(x)>=4 and len(x-seen)/len(x)<=.10: low+=1
        seen|=x
    r['sents with <=10% new words']=low/len(allS); return r
def go(d,y,nm,f):
    G=d.assign(fl=f(d)); G=G[G.groupby('y_grp').fl.transform('nunique')==2]; per=[]
    for _,g in G.groupby('y_grp'):
        A,B=g[g.fl],g[~g.fl]; w=n=0
        for wa,ya in zip(np.log(A.words),A[y]):
            for wb,yb in zip(np.log(B.words),B[y]):
                if abs(wa-wb)<=.25 and ya!=yb: n+=1; w+=ya<yb
        if n: per.append(w/n)
    p=np.array(per)
    if len(p)<25: return f'n={len(p)}'
    b=p[rng.integers(0,len(p),(1000,len(p)))].mean(1); return f'{p.mean():.2f} [{np.percentile(b,2.5):.2f},{np.percentile(b,97.5):.2f}] n={len(p)}'
if __name__=='__main__':
    hs=pd.read_pickle(O+'helpsteer2.pkl'); se=pd.concat([pd.read_pickle(O+f'se_{s}.pkl').assign(s=s) for s in('softwareengineering','cs','security','writers')],ignore_index=True); se['y_grp']=se.s+se.y_grp.astype(str)
    S=os.environ['WORK']+'/human/'; dd=pd.DataFrame({'text':[open(f,errors='ignore').read() for f in glob.glob(S+'rfcs/text/*.md')+glob.glob(S+'proposal/design/*.md')]}); out={}
    with Pool(2) as P:
        hs,se,dd=[pd.concat([z[[c for c in z if c.startswith('y_')]].reset_index(drop=True),pd.DataFrame(P.map(hits,list(z.text),chunksize=100))],axis=1) for z in (hs,se,dd)]
    hs=hs[hs.words>=100]; se=se[se.words>=100]; dd=dd[dd.words.between(100,5000)]
    for c in [c for c in hs if not c.startswith('y_') and c!='words']:
        f=(lambda d,c=c:d[c]>=.10) if 'new words' in c else (lambda d,c=c:d[c]>=1)
        q=dd[c]*1000/dd.words; out[c]={'design docs with a hit':f'{100*f(dd).mean():.0f}%','p95 /1k words':round(q.quantile(.95),2) if 'new words' not in c else round(dd[c].quantile(.95),2),'SE flagged':f'{100*f(se).mean():.1f}%','SE votes':go(se,'y_score',c,f),'HS helpful':go(hs,'y_helpfulness',c,f),'HS coherent':go(hs,'y_coherence',c,f)}
    pd.set_option('display.width',250); print(len(hs),len(se),len(dd)); print(pd.DataFrame(out).T.to_string())
