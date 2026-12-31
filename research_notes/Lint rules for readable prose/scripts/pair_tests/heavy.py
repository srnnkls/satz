import os
"""POS/parse measures (spaCy sm) and GPT-2 surprisal on subsamples; reports cost."""
import sys,os,time,numpy as np,pandas as pd,math
import onnxruntime as ort, spacy
from tokenizers import Tokenizer
R=os.environ['WORK']+'/r_measures/'
so=ort.SessionOptions(); so.intra_op_num_threads=1; so.add_session_config_entry('session.intra_op.allow_spinning','0'); S=ort.InferenceSession(R+'models/gpt2/decoder_model.onnx',so,providers=['CPUExecutionProvider']); T=Tokenizer.from_file(R+'models/gpt2/tokenizer.json')
nlp=spacy.load('en_core_web_sm',disable=['ner','lemmatizer'])
def surp(t):
    ids=[50256]+T.encode(t).ids[:511]; x=np.array([ids]); o=S.run(['logits'],{'input_ids':x,'attention_mask':np.ones_like(x)})[0][0][:-1]
    m=o.max(1,keepdims=True); y=o[np.arange(len(ids)-1),ids[1:]]-m[:,0]; o-=m; np.exp(o,out=o); return -(y-np.log(o.sum(1)))/math.log(2)
def pos(t):
    d=nlp(t); tk=[w for w in d if not w.is_punct and not w.is_space]; n=len(tk)
    if n<20: return {}
    P=lambda *a:sum(w.pos_ in a for w in tk)/n
    f=dict(idea=P('VERB','ADJ','ADV','ADP','CCONJ','SCONJ','NUM'),noun=P('NOUN','PROPN'),verb=P('VERB'),adj=P('ADJ'),adv=P('ADV'),pron=P('PRON'),propn=P('PROPN'),num=P('NUM'))
    f['noun_verb']=f['noun']/(f['verb']+.01); f['dep_len']=np.mean([abs(w.i-w.head.i) for w in tk if w.head is not w]); dp=[]
    for s in d.sents:
        def h(w,k=0): return k if k>60 else max([h(c,k+1) for c in w.children],default=k)
        dp.append(h(s.root))
    f['depth']=np.mean(dp); f['noun_stack']=1000/n*sum(1 for w in tk if w.pos_ in('NOUN','PROPN') and sum(c.dep_=='compound' for c in w.children)>=2); f['passive']=1000/n*sum(w.dep_ in('nsubjpass','auxpass') for w in tk)/2; return f
def job(a):
    t,do=a; t=' '.join(t.split())[:5000]; r={}; b=time.time(); r.update(pos(t)); c=time.time(); r['ms_pos']=1000*(c-b)
    if do:
        s=surp(t); r['ms_surp']=1000*(time.time()-c); k=len(s)//20; g=[s[i*20:(i+1)*20].mean() for i in range(k)]
        r.update(surp=s.mean(),surp_cv=s.std()/s.mean(),uid_diff=np.mean(np.diff(s)**2),surp_seg_cv=np.std(g)/np.mean(g) if k>=4 else np.nan)
    return r
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as P:
        for name,n,ns in (('clear',1500,300),('asap12',1500,300),('ellipse',1500,300),('helpsteer2',2400,500),('se_softwareengineering',2000,400),('se_cs',1600,0)):
            d=pd.read_pickle(R+f'out/{name}.pkl'); d=d[d.words>=60]
            if 'y_grp' in d and name.startswith(('se_','help')):
                d=d[d.groupby('y_grp').y_grp.transform('size')>=2]; g=d.y_grp.drop_duplicates().sample(n//2,random_state=2); d=d[d.y_grp.isin(g)].sort_values('y_grp',kind='stable').groupby('y_grp').head(2)
            else: d=d.sample(n,random_state=2)
            o=pd.DataFrame(P.map(job,[(t,i<ns) for i,t in enumerate(d.text)],chunksize=4)); o=pd.concat([d.reset_index(drop=True),o],axis=1); o.to_pickle(R+f'out/heavy_{name}.pkl')
            print(name,len(d),'spaCy ms/doc',round(o.ms_pos.mean()),'GPT-2 ms/doc',round(o.ms_surp.mean()) if ns else '-','mean words',round(o.words.mean()),flush=True)
