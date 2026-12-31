import os
"""Cheap, interpretable text measures. md: Markdown-ish text -> dict."""
import re,zlib,math,sys
import numpy as np
from collections import Counter
FW=set("""a about above across after again against all almost along already also although always am among an and another any anybody anyone anything are around as at away back be became because been before being below between both but by came can cannot could did do does doing done down during each either else enough even ever every everyone everything few for from further get gets getting give given go goes going got had has have having he hence her here hers herself him himself his how however i if in indeed instead into is it its itself just least less let like made make makes many may maybe me might mine more most much must my myself near neither never no nobody none nor not nothing now of off often on once one only onto or other others otherwise our ours ourselves out over own per perhaps quite rather really same see seem seems several shall she should since so some somebody someone something sometimes soon still such than that the their theirs them themselves then there therefore these they thing things this those though through throughout thus to together too toward towards two under until up upon us use used uses using very via was way we well were what whatever when whenever where whether which while who whoever whole whom whose why will with within without would yes yet you your yours yourself don't doesn't didn't isn't aren't wasn't weren't can't couldn't won't wouldn't shouldn't it's i'm you're they're we're that's there's let's i've you've we've i'll you'll he's she's haven't hasn't""".split())
VAGUE=set("""various several numerous many things thing stuff aspect aspects factor factors element elements issue issues area areas way ways manner nature important importance significant significantly crucial essential key vital major great good better best nice effective effectively efficient efficiently robust powerful comprehensive overall generally typically usually certain different variety range wide appropriate relevant proper properly helpful useful valuable beneficial successful success positive ensure ensures ensuring enhance improve improves improving improvement provide provides providing process processes approach approaches solution solutions experience benefits benefit impact role opportunity opportunities potential quality""".split())
CONN=set("however therefore moreover furthermore additionally consequently thus hence nevertheless nonetheless meanwhile finally firstly secondly lastly overall ultimately".split())
HEDGE=set("may might could perhaps possibly probably likely seems seem appears generally often sometimes usually typically somewhat".split())
NOM=re.compile(r'(?:tion|tions|ment|ments|ness|ity|ities|ance|ence|sion|sions)$')
W=re.compile(r"[A-Za-z][A-Za-z'’\-]*|\d[\d.,:%/\-]*")
SENT=re.compile(r'(?<=[.!?])["\')\]]*\s+(?=["\'(\[`]*[A-Z0-9`])')
ABB=re.compile(r'\b(e\.g|i\.e|etc|vs|cf|Dr|Mr|Mrs|Ms|Fig|No|St|al|approx)\.')
CONC={};FREQ={}
def load(p):
    for l in open(p,encoding='latin-1').read().splitlines()[1:]:
        a=l.split('\t')
        if a[1]=='0':
            CONC[a[0].lower()]=float(a[2]); FREQ[a[0].lower()]=float(a[7] or 0)
def lemma(w):
    if w in CONC: return w
    for s,r in (('ies','y'),('es',''),('s',''),('ing',''),('ing','e'),('ed',''),('ed','e'),('ly','')):
        if w.endswith(s) and len(w)-len(s)>=3 and w[:-len(s)]+r in CONC: return w[:-len(s)]+r
    if len(w)>5 and w.endswith('ing') and w[-4]==w[-5] and w[:-4] in CONC: return w[:-4]
    if len(w)>4 and w.endswith('ed') and w[-3]==w[-4] and w[:-3] in CONC: return w[:-3]
    return w
def html2md(h):
    import html
    h=re.sub(r'(?s)<pre.*?</pre>','\n\n```\ncode\n```\n\n',h); h=re.sub(r'(?s)<code>(.*?)</code>',lambda m:'`'+re.sub(r'\s+',' ',m[1])+'`',h)
    h=re.sub(r'<li>\s*(<p>)?','\n- ',h); h=re.sub(r'<h(\d)[^>]*>',lambda m:'\n\n'+'#'*int(m[1])+' ',h); h=re.sub(r'<(strong|b)>|</(strong|b)>','**',h)
    h=re.sub(r'</(p|li|ul|ol|h\d|blockquote)>|<br\s*/?>|<(p|ul|ol|blockquote)>|<hr\s*/?>','\n\n',h); return html.unescape(re.sub(r'<[^>]+>','',h))
def blocks(t):
    t=t.replace('\r',''); t,ncode=re.subn(r'(?s)```.*?(```|$)','\n\n',t)
    H,P,L=[],[],[];seq=[]
    for b in re.split(r'\n\s*\n|\n(?=\s*(?:[-*+•]|\d+[.)])\s)|\n(?=#)',t):
        b=b.strip()
        if not b: continue
        if b.startswith('#'):
            h,_,rest=b.partition('\n'); H.append(h.strip('# ')); seq.append(('h',h.strip('# *:')))
            if rest.strip(): P.append(rest.strip()); seq.append(('p',rest.strip()))
        elif re.match(r'(?:[-*+•]|\d+[.)])\s',b): x=re.sub(r'^(?:[-*+•]|\d+[.)])\s+','',b); L.append(x); seq.append(('l',x))
        else:
            for q in ([b] if '\n' not in b else [b.replace('\n',' ')]): P.append(q); seq.append(('p',q))
    return H,P,L,seq,ncode
def clean(b): return re.sub(r'\s+',' ',re.sub(r'\*\*|__','',re.sub(r'!?\[([^\]]*)\]\([^)]*\)',r'\1',b))).strip()
def sents(b):
    b=ABB.sub(lambda m:m[0].replace('.','\0'),b); return [s.replace('\0','.').strip() for s in SENT.split(b) if W.search(s)]
def cv(x): return float(np.std(x)/np.mean(x)) if len(x)>=3 and np.mean(x)>0 else np.nan
def feats(md,model=None,units='sent'):
    H,P,L,seq,ncode=blocks(md); f={}
    pc=[clean(b) for b in P]; lc=[clean(b) for b in L]
    psents=[sents(b) for b in pc]; S=[s for x in psents for s in x]+[s for b in lc for s in sents(b)]
    if not S: return None
    toks=[W.findall(s) for s in S]; low=[[re.sub(r"['’]s$",'',w.lower().replace('’',"'")) for w in t] for t in toks]
    allw=[w for t in low for w in t]; n=len(allw)
    if n<3: return None
    k=1000/n; cont=[[w for w in t if w not in FW and w[0].isalpha() and len(w)>1] for t in low]; ac=[w for c in cont for w in c]
    sl=[len(t) for t in toks]; pl=[sum(len(W.findall(s)) for s in x) for x in psents if x]
    f['words']=n; f['nsent']=len(S); f['sent_len']=np.mean(sl); f['sent_cv']=cv(sl); f['long_sent']=np.mean([x>30 for x in sl])
    f['para_len']=np.mean(pl) if pl else np.nan; f['para_cv']=cv(pl); f['one_sent_para']=np.mean([len(x)==1 for x in psents if x]) if pl else np.nan
    lw=sum(len(W.findall(x)) for x in lc); f['list_share']=lw/n; f['headings']=len(H)*k; f['bold']=md.count('**')/2*k; f['codeblocks']=ncode*k
    num=[sum(c.isdigit() for c in w[:1]) for t in toks for w in t]; code=[len(re.findall(r'`[^`]+`|\b\w+_\w+\b|\b[a-z]+[A-Z]\w+|\w+\(\)',s)) for s in S]
    name=[sum(1 for i,w in enumerate(t) if i>0 and w[0].isupper() and w not in('I',"I'm","I've","I'd","I'll")) for t in toks]
    nn=[sum(w[0].isdigit() for w in t) for t in toks]
    f['numbers']=sum(nn)*k; f['names']=sum(name)*k; f['code']=sum(code)*k; f['specifics']=f['numbers']+f['names']+f['code']
    f['no_specifics']=np.mean([a+b+c==0 and not re.search(r'["“]',s) for a,b,c,s in zip(nn,name,code,S)])
    cs=[CONC[l] for l in map(lemma,ac) if l in CONC]; f['concrete']=np.mean(cs) if cs else np.nan; f['abstract_sh']=np.mean([c<2.5 for c in cs]) if cs else np.nan
    f['rarity']=-np.mean([math.log10(FREQ.get(lemma(w),0)+1) for w in ac]) if ac else np.nan
    f['word_len']=np.mean([len(w) for w in allw]); f['lex_density']=len(ac)/n
    f['mattr50']=np.mean([len(set(allw[i:i+50]))/50 for i in range(0,n-49,5)]) if n>=50 else np.nan
    raw=' '.join(S).encode(); f['zip_all']=len(zlib.compress(raw,9))/len(raw); f['zip_1500']=len(zlib.compress(raw[:1500],9))/1500 if len(raw)>=1500 else np.nan
    tg=Counter(zip(allw,allw[1:],allw[2:])); f['rep3']=sum(c-1 for c in tg.values())/max(1,sum(tg.values()))
    seen=set(); new=[]; 
    for c in cont: new.append(len(set(c)-seen)); seen|=set(c)
    f['new_per_sent']=np.mean(new); m=min(n,150); head=[w for w in allw[:m] if w not in FW and w[0].isalpha()]; f['uniq_cont_150']=len(set(head))/m if n>=150 else np.nan
    cc=Counter(lemma(w) for w in ac); f['top_word_sh']=max(cc.values())/len(ac) if len(ac)>=20 else np.nan
    car=[len(set(b)&set(a))/len(set(b)) for a,b in zip(cont,cont[1:]) if b]; f['carry']=np.mean(car) if car else np.nan; f['disjoint']=np.mean([c==0 for c in car]) if car else np.nan
    op=[t[0] for t in low if t]; oc=Counter(op); f['same_open']=sum(c for c in oc.values() if c>1)/len(op) if len(op)>=5 else np.nan
    f['vague']=sum(w in VAGUE for w in allw)*k; f['connect']=sum(w in CONN for w in allw)*k; f['hedge']=sum(w in HEDGE for w in allw)*k; f['nominal']=sum(bool(NOM.search(w)) and len(w)>6 for w in allw)*k
    f['pron_first']=sum(w in('i','we','my','our',"i'm","i've") for w in allw)*k; f['you']=sum(w in('you','your',"you're") for w in allw)*k
    sg=[set(zip(t,t[1:],t[2:])) for t in low]; ok=[i for i,t in enumerate(cont) if len(set(t))>=4]
    mj=0;cov=0
    for a in range(len(ok)):
        best=0
        for b in range(a):
            i,j=ok[a],ok[b]; A,B=set(cont[i]),set(cont[j]); v=len(A&B)/min(len(A),len(B)); best=max(best,v)
        mj=max(mj,best); cov+=best>=.6
    f['max_overlap']=mj if len(ok)>1 else np.nan; f['dup_sent_lex']=cov/len(ok) if len(ok)>1 else np.nan
    he=[]
    for (a,x),(b,y) in zip(seq,seq[1:]):
        if a=='h' and b!='h':
            hx={lemma(w) for w in re.findall(r"[a-z][a-z'\-]+",x.lower()) if w not in FW}; ys=sents(clean(y))
            if hx and ys: he.append(len(hx&{lemma(w) for w in re.findall(r"[a-z][a-z'\-]+",ys[0].lower())})/len(hx))
    f['head_echo']=np.mean(he) if he else np.nan
    if model is not None and len(S)<=400:
        E=model.encode(S); E=E/np.maximum(np.linalg.norm(E,axis=1,keepdims=True),1e-9); C=E@E.T; q=[i for i,x in enumerate(sl) if x>=5]
        if len(q)>=3:
            D=C[np.ix_(q,q)]; near=np.array([D[i,:i].max() for i in range(1,len(q))]); f['near_mean']=near.mean(); f['near_max']=near.max(); f['dup_70']=np.mean(near>=.7); f['dup_80']=np.mean(near>=.8)
            adj=np.array([D[i,i-1] for i in range(1,len(q))]); f['adj_mean']=adj.mean(); f['adj_sd']=adj.std(); iu=np.triu_indices(len(q),1); f['all_mean']=D[iu].mean()
        if len(pc)>=3:
            Q=model.encode(pc); Q=Q/np.maximum(np.linalg.norm(Q,axis=1,keepdims=True),1e-9); f['recap']=float((Q[:-1]@Q[-1]).max()); f['first_last']=float(Q[0]@Q[-1])
    return f
def partial(x,y,ctrl,grp=None):
    from scipy.stats import rankdata
    x,y=np.asarray(x,float),np.asarray(y,float); ok=np.isfinite(x)&np.isfinite(y)
    for c in ctrl: ok&=np.isfinite(np.asarray(c,float))
    x,y=x[ok],y[ok]; n=len(x)
    if n<30 or np.std(x)==0: return np.nan,np.nan,n
    r=lambda v:(rankdata(v)/len(v))-.5
    X,Y=r(x),r(y); raw=np.corrcoef(X,Y)[0,1]; Z=[np.ones(n)]
    for c in ctrl: z=r(np.asarray(c,float)[ok]); Z+=[z,z**2]
    if grp is not None:
        g=np.asarray(grp)[ok]; u,inv=np.unique(g,return_inverse=True); cnt=np.bincount(inv); dm=lambda v:v-(np.bincount(inv,v)/cnt)[inv]
        X,Y=dm(X),dm(Y); Z=[dm(z) for z in Z[1:]]
    Z=np.stack(Z,1) if Z else np.zeros((n,1)); 
    if Z.shape[1]:
        X=X-Z@np.linalg.lstsq(Z,X,rcond=None)[0]; Y=Y-Z@np.linalg.lstsq(Z,Y,rcond=None)[0]
    return raw,float(np.corrcoef(X,Y)[0,1]),n
