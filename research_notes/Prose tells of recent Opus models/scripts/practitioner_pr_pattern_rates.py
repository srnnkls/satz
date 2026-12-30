# own computation 2: length-matched (>=100 prose words) baseline, author-clustered bootstrap CIs
import json,glob,re,collections,sys,random
from multiprocessing import Pool
D=sys.argv[1]; OUT=sys.argv[2]
P=dict(
 so_det=r', so (?:the|a|an|it|its|every|no|nothing|each|any|both|that|this|they|there|[a-z]+s)\b', so_nothing=r'\bso (?:nothing|every|no|any)\b',
 stays=r'\bstays?\b', keeps=r'\bkeeps?\b', holds=r'\bholds?\b', carries=r'\bcarr(?:y|ies)\b', leaves=r'\bleaves?\b', reads_v=r'\breads\b', says=r'\bsays\b', says_so=r'\bsays? so\b', names_v=r'\bnames (?:the|a|its|every|each|both|which)\b', sits=r'\bsits?\b', asks=r'\basks\b', gains=r'\bgains\b', sees=r'\bsees\b', gets_a=r'\bgets (?:a|an|its|the)\b', refused=r'\brefus(?:e|es|ed|al|ing)\b', survives=r'\bsurviv(?:e|es|ed|ing)\b', lands=r'\b(?:lands|landed|landing)\b',
 nothing=r'\b[Nn]othing\b', nothing_else=r'\b[Nn]othing else\b', never=r'\bnever\b', every=r'\b[Ee]very\b', only=r'\bonly\b', still=r'\bstill\b', already=r'\balready\b', now=r'\bnow\b', by_hand=r'\bby hand\b', own=r'\b(?:its|their) own\b', of_its_own=r'\bof its own\b', a_real=r'\ba real\b', plus=r'\bplus (?:a|an|the|one|two)\b', alone=r'\balone\b', beside=r'\bbeside\b', untouched=r'\b(?:untouched|unchanged)\b',
 which_is=r', which (?:is|was|are|means|makes)\b', which_is_whatwhy=r', which is (?:what|why|how|where)\b', rather_than=r'\brather than\b', comma_not=r', not [a-z]+\b', silently=r'\bsilent(?:ly)?\b', genuine=r'\bgenuine(?:ly)?\b', honest=r'\bhonest(?:ly)?\b', load_bearing=r'\bload[- ]bearing\b', seam=r'\bseams?\b', shape=r'\bshapes?\b', the_real=r'\bthe (?:real|actual) [a-z]+\b', on_purpose=r'\b(?:on purpose|deliberate(?:ly)?|intentional(?:ly)?|by design)\b', exactly=r'\bexactly\b', actually=r'\bactually\b',
 not_verified=r'(?i)\bnot (?:verified|checked|tested|run|measured)\b', no_X_no_Y=r'\b[Nn]o [\w-]+(?: [\w-]+)?,? (?:and |or )?no [\w-]+', nothing_verb=r'(?:^|[.;] )Nothing [a-z]+s\b', used_to=r'\bused to\b', numbers_word=r'\b(?:two|three|four|five|six|seven|eight|nine|ten)\b', em_dash='—', semicolon=r';(?=\s)', colon_mid=r'[a-z]: [a-z]', arrow=r'(?:→|\s->\s|=>)', bold=r'\*\*[^*\n]{2,60}\*\*',
 stock=r'(?i)\b(?:additionally|boasts|bolstered|delves?|emphasizing|enduring|garner|intricate|intricacies|interplay|meticulously|pivotal|underscores?|tapestry|testament|vibrant|fostering|highlighting|showcasing|showcases|dependable|multifaceted|prioritize)\b', oldmkt=r'(?i)\b(?:comprehensive|robust|seamless(?:ly)?|leverag(?:e|es|ing)|enhance[sd]?|enhancing|streamlin\w+|crucial|ensur(?:e|es|ing))\b')
R={k:re.compile(v) for k,v in P.items()}
def clean(b):
    t=re.sub(r'(?s)<!--.*?-->',' ',b); t=re.sub(r'(?s)```.*?(?:```|$)',' ',t); t=re.sub(r'`[^`\n]*`',' X ',t); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t); t=re.sub(r'https?://\S+',' ',t)
    return re.sub(r'(?im)^.*(?:Generated with|co-authored-by|claude-session).*$',' ',t)
def one(f):
    m=f[-16:-9]; out=[]
    for l in open(f):
        try: r=json.loads(l)
        except: continue
        b=r.get('body') or ''; a=r.get('author') or ''
        if '[bot]' in a or re.search(r'(?i)dependabot|renovate|snyk|<summary>Release notes',b): continue
        g=None
        if m<='2025-03': g='BASE'
        else:
            mods={(x[0].title()+' '+x[1].replace('-','.')) for x in re.findall(r'(?i)Claude[ -](Opus|Sonnet|Fable|Haiku)[ -](\d(?:[.-]\d)?)(?!\d)',b)}
            cc=bool(re.search(r'Generated with \[?Claude Code|claude\.com/claude-code|claude\.ai/code|co-authored-by: *claude',b,re.I))
            if len(mods)==1 and cc: g=mods.pop()
            elif cc and m>='2026-10': g='CC 26Q4 (any)'
        if not g: continue
        t=clean(b)
        ws=re.findall(r"[A-Za-z][A-Za-z'’-]*",t); n=len(ws)
        if n<100: continue
        low=[w.lower() for w in ws]
        if sum(w in ('the','a','to','is','and','of','in') for w in low)/n<.08: continue  # crude English filter
        out.append((g,a,n,{k:len(rx.findall(t)) for k,rx in R.items()}))
    return out
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob(D+'/*.jsonl')) if f[-16:-9]<='2025-03' or f[-16:-9]>='2026-02']
    A=collections.defaultdict(lambda: collections.defaultdict(list))
    with Pool() as p:
        for o in p.imap(one,fs):
            for g,a,n,c in o:
                if len(A[g][a])<5: A[g][a].append((n,c))
    random.seed(0); res={}
    for g,au in A.items():
        if len(au)<25: continue
        per=[(sum(n for n,_ in v),collections.Counter({k:sum(c[k] for _,c in v) for k in P})) for v in au.values()]
        W=sum(n for n,_ in per); est={k:1000*sum(c[k] for _,c in per)/W for k in P}
        ci={}
        if len(per)<4000:
            B=[]
            for _ in range(300):
                s=random.choices(per,k=len(per)); w=sum(n for n,_ in s); B.append({k:1000*sum(c[k] for _,c in s)/w for k in P})
            for k in P:
                x=sorted(b[k] for b in B); ci[k]=(x[7],x[292])
        res[g]=dict(prs=sum(len(v) for v in au.values()),authors=len(au),words=W,est=est,ci=ci)
    json.dump(res,open(OUT,'w'))
    cols=['BASE','Opus 4.6','Opus 4.7','Opus 4.8','Opus 5','Opus 5.5','Opus 5.6','Fable 5','Fable 5.1','Fable 5.2','Sonnet 5','Sonnet 5.5','CC 26Q4 (any)']
    cols=[c for c in cols if c in res]
    for c in cols: print(c,res[c]['prs'],res[c]['authors'],res[c]['words'])
    print(''.ljust(16),*[c[:9].rjust(9) for c in cols],'  Opus5.5 CI')
    for k in sorted(P,key=lambda k:-(res['Opus 5.5']['est'][k]+.01)/(res['BASE']['est'][k]+.01)):
        print(k.ljust(16),*[f"{res[c]['est'][k]:9.3f}" for c in cols],'  [%.2f-%.2f]'%res['Opus 5.5']['ci'][k], 'x%.1f'%(res['Opus 5.5']['est'][k]/max(res['BASE']['est'][k],1e-3)))
