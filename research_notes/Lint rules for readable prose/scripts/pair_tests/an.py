import os
import sys,os,numpy as np,pandas as pd
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from feats import partial
O=os.environ['WORK']+'/r_measures/out/'
pd.set_option('display.width',250,'display.max_rows',200,'display.max_columns',40)
def L(n): return pd.read_pickle(O+n+'.pkl')
def g2(d): 
    d=d[d.words.notna()]; return d[d.groupby('y_grp').y_grp.transform('size')>=2]
E={}
d=L('ellipse'); E['ell_over']=(d,'y_Overall',['words'],d.y_grp); E['ell_cohes']=(d,'y_Cohesion',['words'],d.y_grp)
d=L('aes2'); E['aes2']=(d,'y_score',['words'],None)
d=L('asap12'); E['as12_org']=(d,'y_organization',['words'],d.y_grp); E['as12_cont']=(d,'y_content',['words'],d.y_grp)
d=L('asap36'); E['as36_cont']=(d,'y_Content',['words'],d.y_grp)
d=g2(L('helpsteer2'))
for y in ('verbosity','coherence','helpfulness'): E['hs_'+y[:5]]=(d,'y_'+y,['words'],d.y_grp)
se=[]
for s in ('softwareengineering','cs','security','writers'):
    d=g2(L('se_'+s)); E['se_'+s[:4]]=(d,'y_score',['words','y_order'],d.y_grp); se.append(d.assign(y_grp=s+d.y_grp.astype(str)))
d=pd.concat(se,ignore_index=True); E['se_ALL']=(d,'y_score',['words','y_order'],d.y_grp)
d=L('clear'); E['clear']=(d,'y_BT_easiness',['words'],d.y_grp)
for s in ('twitter','yelp','movie'): d=L('spec_'+s); E['sp_'+s[:3]]=(d,'y_spec',['words'],None)
feat=[c for c in L('helpsteer2').columns if not c.startswith('y_') and c not in('text',)]
if __name__=='__main__':
    raw,par={},{}
    for k,(d,y,c,g) in E.items():
        raw[k],par[k]={},{}
        for f in feat:
            if f not in d: continue
            cc=[] if f=='words' else [d[x] for x in c]
            a,b,n=partial(d[f],d[y],cc,g); raw[k][f]=a; par[k][f]=b
    R,P=pd.DataFrame(raw),pd.DataFrame(par); R.to_csv(O+'raw.csv'); P.to_csv(O+'par.csv')
    print('n',{k:len(v[0]) for k,v in E.items()})
    f=lambda x:'' if pd.isna(x) else f'{x:+.2f}'
    print('PARTIAL (length-controlled, within prompt/question)'); print(P.reindex(feat).map(f).to_string()); print('\nRAW'); print(R.reindex(feat).map(f).to_string())
