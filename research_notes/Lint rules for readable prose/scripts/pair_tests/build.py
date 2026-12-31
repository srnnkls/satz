import os
import sys,os,json,gzip,re,numpy as np,pandas as pd,ast,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import feats as F
from multiprocessing import Pool
R=os.environ['WORK']+'/r_measures/'; D=R+'data/'
F.load(D+'gh/concreteness/Concreteness_ratings_Brysbaert_et_al_BRM.txt')
def ini():
    global M
    from model2vec import StaticModel
    M=StaticModel.from_pretrained(R+'models/potion')
def one(a):
    try: return F.feats(a,M)
    except Exception as e: return None
def sets():
    d=pd.read_csv(D+'gh/ELLIPSE-Corpus/ELLIPSE_Final_github_train.csv'); yield 'ellipse',d.full_text,d[['Overall','Cohesion','Vocabulary','Syntax']].assign(grp=d.prompt)
    t=pd.read_csv(D+'aes2/train.csv').sample(7000,random_state=1); yield 'aes2',t.full_text,t[['score']]
    a=pd.read_parquet(D+'asappp/p12.parquet'); yield 'asap12',a.essay,a[['domain1_score','content','organization','word_choice','sentence_fluency']].assign(grp=a.essay_set)
    a=pd.read_parquet(D+'asappp/p36.parquet'); yield 'asap36',a.essay,a[['domain1_score','Content','Language']].assign(grp=a.essay_set)
    r=pd.DataFrame([json.loads(l) for l in gzip.open(D+'hs2/train.jsonl.gz')]); r=r[r.response.str.split().str.len()>=60]; r['grp']=r.prompt.map(hash).astype(str); yield 'helpsteer2',r.response,r[['helpfulness','coherence','verbosity','complexity','correctness','grp']]
    for s in ('softwareengineering','cs','security','writers'):
        x=pd.read_parquet(D+f'se/{s}.stackexchange.com.parquet'); rows=[]
        for q,ans in zip(x.qid,x.answers):
            for i,b in enumerate(sorted(ans,key=lambda b:b['answer_id'])): rows.append((q,i,b['pm_score'],b['text']))
        z=pd.DataFrame(rows,columns=['grp','order','score','text']); z['w']=z.text.str.split().str.len(); z=z[(z.w>=120)&(z.w<=3000)]; z=z[z.groupby('grp').grp.transform('size')>=2]
        q=z.grp.drop_duplicates().sample(min(2500,z.grp.nunique()),random_state=1); z=z[z.grp.isin(q)]; yield 'se_'+s,z.text.map(F.html2md),z[['score','order','grp']]
    c=pd.read_excel(D+'gh/CLEAR-Corpus/CLEAR_corpus_final.xlsx').dropna(subset=['Excerpt','BT_easiness']); yield 'clear',c.Excerpt,c[['BT_easiness','Categ']].rename(columns={'Categ':'grp'})
    x=pd.read_excel(D+'gh/SANER2021-DocSmell/Benchmark Dataset/DocumentationSmell_Benchmark_Dataset.xlsx'); yield 'docsmell',x['Documentation Text'].astype(str).str.replace('_x000D_','\n'),x[['Fragmented','Tangled','Excessive Structured','Bloated','Lazy']]
    b=D+'gh/Domain-Agnostic-Sentence-Specificity-Prediction/dataset/data/'
    for s in ('twitter','yelp','movie'):
        t=open(b+s+'s.txt',errors='ignore').read().split('\n'); v=open(b+s+'v.txt').read().split(); t=t[:len(v)]; yield 'spec_'+s,pd.Series(t),pd.DataFrame({'spec':[float(i) for i in v]})
    i=pd.DataFrame([json.loads(l) for l in open(D+'iter/train.json')]); yield 'iter_before',i.before_sent,i[['labels','doc_id']]; yield 'iter_after',i.after_sent,i[['labels','doc_id']]
if __name__=='__main__':
    want=sys.argv[1:]
    with Pool(4,ini) as p:
        for name,txt,lab in sets():
            if want and name not in want: continue
            t0=time.time(); txt=list(txt.astype(str)); fs=p.map(one,txt,chunksize=50); el=time.time()-t0
            df=pd.DataFrame([f or {} for f in fs]); lab=lab.reset_index(drop=True).add_prefix('y_'); o=pd.concat([df,lab],axis=1); o['text']=txt; o.to_pickle(R+f'out/{name}.pkl'); print(name,o.shape,f'{el:.0f}s {1000*4*el/len(txt):.1f} ms cpu/doc median words {df.words.median():.0f}',flush=True)
