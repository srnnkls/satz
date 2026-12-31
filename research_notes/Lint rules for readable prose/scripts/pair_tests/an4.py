import os
import sys,os,re,glob,json,gzip,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import feats as F
from multiprocessing import Pool
R=os.environ['WORK']+'/r_measures/'; S=os.environ['WORK']+'/'
F.load(R+'data/gh/concreteness/Concreteness_ratings_Brysbaert_et_al_BRM.txt')
def ini():
    global M
    from model2vec import StaticModel
    M=StaticModel.from_pretrained(R+'models/potion')
def one(a):
    try: return F.feats(a,M) or {}
    except Exception: return {}
if __name__=='__main__':
    ini(); K=['words','sent_len','sent_cv','para_len','para_cv','one_sent_para','list_share','headings','numbers','names','code','specifics','no_specifics','concrete','abstract_sh','rarity','word_len','lex_density','nominal','vague','hedge','mattr50','zip_1500','rep3','new_per_sent','uniq_cont_150','carry','disjoint','same_open','max_overlap','near_mean','dup_70','dup_80','adj_mean','adj_sd','recap','first_last']
    print('== STS-B test: which cutoff finds sentence pairs humans rate 4+ of 5 (same meaning)')
    import urllib.request
    p=R+'data/sts/test.jsonl.gz'; os.makedirs(R+'data/sts',exist_ok=True)
    try:
        if not os.path.exists(p): urllib.request.urlretrieve('https://huggingface.co/datasets/mteb/stsbenchmark-sts/resolve/main/test.jsonl.gz',p)
        d=pd.DataFrame([json.loads(l) for l in gzip.open(p)]); A,B=M.encode(list(d.sentence1)),M.encode(list(d.sentence2)); cos=(A*B).sum(1)/np.linalg.norm(A,axis=1)/np.linalg.norm(B,axis=1)
        def jac(a,b,n):
            x,y=[re.findall(r"[a-z0-9']+",t.lower()) for t in (a,b)]; x,y=[set(zip(*[t[i:] for i in range(n)])) for t in (x,y)]; return len(x&y)/max(1,len(x|y))
        def cov(a,b):
            x,y=[{F.lemma(w) for w in re.findall(r"[a-z0-9']+",t.lower()) if w not in F.FW} for t in (a,b)]; return len(x&y)/max(1,min(len(x),len(y)))
        from scipy.stats import spearmanr
        sc={'potion-8M cosine':cos,'3-word shingle Jaccard':np.array([jac(a,b,3) for a,b in zip(d.sentence1,d.sentence2)]),'content-word overlap (of shorter)':np.array([cov(a,b) for a,b in zip(d.sentence1,d.sentence2)])}
        pos=d.score>=4; print(len(d),'pairs, share 4+',round(pos.mean(),2))
        for k,v in sc.items():
            print(' ',k,'Spearman',round(spearmanr(v,d.score)[0],3),{t:f'P{pos[v>=t].mean():.2f} R{(v[pos]>=t).mean():.2f}' for t in ((.7,.8,.85,.9,.95) if 'cos' in k else (.2,.3,.5,.6,.7) if 'shin' in k else (.6,.7,.8,.99))})
    except Exception as e: print('sts failed',e)
    print('\n== human design docs: percentiles for 100-5000 words')
    T=[]
    for f in glob.glob(S+'human/rfcs/text/*.md')+glob.glob(S+'human/proposal/design/*.md')+glob.glob(S+'human/peps/peps/pep-*.rst'):
        t=open(f,errors='ignore').read()
        if f.endswith('.rst'):
            t=t.split('\n\n',1)[-1]; t=re.sub(r'(?m)^(.+)\n[=\-~\'"^]{3,}\s*$',r'\n## \1\n',t); t=re.sub(r'(?m)(::|\.\. code[^\n]*)\n\n(?:[ \t]+.*\n|\n)+','\n\n',t); t=t.replace('``','`')
        T.append((f.split('/human/')[1].split('/')[0],t))
    with Pool(3,ini) as P: D=pd.DataFrame(P.map(one,[t for _,t in T],chunksize=20)); D['src']=[a for a,_ in T]; 
    D=D[D.words.between(100,5000)]; D.to_pickle(R+'out/designdocs.pkl'); print(D.src.value_counts().to_dict()); print(D[K].quantile([.01,.05,.5,.95,.99]).T.round(3).to_string())
    print('\n== paired: human text vs model text of the same source (expository domains, both 150+ words)')
    s=pd.read_parquet(S+'ds/sd_test.parquet',columns=['doc_id','dataset_id','kind','label','model','words','style','text']); s=s[s.dataset_id.isin(['medium','linkedin','arxiv','ccnews','se','hn'])&(s.words>=150)]
    h=s[s.kind==0].drop_duplicates('doc_id').set_index('doc_id'); out={}
    for m in ('claude-opus-5-5','claude-sonnet-5-5','claude-haiku-5-5','gpt-6.1-terra','gpt-6-luna','gemini-3.8-flash'):
        for kd in (1,3):
            a=s[(s.model==m)&(s.kind==kd)&(s['style']=='')].drop_duplicates('doc_id'); a=a[a.doc_id.isin(h.index)]; a=a.sample(min(500,len(a)),random_state=0)
            if len(a)<40: continue
            with Pool(3,ini) as P: X=pd.DataFrame(P.map(one,list(a.text),chunksize=20)); Y=pd.DataFrame(P.map(one,list(h.loc[a.doc_id].text),chunksize=20))
            k=[c for c in K if c in X and c in Y]; out[f'{m[:16]} k{kd} n={len(a)}']=((X[k]-Y[k]).mean()/Y[k].std()).round(2)
    print(pd.DataFrame(out).reindex(K).to_string())
