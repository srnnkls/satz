import os
import sys,os,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import feats as F
from model2vec import StaticModel
R=os.environ['WORK']+'/r_measures/'; F.load(R+'data/gh/concreteness/Concreteness_ratings_Brysbaert_et_al_BRM.txt'); M=StaticModel.from_pretrained(R+'models/potion')
d=pd.read_parquet(R+'data/openrev/s0.parquet',columns=['venue','abstract','mean_score','mean_clarity']); d=d[d.mean_clarity.notna()&(d.abstract.str.split().str.len()>=80)].reset_index(drop=True)
print(len(d),'papers; venues',d.venue.str.slice(0,40).value_counts().head(8).to_dict()); print('clarity vs overall score, Spearman',round(d.mean_clarity.corr(d.mean_score,method='spearman'),2))
X=pd.DataFrame([F.feats(a,M) or {} for a in d.abstract]); D=pd.concat([X,d],axis=1); D.to_pickle(R+'out/openrev.pkl')
rows={}
for f in ['words','sent_len','long_sent','sent_cv','numbers','names','specifics','no_specifics','concrete','abstract_sh','rarity','word_len','lex_density','nominal','vague','hedge','connect','mattr50','new_per_sent','uniq_cont_150','carry','disjoint','near_mean','adj_mean','rep3','top_word_sh']:
    c=[] if f=='words' else [D.words]; a,b,n=F.partial(D[f],D.mean_clarity,c,D.venue); a2,b2,_=F.partial(D[f],D.mean_clarity,c+[D.mean_score],D.venue); rows[f]=dict(raw=a,len_ctrl=b,len_and_score_ctrl=b2)
print(pd.DataFrame(rows).T.round(3).to_string())
