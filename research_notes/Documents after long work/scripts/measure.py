# measures of a list of Markdown files: share of unnamed links, noun pairs found in no post, findings of satz per 1,000 words
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,io,contextlib,re,json,subprocess,collections,enum,dataclasses; sys.path.insert(0,"vend")
with contextlib.redirect_stdout(io.StringIO()): import syn1 as W,syn3 as Y,syn6 as Z
low=lambda s:[(a,b.lower(),c,d,e,(h if h<len(s) else i)) for i,(a,b,c,d,e,h) in enumerate(s)]
def tree(path):
    S=[]
    for d in W.N.pipe(list(W.text(open(path,errors="replace").read())),batch_size=32):
        for s in d.sents:
            if 6<=len(s)<=60: S.append(low([(t.text,t.lemma_.lower(),t.pos_,t.tag_,t.dep_,t.head.i-s.start) for t in s]))
    return S
def links(S):
    l=[(nm,m) for s in S for kd,m,i,nm in Y.links(s)]; u=sum(1-m for nm,m in l); c=collections.Counter(nm for nm,m in l if not m); return (u+1)/(len(l)+2),len(l),c
def words(path): t=re.sub(r"(?ms)^ *(```|~~~).*?^ *\1","",open(path).read()); return len(re.findall(r"[A-Za-z][\w'’-]*",re.sub(r"`[^`\n]+`"," Foo ",t)))
class Rule(enum.StrEnum):
    UNEXPLAINED="unexplained-term"; PADDING="padding-noun"; COINED="coined-terms"
@dataclasses.dataclass(frozen=True,slots=True)
class Location:
    path:str; line:int; column:int
@dataclasses.dataclass(frozen=True,slots=True)
class Finding:
    "one entry of `satz lint --format json` (`Record` in crates/satz-cli/src/lint.rs); an unknown or missing key is an error"
    path:str; line:int; column:int; severity:str; rule:str; message:str; related:tuple[Location,...]=()
    similarity:float|None=None; method:str|None=None; shared_phrases:tuple[str,...]=(); model:str|None=None; values:dict[str,object]=dataclasses.field(default_factory=dict)
    @classmethod
    def read(cls,x): return cls(**{**x,"related":tuple(Location(**r) for r in x.get("related",()))})
def lint(path,module):
    r=subprocess.run([os.environ["SATZ"],"lint",os.path.abspath(path),"--enable",module,"--format","json"],capture_output=True,text=True,cwd=os.environ["EMPTY"])
    if r.returncode not in(0,1) or r.stderr: raise RuntimeError(r.stderr or f"satz exited with {r.returncode}")
    return [Finding.read(x) for x in json.loads(r.stdout)]
def one(path):
    S=tree(path); u,n,c=links(S); p,o=Z.comp(S); w=words(path); T=sum(f.rule in set(Rule) for f in lint(path,"std/terms")); return dict(path=path,words=w,sentences=len(S),unnamed=u,links=n,kinds=dict(c),pairs=p,pairlist=sorted(" ".join(x) for x in o),terms=1000*T/w)
W.init()
if __name__=="__main__":
    R=[one(p) for p in sys.argv[2:]]; json.dump(R,open(sys.argv[1],"w"),indent=1)
    for r in R: print(f"{r['path'][-34:]:36s} words {r['words']:5d} unnamed {r['unnamed']:.3f} of {r['links']:4d} pairs {r['pairs']:.1f} terms {r['terms']:.1f}")
