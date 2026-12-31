import pandas as pd,re
from collections import defaultdict
q=pd.read_pickle('sb_dev.pkl'); Q=pd.read_pickle('quotes.pkl')
norm=lambda s:re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'")).strip()
def sents(t):
    out=[]
    for pi,p in enumerate(re.split(r'\n\s*\n|\n',t)):
        p=norm(p)
        if not p: continue
        ss=re.split(r'(?<=[.!?])["\')]*\s+(?=["\'(]?[A-Z0-9])',p)
        for k,s in enumerate(ss): out.append((pi,k,len(ss),s))
    return out
NEG=['empty_language','unpleasantness','strangeness','robotic','ai_generated','needs_revision','slop']
rows=[]
for i,r in q.iterrows():
    pass
# sentence table per essay
E={}
for i,r in q.iterrows():
    for s in ('left','right'):
        k=(r.pair_id,s)
        if k not in E: E[k]=[dict(pair=r.pair_id,task=r.task_id,comp=r.comparison,side=s,eid=r[s+'_id'],para=a,pos=b,n=c,sent=d,cr=set(),items=set(),qs=[],pr=set()) for a,b,c,d in sents(r['text_'+s])]
for _,x in Q.iterrows():
    r=q.loc[x.i]; it=x['item'].replace('_explanation','')
    if it in NEG:
        v=r[it]
        if v in('neither','tie'): continue
        side='left' if v[0]=='l' else 'right'; neg=True
    elif it in('natural_voice','attention','quality','reasoning','responsiveness','usefulness'):
        v=r[it]
        if v in('neither','tie'): continue
        side='right' if v[0]=='l' else 'left'; neg=None
    else: continue
    ql=x.q.lower()
    for e in E[(x.pair,side)]:
        sl=e['sent'].lower()
        if (ql in sl) or (len(sl)>20 and sl.rstrip('.!?') in ql):
            if neg and len(ql.split())>=3:
                e['cr'].add(x.reader); e['items'].add(it); e['qs'].append(x.q)
            else: e['pr'].add(x.reader)
S=pd.DataFrame([e for v in E.values() for e in v]); S['nc']=S.cr.map(len); S['npr']=S.pr.map(len)
# net preference of pair
net=q.assign(d=q.quality.map({'left_much':-2,'left_slight':-1,'tie':0,'right_slight':1,'right_much':2})).groupby('pair_id').d.sum()
S['net']=S.pair.map(net); S['pref']=((S.side=='left')&(S.net<0))|((S.side=='right')&(S.net>0))
S['words']=S.sent.str.split().map(len)
S.to_pickle('sent.pkl')
print(len(S),(S.nc>0).sum(),(S.nc>1).sum(),(S.nc>2).sum()); print(S.groupby(['pref',S.nc>0]).size())
print(S.groupby(S.nc>0).words.describe())
C=S[S.nc>0].drop_duplicates('sent').sort_values('nc',ascending=False)
print(len(C))
for _,e in C.iterrows():
    short=min(e.qs,key=len)
    print(f"{e.nc} {e.comp[-3:]} {short[:170] if len(short)<len(e.sent)-15 else e.sent[:170]}")
