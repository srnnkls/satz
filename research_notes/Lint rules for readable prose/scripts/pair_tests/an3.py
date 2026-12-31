import os
import sys,os,numpy as np,pandas as pd,warnings,json; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scipy.stats import spearmanr,rankdata
O=os.environ['WORK']+'/r_measures/out/'; L=lambda n:pd.read_pickle(O+n+'.pkl'); rng=np.random.default_rng(0)
z=lambda v:(v-v.mean())/v.std()
print('== zero-parameter specificity score z(log words)+z(log(1+count of numbers, names, code)), no labels used; 95% bootstrap')
for s in ('twitter','yelp','movie'):
    d=L('spec_'+s); d=d[d.words.notna()]; sc=z(np.log(d.words))+z(np.log1p(d.specifics*d.words/1000)); y=d.y_spec.to_numpy(); a=sc.to_numpy(); r=spearmanr(a,y)[0]; b=[spearmanr(a[i],y[i])[0] for i in rng.integers(0,len(y),(500,len(y)))]
    cnt=d.specifics*d.words/1000; print(s,len(y),round(r,3),np.round(np.percentile(b,[2.5,97.5]),3),'| mean rating: 0 specifics',round(y[cnt==0].mean(),2),'n',(cnt==0).sum(),'; 1',round(y[cnt.round()==1].mean(),2),'; 2',round(y[cnt.round()==2].mean(),2),'; 3+',round(y[cnt.round()>=3].mean(),2),'| lowest vs top third of ratings: share with no specific',round((cnt==0)[y<=np.quantile(y,1/3)].mean(),2),round((cnt==0)[y>=np.quantile(y,2/3)].mean(),2),'| length-only within 10-20 words, spearman of count',round(spearmanr(cnt[(d.words>=10)&(d.words<=20)],d.y_spec[(d.words>=10)&(d.words<=20)])[0],2))
print('\n== tail tests with prompt/question bootstrap: share of length-matched decided pairs won by the UNflagged answer')
hs=L('helpsteer2'); hs=hs[hs.words>=100].assign(y_order=0); se=pd.concat([L('se_'+s).assign(s=s) for s in('softwareengineering','cs','security','writers')],ignore_index=True); se['y_grp']=se.s+se.y_grp.astype(str); se=se[se.words>=100]
rules={'para_len>=100':lambda d:d.para_len>=100,'para_len>=120':lambda d:d.para_len>=120,'para_len>=150':lambda d:d.para_len>=150,'sent_len>25':lambda d:d.sent_len>25,'sent_len>30':lambda d:d.sent_len>30,'sent_cv<=.35':lambda d:d.sent_cv<=.35,'para_cv<=.25':lambda d:d.para_cv<=.25,'no_specifics>=.9':lambda d:d.no_specifics>=.9,'dup_80>=.1':lambda d:d.dup_80>=.1,'recap>=.75':lambda d:d.recap>=.75,'recap>=.85':lambda d:d.recap>=.85,'rep3>=.15':lambda d:d.rep3>=.15,'same_open>=.7':lambda d:d.same_open>=.7,'list_share>=.8':lambda d:d.list_share>=.8,'list_share .1-.6':lambda d:d.list_share.between(.1,.6),'carry<=.03':lambda d:d.carry<=.03,'mattr<=.70':lambda d:d.mattr50<=.7}
def go(d,y):
    for nm,f in rules.items():
        G=d.assign(fl=f(d)); G=G[G.groupby('y_grp').fl.transform('nunique')==2]; per=[]
        for _,g in G.groupby('y_grp'):
            A=g[g.fl]; B=g[~g.fl]; w=n=0
            for wa,ya,oa in zip(np.log(A.words),A[y],A.y_order):
                for wb,yb in zip(np.log(B.words),B[y]):
                    if abs(wa-wb)<=.25 and ya!=yb: n+=1; w+=ya<yb
            if n: per.append((w/n))   # one vote per question
        p=np.array(per); b=p[rng.integers(0,len(p),(1000,len(p)))].mean(1) if len(p) else [np.nan]; print(f'  {nm:18s} questions {len(p):5d}  {p.mean():.3f}  [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}]')
for y in ('y_helpfulness','y_coherence'): print('HelpSteer2',y); go(hs,y)
print('StackExchange votes'); go(se,'y_score')
print('\n== how often human answers trip the redundancy limits (SE, 300+ words)'); h=se[se.words>=300]; print(len(h),{k:round(float(np.nanpercentile(h[k],99)),3) for k in ('dup_80','dup_70','near_max','recap','rep3','dup_sent_lex','no_specifics','vague','same_open','para_len','sent_len')},{k:round(float(np.nanpercentile(h[k],1)),3) for k in ('sent_cv','para_cv','carry','mattr50','specifics')})
