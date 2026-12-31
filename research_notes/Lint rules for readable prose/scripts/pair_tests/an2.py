import os
import sys,os,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from feats import partial
from scipy.stats import spearmanr,rankdata
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_predict,KFold,GroupKFold
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import HistGradientBoostingRegressor
O=os.environ['WORK']+'/r_measures/out/'
L=lambda n:pd.read_pickle(O+n+'.pkl')
print('== 1 specificity: small models, 10-fold CV Spearman')
P={}
for s in ('twitter','yelp','movie'):
    d=L('spec_'+s); d=d[d.words.notna()]; y=d.y_spec; row={}
    for nm,c in {'words':['words'],'specifics/1k':['specifics'],'count specifics':None,'words+cnt':0,'words+cnt+conc+rar+lexd':1}.items():
        cnt=d.specifics*d.words/1000; lw=np.log(d.words)
        if c is None: X=cnt
        elif c==0: X=pd.DataFrame({'a':lw,'b':np.log1p(cnt)})
        elif c==1: X=pd.DataFrame({'a':lw,'b':np.log1p(cnt),'c':d.concrete.fillna(d.concrete.mean()),'d':d.rarity.fillna(d.rarity.mean()),'e':d.lex_density})
        else: X=d[c[0]]
        row[nm]=spearmanr(X if getattr(X,'ndim',1)==1 else cross_val_predict(make_pipeline(StandardScaler(),Ridge(1)),X,y,cv=KFold(10,shuffle=True,random_state=0)),y)[0]
    P[s]=row
# cross-domain: train on two, test on third
for s in P:
    tr=pd.concat([L('spec_'+q).assign(q=q) for q in P if q!=s]); te=L('spec_'+s); tr,te=[z[z.words.notna()] for z in (tr,te)]
    f=lambda d:pd.DataFrame({'a':np.log(d.words),'b':np.log1p(d.specifics*d.words/1000),'c':d.concrete.fillna(2.7),'d':d.rarity.fillna(-3),'e':d.lex_density})
    m=make_pipeline(StandardScaler(),Ridge(1)).fit(f(tr),tr.groupby('q').y_spec.transform(lambda v:(v-v.mean())/v.std())); P[s]['5 feats, trained on other 2']=spearmanr(m.predict(f(te)),te.y_spec)[0]
print(pd.DataFrame(P).round(3).to_string())
print('\n== 2 doc smells AUC (n=1000)')
d=L('docsmell'); d=d[d.words.notna()]; rows={}
for f in ['words','nsent','sent_len','long_sent','rarity','word_len','lex_density','code','codeblocks','no_specifics','rep3','near_max','dup_70','vague','new_per_sent','concrete','zip_all','max_overlap']:
    rows[f]={y[2:]:roc_auc_score(d[y][d[f].notna()],d[f].dropna()) for y in ['y_Bloated','y_Tangled','y_Lazy','y_Excessive Structured','y_Fragmented']}
print(pd.DataFrame(rows).T.round(2).to_string()); 
print('\n== 3 IteraTeR: share of edits in which the measure rises (ties half), after - before')
a,b=L('iter_before'),L('iter_after'); lab=a.y_labels; r={}
for f in ['words','sent_len','nsent','word_len','rarity','lex_density','concrete','abstract_sh','nominal','vague','hedge','connect','specifics','numbers','names','new_per_sent']:
    r[f]={}
    for l in ['clarity','coherence','fluency','style','meaning-changed']:
        k=lab==l; x=(b[f]-a[f])[k].dropna(); nz=x[x.abs()>1e-9]; r[f][l]=f'{(nz>0).mean():.2f} ({len(nz)})'
print(pd.DataFrame(r).T.to_string())
print('\n== 4 tail tests: flagged vs unflagged answer to the same prompt/question')
hs=L('helpsteer2'); hs=hs[hs.words>=100]; se=pd.concat([L('se_'+s).assign(s=s) for s in('softwareengineering','cs','security','writers')],ignore_index=True); se['y_grp']=se.s+se.y_grp.astype(str); se=se[se.words>=100]
rules={'sent_cv<=.30':lambda d:d.sent_cv<=.30,'sent_cv<=.35':lambda d:d.sent_cv<=.35,'para_cv<=.25':lambda d:d.para_cv<=.25,'mean sent>25':lambda d:d.sent_len>25,'mean sent>30':lambda d:d.sent_len>30,'no_specifics>=.9':lambda d:d.no_specifics>=.9,'no_specifics==1':lambda d:d.no_specifics>=.999,'vague>=60/1k':lambda d:d.vague>=60,'dup_80>=.10':lambda d:d.dup_80>=.1,'dup_80>=.20':lambda d:d.dup_80>=.2,'dup_70>=.25':lambda d:d.dup_70>=.25,'near_max>=.9':lambda d:d.near_max>=.9,'rep3>=.15':lambda d:d.rep3>=.15,'dup_lex(.6)>=.1':lambda d:d.dup_sent_lex>=.1,'recap>=.85':lambda d:d.recap>=.85,'recap>=.75':lambda d:d.recap>=.75,'list_share>=.8':lambda d:d.list_share>=.8,'one_sent_para>=.9&>=5 par':lambda d:(d.one_sent_para>=.9)&(d.nsent>=8),'para_len>=150':lambda d:d.para_len>=150,'same_open>=.7':lambda d:d.same_open>=.7,'nominal>=100/1k':lambda d:d.nominal>=100,'abstract_sh>=.6':lambda d:d.abstract_sh>=.6,'word_len>=5.5':lambda d:d.word_len>=5.5,'lexd>=.6':lambda d:d.lex_density>=.6,'mattr>=.87':lambda d:d.mattr50>=.87,'mattr<=.70':lambda d:d.mattr50<=.70,'carry<=.03':lambda d:d.carry<=.03}
def tail(d,ys,ordr=False):
    out={}
    G=d.sort_values('y_grp'); idx=G.groupby('y_grp').indices
    pairs=np.array([(i,j) for v in idx.values() if len(v)>=2 for a,i in enumerate(v) for j in v[a+1:]][:400000])
    A={y:G[y].to_numpy(float) for y in ys}; W=np.log(G.words.to_numpy(float))
    for nm,f in rules.items():
        fl=f(G).to_numpy(bool); m=fl[pairs[:,0]]!=fl[pairs[:,1]]; p=pairs[m]; sw=~fl[p[:,0]]; p[sw]=p[sw][:,::-1]; near=np.abs(W[p[:,0]]-W[p[:,1]])<=.25
        r=[f'{100*fl.mean():.1f}%',near.sum()]
        for y in ys:
            q=p[near]; df=A[y][q[:,0]]-A[y][q[:,1]]; w=(df<0).sum(); b=(df>0).sum(); n=w+b; r+=[f'{w/n:.2f}±{.98/np.sqrt(n):.2f}' if n>=20 else f'n={n}']
        out[nm]=r
    return pd.DataFrame(out,index=['flagged','pairs']+[y[2:] for y in ys]).T
print('HelpSteer2: share of decided, length-matched (±25%) pairs in which the FLAGGED answer is rated lower (.50 = no signal)'); print(tail(hs,['y_coherence','y_helpfulness','y_verbosity']).to_string())
print('StackExchange votes'); print(tail(se,['y_score']).to_string())
print('\n== 5 what features add over length (GroupKFold R2 / Spearman)')
feat=[c for c in hs.columns if not c.startswith('y_') and c not in('text','words','head_echo')]
for nm,y in (('ellipse','y_Overall'),('ellipse','y_Cohesion'),('aes2','y_score'),('asap12','y_organization'),('asap36','y_Content'),('clear','y_BT_easiness'),('helpsteer2','y_verbosity'),('helpsteer2','y_coherence'),('helpsteer2','y_helpfulness')):
    d=L(nm); d=d[d.words.notna()]; g=d.y_grp if 'y_grp' in d else np.arange(len(d)); cvv=KFold(5,shuffle=True,random_state=0) if nm!='helpsteer2' else GroupKFold(5); Y=d[y].astype(float); r=[]
    if nm in('ellipse','asap12','asap36'): Y=Y-Y.groupby(d.y_grp).transform('mean')
    for X in (d[['words']],d[[c for c in feat if c in d]],d[['words']+[c for c in feat if c in d]]):
        p=cross_val_predict(HistGradientBoostingRegressor(max_iter=150,learning_rate=.06,max_leaf_nodes=15),X,Y,cv=cvv,groups=g if nm=='helpsteer2' else None); r.append((round(1-((Y-p)**2).sum()/((Y-Y.mean())**2).sum(),3),round(spearmanr(p,Y)[0],3)))
    print(nm,y,'length only',r[0],'| all others',r[1],'| both',r[2])
