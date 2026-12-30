import sys,glob,re,os,collections
# usage: python3 practitioner_plain_verb_auc.py <load-bearing repo>/data/days <dir holding clones of python/peps, rust-lang/rfcs, golang/proposal>
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); DAYS,HUM=sys.argv[1],sys.argv[2]
from practitioner_plain_verb_density import one,R,auc
from multiprocessing import Pool
fs=[f for f in sorted(glob.glob(DAYS+'/*.jsonl')) if f[-16:-9]>='2026-02' or f[-16:-9]<='2025-03']
G=collections.defaultdict(list); cap=collections.Counter()
with Pool() as p:
    for o in p.imap(one,fs):
        for g,a,n,c,_ in o:
            cap[g,a]+=1
            if cap[g,a]<=2: G[g].append((n,c))
H=[]
for f in glob.glob(HUM+'/peps/peps/pep-*.rst')+glob.glob(HUM+'/rfcs/text/*.md')+glob.glob(HUM+'/proposal/design/*.md'):
    m=re.search(r'(?:pep-)?(\d+)',os.path.basename(f)); 
    if not m: continue
    n=int(m.group(1)); lim=680 if 'peps' in f else 3000 if 'rfcs' in f else 50000
    if n>lim or n==0: continue
    t=open(f,errors='ignore').read(); t=re.sub(r'(?s)```.*?(?:```|$)',' ',t); t=re.sub(r'(?m)^(?: {3,}|\t).*$',' ',t); t=re.sub(r'``[^`]*``|`[^`\n]*`',' X ',t); t=re.sub(r'https?://\S+',' ',t)
    # chunk to ~250 words to match PR length
    paras=re.split(r'\n\s*\n',t); buf='';
    for q in paras:
        buf+='\n\n'+q; k=len(re.findall(r"[A-Za-z][A-Za-z'’-]*",buf))
        if k>=250: H.append((k,{a:1000*len(r.findall(buf))/k for a,r in R.items()})); buf=''
def combo(c): return c['verbs']+c['so_clause']+c['absolutes']
def mean(L,f): return sum(n*f(c) for n,c in L)/sum(n for n,_ in L)
hv=sorted(combo(c) for _,c in H); th=hv[int(.99*len(hv))]; hv5=hv[int(.95*len(hv))]
print('human chunks',len(H),'mean',round(sum(hv)/len(hv),2),'p95',round(hv5,1),'p99',round(th,1))
for g in ['BASE','Opus 4.6','Opus 4.7','Opus 4.8','Fable 5','Opus 5','Fable 5.1','Opus 5.5','Fable 5.2','Opus 5.6','CC26Q4']:
    L=G[g]; v=[combo(c) for _,c in L]
    print(g.ljust(9),len(L),'per1k verbs %.2f absolutes %.2f so %.2f combo %.2f'%(mean(L,lambda c:c['verbs']),mean(L,lambda c:c['absolutes']),mean(L,lambda c:c['so_clause']),mean(L,combo)),'AUC vs tech-human %.3f  TPR@1%%FP %.2f TPR@5%%FP %.2f'%(auc(v,hv),sum(x>th for x in v)/len(v),sum(x>hv5 for x in v)/len(v)), '| verbs-only AUC %.3f'%auc([c['verbs'] for _,c in L],[c['verbs'] for _,c in H]))
