import os
import sys,os,json,re,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import feats as F
from multiprocessing import Pool
R=os.environ['WORK']+'/r_measures/'; B=R+'data/gh/creativity_eval/WritingRewards/'; F.load(R+'data/gh/concreteness/Concreteness_ratings_Brysbaert_et_al_BRM.txt')
def ini():
    global M
    from model2vec import StaticModel
    M=StaticModel.from_pretrained(R+'models/potion')
def one(t):
    try: return F.feats(t,M) or {}
    except Exception: return {}
if __name__=='__main__':
    P=pd.DataFrame(json.load(open(B+'WQ-benchmark-data/wq_benchmark.json')))[['sample_type','paragraph1','paragraph2','reference_preference']].assign(type='')
    L=pd.DataFrame(json.load(open(B+'content_quality_experiment/lamp_PRE_train.json'))); print(L.type.value_counts().to_dict(),L.sample_type.value_counts().to_dict(),L.source.value_counts().to_dict())
    L=L[L.sample_type=='pairwise'][['type','paragraph1','paragraph2','reference_preference']]; nf=~L.type.str.contains('Fiction',na=False)|L.type.str.contains('Nonfiction|Non-fiction',case=False,na=False); L['sample_type']=np.where(nf,'lamp-train nonfiction','lamp-train fiction')
    D=pd.concat([P[P.sample_type!='synthetic-mirror'],L],ignore_index=True); D['reference_preference']=D.reference_preference.astype(str); D=D[D.reference_preference.isin(['1','2'])&D.paragraph1.notna()&D.paragraph2.notna()].reset_index(drop=True)
    T=pd.unique(pd.concat([D.paragraph1,D.paragraph2])); 
    with Pool(2,ini) as p: X=pd.DataFrame(p.map(one,list(T),chunksize=30),index=T)
    a,b=X.loc[D.paragraph1].reset_index(drop=True),X.loc[D.paragraph2].reset_index(drop=True); s=np.where(D.reference_preference=='1',1,-1)
    G={'lamp-test':D.sample_type=='lamp-test','lamp-tr nonfic':D.sample_type=='lamp-train nonfiction','lamp-tr fic':D.sample_type=='lamp-train fiction','lmarena':D.sample_type=='lmarena','mimic+art':D.sample_type.isin(['style-mimic','art-or-artifice'])}
    lw=(np.log(a.words)-np.log(b.words)); out={}
    for f in ['words','sent_len','sent_cv','para_len','para_cv','list_share','numbers','names','specifics','no_specifics','concrete','abstract_sh','rarity','word_len','lex_density','nominal','vague','hedge','mattr50','zip_1500','rep3','new_per_sent','carry','disjoint','same_open','max_overlap','near_mean','dup_70','adj_mean','recap']:
        r={}
        for g,m in G.items():
            d=((a[f]-b[f])*s)[m]; ok=d.notna()&(d.abs()>1e-9)
            if f!='words': ok&=(lw[m].abs()<=.25)
            n=ok.sum(); r[g]=f'{(d[ok]>0).mean():.2f}±{.98/np.sqrt(n):.2f}' if n>=60 else ''
        out[f]=r
    print({g:int(m.sum()) for g,m in G.items()}); print('share of pairs in which the PREFERRED text has the higher value (length-matched except for words)'); print(pd.DataFrame(out).T.to_string())
