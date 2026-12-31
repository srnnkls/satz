import os
import pandas as pd,hashlib,re,json
from collections import Counter
S=os.environ['WORK']+'/'
p=pd.read_parquet(S+'m/sb/data/human_preferences/test.parquet')
q=p[p.task_id.map(lambda t:int(hashlib.sha1(t.encode()).hexdigest(),16)%2==0)].reset_index(drop=True)
q.to_pickle('sb_dev.pkl')
print(q.comparison.value_counts(), q.reader_id.nunique(), q.pair_id.nunique())
print(q.slop.value_counts())
ex=[c for c in q if c.endswith('_explanation') or c.startswith('descriptor_explanation') or c.startswith('other_desc') or c.startswith('descriptor_')]
print(ex)
norm=lambda s:re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'")).strip()
def quotes(t):
    t=norm(t); out=[]
    out+=re.findall(r'"([^"]{3,400})"',t)
    t2=re.sub(r'"[^"]*"',' ',t)
    out+=re.findall(r"(?<![\w])'([^\n]{6,400}?)'(?![\w])",t2)
    return out
rows=[]
for i,r in q.iterrows():
    L,R=norm(r.text_left),norm(r.text_right)
    for c in ex:
        if not isinstance(r[c],str): continue
        for x in quotes(r[c]):
            xs=x.strip(' .,;:…').replace('...','').strip()
            if len(xs)<4: continue
            inl=xs.lower() in L.lower(); inr=xs.lower() in R.lower()
            rows.append(dict(i=i,pair=r.pair_id,reader=r.reader_id,item=c,q=xs,inl=inl,inr=inr,exp=norm(r[c])))
Q=pd.DataFrame(rows); Q.to_pickle('quotes.pkl')
print(len(Q),(Q.inl|Q.inr).mean(),Q.reader.nunique(),Q.pair.nunique()); print(Q.groupby('item').size())
v=Q[(Q.inl|Q.inr)]
print(len(v), v.reader.nunique())
