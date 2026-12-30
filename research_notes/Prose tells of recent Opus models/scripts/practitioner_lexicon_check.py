# own computation 3: our lexicon entries, per-million rate and doc share, base vs model cohorts; plus tbhb ConsequenceClause regex
import json,glob,re,collections,sys
from multiprocessing import Pool
D=sys.argv[1]
STOCK="additionally boasts bolstered delve delves emphasizing enduring garner intricate intricacies interplay meticulously pivotal underscore underscores tapestry testament vibrant fostering highlighting showcasing showcases dependable multifaceted prioritize quietly crucial robust seamless leverage comprehensive ensure ensures enhance enhanced streamline however therefore furthermore moreover note importantly genuinely honest actually basically simply essentially notably specifically ultimately remains meaningful practical deliberate steady measured refused refuses stays keeps carries holds reads says asks names untouched unchanged beside plain nothing every never still only already whole real alone".split()
PH={'it_is_worth':r'\bworth (?:noting|flagging|mentioning)\b','signpost_here':r"\b[Hh]ere(?:'s| is) (?:what|why|the|how)\b",'why_matters':r'\b[Ww]hy (?:this|it) matters\b','this_matters':r'\b[Tt]his matters\b','not_just_but':r'\bnot (?:just|only|merely|simply)\b','consequence_simple':r', so (?:the|a|an|every|each|its|their|any|these|those) (?:[a-z-]+ ){0,3}[a-z]+s\b','what_changed_h':r'(?m)^#{1,4} *What(?: changed| this| was| is|\'s)?\b','why_h':r'(?m)^#{1,4} *Why\b','not_done_h':r'(?im)^#{1,4} *(?:not (?:in|done|covered|verified|tested|included)|out of scope|what (?:this|i) (?:does not|did not|doesn\'t|didn\'t))','left_out':r'(?i)\b(?:left out|not in this (?:PR|change)|out of scope|deliberately (?:not|left))\b','byte_for_byte':r'(?i)\bbyte[- ]for[- ]byte\b|\bbyte-identical\b','X_and_Y_stays':r', and [^.,;]{3,50} stays?\b','before_now':r'(?i)\bbefore(?: this)?,? .{5,120}\bnow\b','used_as_before':r'\bas before\b','no_longer':r'\bno longer\b','that_is_why':r"\b[Tt]hat(?:'s| is) (?:why|what|how)\b",'bare_neg_sentence':r'(?:^|[.!?]\s)(?:No|Nothing|Not) [^.!?]{2,60}\.','colon_list':r': [a-z][^.;:\n]*,'}
RS={w:re.compile(r'\b'+w+r'\b',re.I) for w in STOCK}; RP={k:re.compile(v) for k,v in PH.items()}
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
            mods={(x[0].title()+' '+x[1].replace('-','.')) for x in re.findall(r'(?i)Claude[ -](Opus)[ -](\d(?:[.-]\d)?)(?!\d)',b)}
            g=mods.pop() if len(mods)==1 else None
            if m>='2026-10': g=g or 'CC26Q4'
            elif '2026-05'<=m<='2026-08': g=g or 'CC26May-Aug'
            if not g: continue
        t=clean(b); n=len(re.findall(r"[A-Za-z][A-Za-z'’-]*",t))
        if n<100: continue
        low=t.lower()
        if len(re.findall(r'\b(?:the|a|to|is|and|of|in)\b',low))/n<.08: continue
        # sentence stats
        c={w:len(rx.findall(t)) for w,rx in RS.items() if w in low}; c.update({k:len(rx.findall(t)) for k,rx in RP.items()})
        out.append((g,a,n,c))
    return out
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob(D+'/*.jsonl')) if f[-16:-9]<='2025-03' or f[-16:-9]>='2026-02']
    W=collections.Counter(); N=collections.Counter(); C=collections.defaultdict(collections.Counter); cap=collections.Counter()
    with Pool() as p:
        for o in p.imap(one,fs):
            for g,a,n,c in o:
                cap[g,a]+=1
                if cap[g,a]>5: continue
                W[g]+=n; N[g]+=1; C[g].update(c)
    cols=['BASE','CC26May-Aug','CC26Q4','Opus 4.7','Opus 4.8','Opus 5','Opus 5.5','Opus 5.6']
    print(*[(c,N[c],W[c]) for c in cols])
    print('per million words'.ljust(20),*[c.rjust(12) for c in cols])
    for k in list(PH)+STOCK: print(k.ljust(20),*[f"{1e6*C[c][k]/W[c]:12.0f}" for c in cols])
