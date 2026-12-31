import os
import sys,os,json,re,collections,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import feats as F
from sklearn.metrics import roc_auc_score
from model2vec import StaticModel
R=os.environ['WORK']+'/r_measures/'; F.load(R+'data/gh/concreteness/Concreteness_ratings_Brysbaert_et_al_BRM.txt'); M=StaticModel.from_pretrained(R+'models/potion')
import glob; p=[x for x in glob.glob(R+'data/gh/creativity_eval/Writing_Alignment/LAMP/**/*',recursive=True) if x.endswith('.json')]; print(p)
d=json.load(open([x for x in p if x.endswith('LAMP-train-val-test.json')][0])); print(len(d),collections.Counter(x['type'] for x in d),collections.Counter(x['source'] for x in d)); cat=collections.Counter(e['categorization'] for x in d for e in x['fine_grained_edits']); print(sum(cat.values()),cat.most_common(12))
rows=[]
for i,x in enumerate(d):
    S=F.sents(' '.join(x['preedit'].split())); 
    if len(S)<4: continue
    E=M.encode(S); E/=np.maximum(np.linalg.norm(E,axis=1,keepdims=True),1e-9); C=E@E.T; seen=set(); prev=set()
    lab=[set() for _ in S]
    for e in x['fine_grained_edits']:
        o=' '.join(e['originalText'].split())
        if len(o)<4: continue
        for k,s in enumerate(S):
            if (o in s) or (len(s)>15 and s in o) or any(len(q)>12 and q in s for q in F.sents(o)): lab[k].add(e['categorization'])
    for k,s in enumerate(S):
        w=[t for t in F.W.findall(s)]; lw=[t.lower() for t in w]; c={F.lemma(t) for t in lw if t not in F.FW and t[0].isalpha()}; cs=[F.CONC[t] for t in c if t in F.CONC]
        rows.append(dict(doc=i,k=k,last=k==len(S)-1,type=x['type'],n=len(w),names_num=sum(t[0].isdigit() for t in w)+sum(1 for a,t in enumerate(w) if a>0 and t[0].isupper() and t not in('I',"I'm","I'd","I've")),concrete=np.mean(cs) if cs else np.nan,vague=sum(t in F.VAGUE for t in lw)/len(w),abstract=np.mean([v<2.5 for v in cs]) if cs else np.nan,lexd=len(c)/len(w),new=len(c-seen)/max(1,len(c)) if c else np.nan,carry=len(c&prev)/max(1,len(c)) if c else np.nan,simprev=C[k,:k].max() if k else np.nan,simall=np.delete(C[k],k).mean(),nominal=sum(bool(F.NOM.search(t)) and len(t)>6 for t in lw)/len(w),wl=np.mean([len(t) for t in w]),lab=lab[k])); seen|=c; prev=c
T=pd.DataFrame(rows); print(len(T),'sentences; any edit',round(np.mean([len(l)>0 for l in T.lab]),2))
pos=[c for c,_ in cat.most_common(7)]; f=['n','names_num','concrete','abstract','vague','lexd','nominal','wl','new','carry','simprev','simall','k']; out={}
dm=lambda v:v-v.groupby(T.doc).transform('mean')
for c in pos:
    y=T.lab.map(lambda l:c in l); neg=T.lab.map(lambda l:len(l)==0); m=y|neg; r={'n flagged':int(y.sum())}
    for q in f:
        v=dm(T[q]) if q!='k' else T.k/T.groupby('doc').k.transform('max'); ok=m&v.notna(); r[q]=round(roc_auc_score(y[ok],v[ok]),2)
    # length-matched variant for sentence of 10-25 words
    out[c]=r
print('AUC, flagged sentence vs sentences of the same paragraph the editor left alone (values centred per paragraph)'); print(pd.DataFrame(out).to_string())
Y=T.lab.map(lambda l:any('Redundant' in c for c in l)); print('last sentence of paragraph: flagged redundant',round(Y[T['last']].mean(),2),'others',round(Y[~T['last']].mean(),2),'| any edit last',round(T.lab.map(bool)[T['last']].mean(),2),'others',round(T.lab.map(bool)[~T['last']].mean(),2))
print('\n-- non-fiction only (travel, food, advice, creative non-fiction, personal experience)'); T=T[~T.type.str.contains('Literary|antasy')].reset_index(drop=True); print(len(T),T.doc.nunique()); out={}
dm=lambda v:v-v.groupby(T.doc).transform('mean'); rng=np.random.default_rng(0)
for c in ['Unnecessary Exposition','Lack of Specificity and Detail','Cliche','Awkward Word Choice and Phrasing']:
    y=T.lab.map(lambda l:c in l); neg=T.lab.map(lambda l:len(l)==0); m=y|neg; r={'n':int(y.sum())}
    for q in f[:-1]: v=dm(T[q]); ok=m&v.notna(); r[q]=round(roc_auc_score(y[ok],v[ok]),2)
    r['share of flagged that are last sentence']=round(T['last'][y].mean(),2); r['..of unflagged']=round(T['last'][neg].mean(),2); out[c]=r
print(pd.DataFrame(out).to_string())
