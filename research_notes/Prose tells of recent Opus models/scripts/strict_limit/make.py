# human texts written before December 2022, cut to 100-2,500 words, split in two halves by author, site, book or prompt
import sys,json,gzip,io,re,os,html,hashlib,random,csv,zipfile,pickle,collections
import pyarrow.parquet as pq
from urllib.parse import urlparse
csv.field_size_limit(10**9); DL=sys.argv[1]+"/dl/"; GIT=sys.argv[1]+"/git/"
h=lambda s:int(hashlib.sha1(s.encode("utf8","replace")).hexdigest(),16)
COMMON=set("the of and to a in is that for it with as was on are be this by i you not or have from at".split())
def english(t):
    w=re.findall(r"[a-z']+",t.lower()[:6000]); return len(w)>=60 and sum(x in COMMON for x in w)/len(w)>.2 and len(re.sub(r"[\x00-\x7f\u2010-\u2027]","",t[:4000]))<.03*min(len(t),4000)
def cut(t,rng,mx=2500,mode=None):
    """whole paragraphs from a random start, up to a target length drawn between 100 and mx words"""
    P=[p for p in re.split(r"\n\s*\n",t) if p.strip()]; n=[len(p.split()) for p in P]; tot=sum(n)
    if tot<=mx and mode!="part": return t
    goal=int(100*(mx/100)**rng.random())+40; i=0 if mode=="head" else rng.randrange(max(1,len(P)-1)); o=[];c=0
    for p,k in zip(P[i:],n[i:]):
        if c+k>mx: break
        o.append(p);c+=k
        if c>=goal: break
    return "\n\n".join(o)
flat=lambda t:"\n".join(l.strip() for l in t.replace("\r","").split("\n"))
def tags(t):
    t=re.sub(r"<pre.*?</pre>","\n\n",t,flags=re.S); t=re.sub(r"<code>(.*?)</code>",lambda m:"`"+m[1].replace("`","").replace("\n"," ")+"`",t,flags=re.S); t=re.sub(r"</?(p|li|h\d|ul|ol|blockquote|br|div)[^>]*>","\n\n",t); return flat(html.unescape(re.sub(r"<[^>]+>","",t)))
def rows(f,cols): 
    p=pq.ParquetFile(DL+f)
    for b in p.iter_batches(2000,columns=cols):
        yield from zip(*[b.column(i).to_pylist() for i in range(len(cols))])
def c4():
    for f in("c4_a","c4_b"):
        for l in gzip.open(DL+f+".json.gz","rt",encoding="utf8"):
            r=json.loads(l)
            if h(r["url"])%5==0: yield urlparse(r["url"]).netloc.replace("www.",""),flat(r["text"]).replace("\n","\n\n")
def github():
    for k in range(5):
        for repo,path,t in rows(f"gh{k}.parquet",["repo_name","path","content"]):
            if re.search(r"\.(md|markdown|mdown|mkd)$",path,re.I) and not re.search(r"(?i)licen[cs]e|code_of_conduct|node_modules|vendor/|third_party",path): yield repo.split("/")[0].lower(),t
def cnn():
    for i,t in rows("cnn.parquet",["id","article"]): yield i,flat(re.sub(r"\s*\n\s*","\n\n",t))
def xsum():
    for i,t in rows("xsum.parquet",["id","document"]): yield i,flat(t).replace("\n","\n\n")
def wiki():
    for i,t in rows("wiki.parquet",["title","text"]): yield i,flat(t)
def so():
    for u,d,t in rows("so.parquet",["OwnerUserId","CreationDate","Body"]):
        if t and str(d)<"2022-11": yield "u"+str(u),tags(t)
def yelp():
    for (t,) in rows("yelp.parquet",["text"]): yield t[:80],flat(t.replace("\\n","\n").replace('\\"','"'))
def amazon():
    for (t,) in rows("amazon.parquet",["content"]): yield t[:80],t
def imdb():
    for (t,) in rows("imdb.parquet",["text"]): yield t[:80],re.sub(r"<br\s*/?>","\n",t)
def arxiv():
    for a,b in rows("arxiv.parquet",["article","abstract"]): yield b[:80],flat(b); yield b[:80],"PART"+flat(re.sub(r"@xmath\d*|@xcite","X",a)).replace("\n","\n\n")
def gutenberg():
    for t,m in rows("gutenberg.parquet",["TEXT","METADATA"]):
        t=t.replace("\r",""); 
        for _ in range(7): yield t[:200],"PART"+flat(t[len(t)//20:-(len(t)//10)])
def blogs():
    z=zipfile.ZipFile(DL+"blogs.zip")
    for n in z.namelist():
        if not n.endswith(".xml"): continue
        P=re.findall(r"<post>(.*?)</post>",z.read(n).decode("latin1"),re.S); P=[p for p in P if 110<=len(p.split())<=2500]
        for p in sorted(P,key=h)[:2]: yield n.split("/")[1].split(".")[0],flat(html.unescape(p).replace("urlLink",""))
def ellipse():
    for r in csv.DictReader(open(GIT+"ELLIPSE-Corpus/ELLIPSE_Final_github_train.csv",encoding="utf8",errors="replace")): yield r["prompt"],r["full_text"]
    z=zipfile.ZipFile(GIT+"ELLIPSE-Corpus/ELLIPSE_Final_github_test.zip")
    print("ellipse test zip",[i.filename for i in z.infolist() if i.flag_bits&1],flush=True)
    for i in z.infolist():
        if i.filename.endswith(".csv") and "__MACOSX" not in i.filename and not i.flag_bits&1:
            for r in csv.DictReader(io.StringIO(z.read(i).decode("utf8","replace"))): yield r.get("prompt","?"),r.get("full_text","")
def persuade():
    for r in csv.DictReader(open(DL+"persuade.csv",encoding="utf8",errors="replace")): yield r["essay_id_comp"],r["full_text"]
PQ={"Pile-CC":9000,"StackExchange":9000,"PubMed Abstracts":7000,"USPTO Backgrounds":6000,"PubMed Central":4500,"FreeLaw":4000,"NIH ExPorter":2300,"HackerNews":2000,"Enron Emails":1200,"EuroParl":200,"PhilPapers":80,"Ubuntu IRC":40,"Github":3000}
def pile():
    import zstandard
    r=io.TextIOWrapper(zstandard.ZstdDecompressor().stream_reader(open(DL+"pile.zst","rb")),encoding="utf8",errors="replace")
    try:
        for l in r:
            d=json.loads(l); k=d["meta"]["pile_set_name"]
            if k not in PQ: continue
            t=d["text"]
            if k=="Github" and not re.search(r"^#{1,3} \w",t[:3000],re.M) or k=="Github" and re.search(r"^\s*(import|#include|def |class |function |var |package )",t[:3000],re.M): continue
            if k in("FreeLaw","PubMed Central","PhilPapers","EuroParl","Ubuntu IRC","HackerNews"): t="PART"+t
            yield k+"\t"+t[:120],t if k=="Github" else flat(t) if k!="Pile-CC" else flat(t).replace("\n","\n\n")
    except (zstandard.ZstdError,json.JSONDecodeError) as e: print("pile stops:",str(e)[:60],flush=True)
Q={"c4":22000,"github":22000,"cnn":8000,"xsum":6000,"wiki":8000,"so":8000,"yelp":6000,"amazon":4000,"imdb":6000,"arxiv":8000,"gutenberg":7000,"blogs":14000,"ellipse":9000,"persuade":14000,"pile":10**6}
if __name__=="__main__":
    src=sys.argv[2]; seen=pickle.load(open("seen.pkl","rb")); mine=set(); rng=random.Random(src); cnt=collections.Counter(); drop=collections.Counter(); M=[]
    name=lambda t:re.sub(r"\W+"," ",t.replace("\u2019","'")).strip().lower()[:160]
    G=list(globals()[src]()) if src not in("pile","c4","github","wiki","so","yelp","amazon","xsum") else globals()[src]()
    if isinstance(G,list): rng.shuffle(G)
    for g,t in G:
        dom=src
        if src=="pile": dom,g=g.split("\t",1); g=dom+g
        q=PQ[dom] if src=="pile" else Q[src]
        if cnt[dom]>=q:
            if src!="pile": break
            continue
        if src in("yelp","amazon","so","wiki","xsum") and rng.random()>.25: continue
        part=t.startswith("PART"); t=t[4:] if part else t; t=cut(t,rng,mode="part" if part else None).strip()
        if len(t.split())<110: drop["short"]+=1; continue
        if not english(t): drop["not english"]+=1; continue
        k=name(t)
        if k in seen or k in mine: drop["seen"]+=1; continue
        mine.add(k); half="mine" if h("h3"+g)%2 else "sealed"; d=dom.replace(" ","").replace("-",""); i=cnt[dom]; cnt[dom]+=1; f=f"text/{half}/{src}_{d}_{i//600}"; os.makedirs(f,exist_ok=True); open(f"{f}/{i}.md","w").write(t+"\n"); M.append((half,src,d,i,str(h(g))[:12]))
    pickle.dump(M,open(f"meta/{src}.pkl","wb")); print(src,dict(cnt),dict(drop),collections.Counter(m[0] for m in M),flush=True)
