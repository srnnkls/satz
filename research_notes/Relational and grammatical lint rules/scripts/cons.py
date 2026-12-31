# constructions over spaCy parses: f(T, prev) -> bool. T = [(text, lemma, pos, tag, dep, head)]
import collections,difflib
def kids(T):
    k=collections.defaultdict(list)
    for i,t in enumerate(T):
        if t[5]!=i: k[t[5]].append(i)
    return k
PERSON=set("user users developer developers reader readers author authors maintainer maintainers person people team teams reviewer reviewers contributor contributors engineer engineers customer customers admin administrator operator operators programmer programmers writer writers client clients company companies someone anyone everyone nobody one who community student students researcher researchers owner owners human humans we you i he she they agent agents manager group vendor vendors employee employees man woman child children parent member members player players".split())
MIND=set("decide know want refuse say tell ask learn forget remember care believe think trust insist earn promise lie admit claim deserve hope wish like love hate worry agree disagree pretend notice understand complain guess intend prefer choose judge blame argue worry doubt mean speak talk whisper listen".split())
BODY=set("sit live die walk wear eat sleep breathe fight win lose survive buy pay carry stand travel ride wait hide hand sink kill bite own hold land reach meet".split())
ABSTR=("tion","ment","ness","ity","ance","ence","sion","ship","ism","cy")
def shape(T): return [t[2] if t[2] not in("DET","ADP","PRON","AUX","PART","CCONJ","SCONJ") else t[0].lower() for t in T if t[2] not in("PUNCT","SPACE")]
def tags(T): return [t[2] for t in T if t[2] not in("PUNCT","SPACE","SYM")]
def finite(T): return any(t[3] in("VBZ","VBP","VBD","MD") for t in T)
def subj(T,k,i,deps=("nsubj","nsubjpass")): return [j for j in k[i] if T[j][4] in deps]
def words(T): return sum(t[2] not in("PUNCT","SPACE","SYM") for t in T)
def F(T,P):
    k=kids(T); n=len(T); o={}; low=[t[0].lower() for t in T]; end=n-1
    while end>0 and T[end][2]=="PUNCT": end-=1
    root=[i for i,t in enumerate(T) if t[4]=="ROOT"]; r=root[0] if root else 0
    def inan(j): return T[j][2] in("NOUN","PROPN") and T[j][1].lower() not in PERSON and T[j][0].lower() not in PERSON and T[j][0]!="Foo" or False
    o["mind-verb"]=any(t[2]=="VERB" and t[1] in MIND and any(inan(j) and T[j][2]=="NOUN" for j in subj(T,k,i,("nsubj",))) for i,t in enumerate(T))
    o["body-verb"]=any(t[2]=="VERB" and t[1] in BODY and any(inan(j) and T[j][2]=="NOUN" for j in subj(T,k,i,("nsubj",))) for i,t in enumerate(T))
    o["so-clause"]=any(low[i]=="so" and i>0 and low[i-1]=="," and i+1<n and low[i+1]!="that" and any(T[j][3] in("VBZ","VBP","VBD","MD") for j in range(i+1,min(n,i+12))) for i in range(n))
    o["whose"]="whose" in low
    o["is-what"]=any(low[i]=="what" and T[i-1][1]=="be" for i in range(1,n))
    o["what-is"]=n>3 and low[0]=="what" and any(T[j][1]=="be" and T[j][4]=="ROOT" for j in range(n)) and T[-1][0]!="?"
    o["verbless"]=not any(t[2] in("VERB","AUX") for t in T) and T[-1][0]=="." and words(T)>=3
    o["no-subject"]=T[r][3]=="VBZ" and not any(T[j][4] in("nsubj","nsubjpass","expl","csubj") for j in k[r]) and r<=1 and T[-1][0]=="."
    o["ing-tail"]=any(t[3]=="VBG" and t[4] in("advcl","acl") and i>3 and any(low[j]=="," for j in range(max(0,i-2),i)) and T[t[5]][5]<=i and end-i<=14 for i,t in enumerate(T))
    o["appos-tail"]=any(t[4]=="appos" and t[2]=="NOUN" and end-i<=12 and i>3 and any(low[j] in(",","—","–") for j in range(t[5]+1,i)) and any(T[j][4] in("det","amod","relcl","acl","prep") for j in k[i]) and all(j>=i-6 for j in[i]) and max([i]+[j for j in k[i]])>=end-6 for i,t in enumerate(T))
    o["appos-that"]=any(t[4]=="appos" and t[2]=="NOUN" and any(T[j][4]=="relcl" for j in k[i]) for i,t in enumerate(T))
    o["bare-relative"]=any(t[4]=="relcl" and t[2] in("VERB","AUX") and i>0 and not any(low[j] in("that","which","who","whom","whose","where","when","why") for j in range(T[i][5]+1,i)) and any(T[j][4]=="nsubj" for j in k[i]) for i,t in enumerate(T))
    run=best=0
    for t in T: run=run+1 if t[2] in("NOUN","PROPN") and t[0]!="Foo" else 0; best=max(best,run)
    o["noun-stack4"]=best>=4
    o["noun-stack3l"]=any(all(T[j][2]=="NOUN" and T[j][0].islower() for j in range(i,i+3)) for i in range(n-2))
    d=[i-j for i,t in enumerate(T) for j in subj(T,k,i) if t[2] in("VERB","AUX") and j<i]
    o["subj-verb10"]=any(x>=10 for x in d); o["subj-verb7"]=any(x>=7 for x in d)
    o["embed"]=any(t[4]=="relcl" and any(low[i2]!="" and T[j][4] in("nsubj","nsubjpass") and any(T[m][4]=="relcl" for m in k[j]) for j in k[i] for i2 in[j]) for i,t in enumerate(T))
    o["abstract-subj"]=any(T[j][2]=="NOUN" and T[j][0].lower().endswith(ABSTR) and not any(T[m][4] in("det","poss","amod","compound","nummod") for m in k[j]) and t[2]=="VERB" for i,t in enumerate(T) for j in subj(T,k,i,("nsubj",)))
    o["is-the-that"]=T[r][1]=="be" and any(T[j][4]=="attr" and any(low[m]=="the" for m in k[j]) and any(T[m][4]=="relcl" for m in k[j]) for j in k[r])
    o["that-is-attr"]=low[0] in("that","this") and T[r][1]=="be" and r<=1
    cl=[]
    for i,t in enumerate(T):
        if t[4] in("conj","ccomp","parataxis") and T[t[5]][2] in("VERB","AUX") and t[2] in("VERB","AUX") and subj(T,k,i):
            a,b=sorted((i,t[5])); s0=min(subj(T,k,b) or [b]); 
            sa=[T[x][2] for x in range(min(subj(T,k,a) or [a]),s0) if T[x][2] not in("PUNCT","CCONJ")]; sb=[T[x][2] for x in range(s0,n) if T[x][2] not in("PUNCT","CCONJ")]
            if len(sa)>=3 and len(sb)>=3: cl.append(difflib.SequenceMatcher(None,sa,sb).ratio())
    o["parallel-clauses"]=any(x>=.8 for x in cl)
    o["clause-splice"]=any(t[4]=="ccomp" and i<t[5] and any(low[j] in(";",":","—","–") for j in range(i,t[5])) for i,t in enumerate(T))
    o["gapping"]=any(low[i] in(",",";") and i+3<n and T[i+1][2] in("DET","NOUN","PROPN","NUM") and i>2 for i in range(n)) and any(t[4]=="conj" and t[2] in("NOUN","PROPN","NUM") and T[t[5]][2]=="VERB" for t in T)
    o["one-x"]=any(low[i]=="," and low[i+1]=="one" and T[i+2][2] in("NOUN","PROPN") for i in range(n-2))
    o["own"]=any(low[i]=="own" and T[i][2]!="VERB" and i and T[i-1][3] in("PRP$","POS") for i in range(n))
    o["poss-inan"]=any(t[4]=="poss" and t[2]=="NOUN" and t[1] not in PERSON for t in T)
    o["poss-chain"]=any(t[4]=="poss" and any(T[j][4]=="poss" for j in k[i]) for i,t in enumerate(T))
    ofc=0
    for i,t in enumerate(T):
        c=0;x=i
        while T[x][4]=="pobj" and T[T[x][5]][4]=="prep": 
            c+=1;x=T[T[x][5]][5]
            if c>8:break
        ofc=max(ofc,c)
    o["prep-chain3"]=ofc>=3; o["prep-chain4"]=ofc>=4
    o["comparative-no-than"]=any(t[3] in("JJR","RBR") and low[i] not in("more","less","later","earlier","further","lower","higher","upper","newer","older","larger","smaller","better","longer") for i,t in enumerate(T)) and "than" not in low and "the" not in[low[max(0,i-1)] for i,t in enumerate(T) if t[3] in("JJR","RBR")]
    o["nominal-light"]=any(t[1] in("make","give","take","have","do","perform","conduct","provide") and t[2]=="VERB" and any(T[j][4]=="dobj" and T[j][0].lower().endswith(("tion","ment","sion","ance","sis")) for j in k[i]) for i,t in enumerate(T))
    o["there-is-that"]=any(t[4]=="expl" and low[i]=="there" for i,t in enumerate(T)) and any(t[4]=="relcl" for t in T)
    o["it-cleft"]=low[0]=="it" and n>4 and T[1][1]=="be" and any(t[4]=="relcl" and T[t[5]][5]==1 for t in T)
    o["adv-front"]=T[0][2]=="ADV" and T[0][3]=="RB" and n>2 and low[1]==","
    o["two-adj"]=any(T[i][2]=="ADJ" and T[i+1][2]=="CCONJ" and T[i+2][2]=="ADJ" and T[i+2][4]=="conj" for i in range(n-2))
    o["adj-comma-adj"]=any(T[i][2]=="ADJ" and low[i+1]=="," and T[i+2][2]=="ADJ" and T[i+3][2] in("NOUN",) for i in range(n-3))
    o["triad"]=any(T[i][4]=="conj" and T[T[i][5]][4]=="conj" and not any(T[j][4]=="conj" for j in k[i]) and T[T[T[i][5]][5]][4]!="conj" and T[i][2]==T[T[i][5]][2]==T[T[T[i][5]][5]][2] for i in range(n))
    o["triad-verb"]=any(T[i][4]=="conj" and T[T[i][5]][4]=="conj" and T[i][2]=="VERB" and not any(T[j][4]=="conj" for j in k[i]) and T[T[i][5]][2]=="VERB" for i in range(n))
    o["if-tail"]=any(t[4]=="advcl" and i>t[5] and any(low[j] in("because","since") for j in k[i]) for i,t in enumerate(T))
    o["which-tail"]=any(low[i]=="which" and i>3 and low[i-1]=="," and T[i+1][2] in("VERB","AUX") for i in range(n-1))
    o["neg-verb-pair"]=any(low[i] in(",",";") and any(low[j] in("not","never","no","n't") for j in range(i+1,min(n,i+5))) for i in range(n)) and T[-1][0]=="."
    o["short5"]=words(T)<=5 and T[-1][0]=="." and finite(T)
    o["short-after-long"]=P is not None and words(T)<=7 and words(P)>=18 and T[-1][0]=="."
    if P is not None:
        a,b=tags(P),tags(T); m=0
        for x,y in zip(a,b):
            if x!=y: break
            m+=1
        o["same-opening4"]=m>=4; o["same-shape"]=min(len(a),len(b))>=6 and difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()>=.8
        o["same-first-word"]=low[0]==P[0][0].lower() and low[0] not in("the","a","foo","if","to","this","it","you")
    else: o["same-opening4"]=o["same-shape"]=o["same-first-word"]=o["short-after-long"]=False
    o["verb-final"]=T[end][2]=="VERB" and T[end][3] in("VBZ","VBP","VBD","VB") 
    o["obj-pronoun-end"]=low[end] in("it","them","one","that","this") 
    o["passive-by"]=any(t[4]=="agent" for t in T)
    o["neg-subj"]=any(t[4] in("nsubj","nsubjpass") and (low[i] in("nothing","nobody","none","neither") or any(low[j]=="no" for j in k[i])) for i,t in enumerate(T))
    o["dash-any"]="—" in low or " – " in " ".join(low)
    return o
