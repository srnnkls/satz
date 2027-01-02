# measures for every sentence of every kept case: structure, prior mention, rarity, satz's rules
import sys
import os; os.environ["OMP_NUM_THREADS"]="1"
import warnings; warnings.filterwarnings("ignore")
import re,json,pickle,collections,subprocess,tempfile,random
from multiprocessing import Pool
from units import plain,clean,words
REL={"that","which","who","whom","whose","where","when","why"}
VAGUE=set("appropriate relevant various certain several proper suitable specific necessary related corresponding respective general common normal standard typical actual underlying overall original comprehensive ideal clear clean simple basic advanced complex reasonable significant important key core main".split())
def links(s):
    k=collections.defaultdict(list)
    for i,t in enumerate(s):
        if t[5]!=i: k[t[5]].append(i)
    for i,t in enumerate(s):
        d=t[4]; c=[s[j] for j in k[i]]
        if t[5]==i: continue
        if d=="prep" and any(x[4] in("pobj","pcomp") for x in c): yield 1
        elif d=="compound" and t[2] in("NOUN","PROPN") and s[t[5]][2]=="NOUN": yield 0
        elif d=="poss" and t[2] in("NOUN","PROPN"): yield 0
        elif d in("appos","npadvmod"): yield 0
        elif d=="relcl": yield int(any(s[j][1] in REL for j in range(min([i]+k[i]),i)))
        elif d=="acl": yield int(any(x[4]=="aux" and x[1]=="to" for x in c))
        elif d=="advcl": yield int(any(x[4]=="mark" or x[1] in REL for x in c) or any(x[4]=="aux" and x[1]=="to" for x in c))
        elif d=="xcomp" and t[2] in("VERB","AUX"): yield int(any(x[1]=="to" for x in c))
        elif d=="ccomp": yield int(any(x[4]=="mark" or x[1] in REL|{"what","how","whether"} for x in c))
        elif d in("conj","parataxis") and t[2] in("VERB","AUX") and s[t[5]][2] in("VERB","AUX"): yield int(any(x[4]=="cc" for x in [s[j] for j in k[t[5]]]+c))
def init():
    global N,Z; import spacy; from wordfreq import zipf_frequency as Z_; N=spacy.load("en_core_web_sm",disable=["ner"]); Z=Z_
ACR=re.compile(r"\b[A-Z][A-Z0-9]{1,6}s?\b"); CODE=re.compile(r"`([^`]+)`")
def one(c):
    U=c["U"]; P=[plain(u["text"]) for u in U]; out=[]; seen=set(w.lower() for l in c["doc"][:0] for w in l)
    for u,p,d in zip(U,P,N.pipe(P)):
        before=" ".join(c["doc"][:u["line"]-1]+[c["doc"][u["line"]-1][:max(0,u["col"]-1)]]); low=before.lower(); raw=clean(u["text"])
        s=[(t.text,t.lemma_.lower(),t.pos_,t.tag_,t.dep_,t.head.i) for t in d]; w=[t for t in d if t.is_alpha and t.text!="Foo"]; n=max(1,len(w)); lk=list(links(s))
        cont=[t for t in w if t.pos_ in("NOUN","PROPN","ADJ","VERB","ADV") and not t.is_stop]; z={t.i:Z(t.text.lower(),"en") for t in cont}
        known=lambda t: re.search(r"\b"+re.escape(t.lemma_.lower()[:max(4,len(t.lemma_)-2)]),low) is not None
        nouns=[t for t in w if t.pos_ in("NOUN","PROPN")]; comp=[t for t in w if t.dep_=="compound" and t.head.pos_ in("NOUN","PROPN")]
        heads=[t for t in nouns if t.dep_!="compound"]; defi=[t for t in heads if any(x.dep_=="det" and x.lower_=="the" for x in t.children)]
        stack=collections.Counter(t.head.i for t in d if t.dep_ in("compound","amod","nmod") and t.head.pos_ in("NOUN","PROPN") and t.head.i>t.i)
        ac=[a for a in ACR.findall(re.sub(CODE," ",raw)) if a not in("API","URL","HTTP","HTTPS","JSON","HTML","CSS","SQL","PDF","ID","OK","UI","CLI","CPU","GPU","RAM","XML","YAML","README","TODO","NOT","MUST","AND","OR","MAY","SHOULD","NOTE","TCP","IP","OS","US","UTC","FAQ","SDK","PR","CI","II","III")]
        code=CODE.findall(raw); dep=lambda t: 0 if t.head.i==t.i else 1+dep(t.head)
        f=dict(words=n,unnamed=lk.count(0),named=lk.count(1),nouns=len(nouns),verbs=sum(t.pos_ in("VERB",) for t in w),prep=sum(t.dep_=="prep" for t in w),
          compound=len(comp),stack3=sum(v>=2 for v in stack.values()),definite=len(defi),defnew=sum(not known(t) for t in defi),headnew=sum(not known(t) for t in heads),contnew=sum(not known(t) for t in cont),
          compnew=sum(1 for t in comp if t.i+1==t.head.i and not re.search(r"\b"+re.escape((t.text+" "+t.head.text).lower()[:-1]),low)),
          rare=sum(v<3.2 for v in z.values()),rarenew=sum(z[t.i]<3.2 and not known(t) for t in cont),meanz=(sum(z.values())/len(z) if z else 5),
          abstract=sum(bool(re.search(r"(?:tion|sion|ment|ness|ity|ance|ence|ism|ship|ability)s?$",t.text.lower())) and t.pos_=="NOUN" and len(t.text)>6 for t in w),
          acr=len(ac),acrnew=sum(not re.search(r"\b"+re.escape(a)+r"\b",before) and not re.search(re.escape(a)+r"\)|"+re.escape(a)+r"\s*\(",raw) for a in ac),
          code=len(code),codenew=sum(x not in before for x in code),pron=sum(t.lower_ in("this","that","these","those","it","they","them") and t.pos_=="PRON" and t.dep_ not in("mark","expl") and not(t.dep_ in("nsubj","nsubjpass","dobj") and t.head.dep_=="relcl") for t in w),
          pronsubj=sum(t.lower_ in("this","that","these","those","it","they") and t.dep_ in("nsubj","nsubjpass") and t.head.dep_!="relcl" for t in w),
          adj=sum(t.pos_=="ADJ" for t in w),vague=sum(t.lower_ in VAGUE and t.pos_=="ADJ" for t in w),passive=sum(t.dep_ in("nsubjpass","auxpass") for t in w),clauses=sum(t.dep_ in("advcl","relcl","ccomp","acl","xcomp","csubj") for t in w),
          depth=max([dep(t) for t in d] or [0]),maxdist=max([abs(t.i-t.head.i) for t in d] or [0]),syll=sum(max(1,len(re.findall(r"[aeiouy]+",t.text.lower()))) for t in w),paren=raw.count("("),quote=len(re.findall(r"[\"“][^\"”]{2,40}[\"”]",raw)),link=len(re.findall(r"\]\(|https?://",u["text"])),noverb=int(not any(t.pos_ in("VERB","AUX") for t in d)),
          slash=len(re.findall(r"\b[A-Za-z]{3,}/[A-Za-z]{3,}\b",re.sub(CODE,"",raw))),hyph=len(re.findall(r"\b[a-z]{3,}-[a-z]{3,}",re.sub(CODE,"",raw))),modal=sum(t.tag_=="MD" for t in w),neg=sum(t.dep_=="neg" for t in w),num=sum(t.pos_=="NUM" for t in d))
        out.append(f)
    return c["id"],out
def lint(C):
    "satz on the Markdown cases, one file per case"
    MODS="std,std/ai-text,std/clarity,std/cohesion,std/document,std/grammar,std/terms,std/prose".split(","); F=collections.defaultdict(list); md=[c for c in C if re.search(r"(?i)\.(md|mdx|markdown)$",c["path"])]
    with tempfile.TemporaryDirectory(dir=".") as t:
        for c in md: open(f"{t}/{c['id']}.md","w").write("\n".join(c["doc"])+"\n")
        p=subprocess.run([os.environ["SATZ"],"lint",t,"--enable",os.environ.get("MODS","std/clarity,std/cohesion,std/document,std/grammar,std/terms,std/prose,std/structure"),"--format","json"],capture_output=True,text=True,cwd=os.environ["EMPTY"])
        if not p.stdout.strip(): print(p.stderr[:800])
        for x in json.loads(p.stdout): F[int(re.search(r"(\d+)\.md$",x["path"]).group(1))].append((x["line"],x["column"],x["rule"],x["message"]))
    return {c["id"]:F[c["id"]] for c in md}
if __name__=="__main__":
    C=pickle.load(open(sys.argv[1] if len(sys.argv)>1 else "kept.pkl","rb")); L=lint(C)
    with Pool(int(os.environ.get("N","4")),init) as p: R=dict(p.imap_unordered(one,C,chunksize=20))
    pickle.dump((R,L),open(sys.argv[2] if len(sys.argv)>2 else "feat.pkl","wb")); print(len(C),"cases",sum(map(len,R.values())),"sentences;",len(L),"Markdown cases with",sum(map(len,L.values())),"findings",collections.Counter(x[2] for v in L.values() for x in v).most_common(60))
