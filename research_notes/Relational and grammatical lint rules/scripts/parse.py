# parse sentences of all groups with spaCy; one pickle per group: list of (doc, sid, kind, tokens)
import pickle,re,sys,os,random,warnings; warnings.filterwarnings("ignore")
import multiprocessing as mp
S=os.environ["WORK"]+"/"; os.chdir(S+"praise"); sys.path.insert(0,S+"praise")
def clean(t):
    t=re.sub(r"!\[[^\]]*\]\([^)]*\)"," ",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"\[([^\]]*)\]\[[^\]]*\]",r"\1",t)
    t=re.sub(r"``?[^`\n]+``?"," Foo ",t); t=re.sub(r"\*\*|__|(?<!\w)[*_](?=\w)|(?<=\w)[*_](?!\w)|~~","",t); t=re.sub(r"<[^>]{1,80}>"," ",t); t=re.sub(r"https?://\S+","Foo",t); return re.sub(r"\s+"," ",t).replace(" ,",",").replace(" .",".").strip()
def work(a):
    import spacy; name,sents=a; nlp=spacy.load("en_core_web_sm",disable=["ner"]); out=[]
    for (d,i,k),doc in zip([s[:3] for s in sents],nlp.pipe([s[3] for s in sents],batch_size=256)): out.append((d,i,k,[(t.text,t.lemma_,t.pos_,t.tag_,t.dep_,t.head.i) for t in doc]))
    return name,out
def groups():
    from lib import NAMED,GEN,hsh; J={}
    for f in sorted(os.listdir("dump")):
        g=f[:-4]
        if g[:2]=="p-" and g not in NAMED or g in("dev-readme-human","test-readme-human"): continue
        D=pickle.load(open("dump/"+f,"rb")); bad=set()
        try: bad=set(pickle.load(open(f"overlap_{g}.pkl","rb")))
        except FileNotFoundError: pass
        rng=random.Random(g); files=[x for x in D if x not in bad and (g[:2]=="p-" or "docs" in g or GEN.get((g,x)) in("guide","readme"))]; rng.shuffle(files)
        n=0; L=[]; cap=2600 if g[:2]=="p-" else 9000
        for x in files:
            s=[(x,i,t) for i,t in enumerate(D[x]) if t[2]=="sentence" and 4<=len(t[7].split())<=60]
            if len(s)<8: continue
            st=rng.randrange(max(1,len(s)-45+1)); s=s[st:st+45]   # a run of up to 45 sentences per document
            L+=[(x,i,"s",clean(t[5])) for x,i,t in s]; n+=len(s)
            if n>=cap: break
        J[g]=L
    return J
if __name__=="__main__":
    J=groups(); print({g:len(l) for g,l in J.items()},sum(map(len,J.values())))
    jobs=[(g,l[i:i+3000]) for g,l in J.items() for i in range(0,len(l),3000)]; R={}
    with mp.Pool(4) as p:
        for g,o in p.imap_unordered(work,jobs): R.setdefault(g,[]).extend(o)
    pickle.dump(R,open(S+"gram/parsed.pkl","wb"))
