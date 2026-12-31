import os
import sys,os,numpy as np,pandas as pd; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from feats import partial
O=os.environ['WORK']+'/r_measures/out/'; out={}
for n,y,g,c in (('clear','y_BT_easiness','y_grp',['words']),('asap12','y_organization','y_grp',['words']),('ellipse','y_Overall','y_grp',['words']),('helpsteer2','y_helpfulness','y_grp',['words']),('helpsteer2','y_coherence','y_grp',['words']),('helpsteer2','y_verbosity','y_grp',['words']),('se_softwareengineering','y_score','y_grp',['words','y_order']),('se_cs','y_score','y_grp',['words','y_order'])):
    p=O+f'heavy_{n}.pkl'
    if not os.path.exists(p): continue
    d=pd.read_pickle(p); r={}
    for f in ['idea','noun','verb','adj','adv','pron','noun_verb','dep_len','depth','noun_stack','passive','lex_density','surp','surp_cv','uid_diff','surp_seg_cv']:
        if f in d:
            a,b,k=partial(d[f],d[y],[d[x] for x in c],d[g]); r[f]=f'{b:+.2f} ({k})'
    out[n[:9]+' '+y[2:9]]=r
print('length-controlled rank correlation, (n)'); print(pd.DataFrame(out).to_string())
d=pd.read_pickle(O+'heavy_clear.pkl'); print('idea density vs function-word lexical density, Spearman',round(d.idea.corr(d.lex_density,method='spearman'),2)); 
