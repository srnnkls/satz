import json,glob,re,collections,sys,hashlib
from multiprocessing import Pool
D=sys.argv[1]
F=dict(
 verbs=r"\b(?:stays?|holds?|carries|keeps?|reads|says|names|refuses|refused|asks|leaves|gains|sees|sits|lands|survives)\b",
 verbs_det=r"\b(?:[Tt]he|[Aa]n?|[Ee]ach|[Ee]very|[Tt]his|[Ii]ts|[Nn]o|X) (?:[\w'-]+ ){0,3}(?:stays?|holds?|carries|keeps?|reads|says|names|refuses|asks|leaves|gains|sees|sits|lands|survives)\b",
 absolutes=r"\b(?:[Nn]othing|[Ee]very|[Nn]ever|only|still|already|whole)\b",
 so_clause=r", so (?:the|a|an|every|each|its|their|any|no|nothing|it|they|these|those)\b",
 neg_sentence=r"(?:^|[.!?]\s)(?:No|Nothing|Not) [^.!?]{2,60}\.",
 em_dash="—", stock=r"(?i)\b(?:additionally|boasts|bolstered|delves?|emphasizing|enduring|garner|intricate|intricacies|interplay|meticulously|pivotal|underscores?|tapestry|testament|vibrant|fostering|highlighting|showcasing|showcases|dependable|multifaceted|prioritize|quietly)\b",
 famous=r"(?i)\b(?:load-bearing|genuinely|honest(?:ly)?|seams?|quietly)\b")
R={k:re.compile(v) for k,v in F.items()}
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
        cc=bool(re.search(r'Generated with \[?Claude Code|claude\.com/claude-code|claude\.ai/code|co-authored-by: *claude',b,re.I))
        if m<='2025-03': g='BASE'
        elif not cc: continue
        else:
            mods={(x[0].title()+' '+x[1].replace('-','.')) for x in re.findall(r'(?i)Claude[ -](Opus|Fable)[ -](\d(?:[.-]\d)?)(?!\d)',b)}
            g=mods.pop() if len(mods)==1 else ('CC26Q4' if m>='2026-10' else None)
            if not g: continue
        t=clean(b); n=len(re.findall(r"[A-Za-z][A-Za-z'’-]*",t))
        if n<100: continue
        if len(re.findall(r'\b(?:the|a|to|is|and|of|in)\b',t.lower()))/n<.08: continue
        ex=[]
        if g in('Opus 5.5','Opus 5.6'):
            ex=[s.strip() for s in re.split(r'(?<=[.!?])\s+|\n',t) if 40<len(s)<170 and R['verbs_det'].search(s) and 'X' not in s][:2]
        out.append((g,a,n,{k:1000*len(rx.findall(t))/n for k,rx in R.items()},ex))
    return out
def auc(p,n):
    import bisect
    n=sorted(n); return sum((bisect.bisect_left(n,x)+bisect.bisect_right(n,x))/2 for x in p)/len(p)/len(n)
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob(D+'/*.jsonl')) if f[-16:-9]<='2025-03' or f[-16:-9]>='2026-02']
    S=collections.defaultdict(list); cap=collections.Counter(); E=[]
    with Pool() as p:
        for o in p.imap(one,fs):
            for g,a,n,c,ex in o:
                cap[g,a]+=1
                if cap[g,a]>2: continue
                c['combo']=c['verbs']+c['so_clause']+c['absolutes']
                S[g].append(c); E+= [(g,x) for x in ex]
    B=S['BASE']; print({g:len(v) for g,v in S.items()})
    for k in list(F)+['combo']:
        b=sorted(c[k] for c in B); th=b[int(.99*len(b))]; th5=b[int(.95*len(b))]
        print(k.ljust(13),'human mean %.2f p95 %.1f p99 %.1f'%(sum(b)/len(b),th5,th),'|',*[f"{g}: AUC {auc([c[k] for c in S[g]],b):.3f} TPR@1%FP {sum(c[k]>th for c in S[g])/len(S[g]):.2f} |" for g in ('Opus 4.8','Opus 5','Opus 5.5','Opus 5.6','Fable 5','CC26Q4') if g in S])
    import random; random.seed(3); random.shuffle(E)
    for e in E[:26]: print(e)
