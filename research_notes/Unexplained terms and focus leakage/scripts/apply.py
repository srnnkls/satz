# all "the ... X Y" in the documents of each group, as the model sees them
import os; os.environ["OMP_NUM_THREADS"]="1"
import pickle,sys,re,hashlib,json; sys.argv=["x"]; sys.path.insert(0,"vend"); import keep as K
from multiprocessing import Pool
G={"human":["human"],"C4":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.6"],"C5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"C5.5":["claude-opus-5.5","claude-opus-5.6","claude-fable-5.2","claude-sonnet-5.5"],"gemini":["gemini"],"codex":["codex"]}
MT=json.load(open("vend/meta.json")); hf=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)%2==0
FE=re.compile(r"(?ms)^ *(```|~~~).*?^ *\1|^\s*\|.*?$|^---\n.*?^---$|^#+ .*?$"); import importlib.util
sp=importlib.util.spec_from_file_location("h3","vend/h4.py"); h4=importlib.util.module_from_spec(sp); sp.loader.exec_module(h4)
def one(a):
    g,f,s=a; t=FE.sub("\n\n",open(f,errors="replace").read()); w=len(t.split()); O=[]
    for para in re.split(r"\n\s*\n|\n(?=\s*[-*+] |\s*\d+\. )",t):
        T=h4.tok(para); seen=[]
        for i,x,y,c in K.pairs(T): O.append((x,y,c," ".join(T[max(0,i-12):i+10])))
    low=t.lower(); return g,f,s,w,O
if __name__=="__main__":
    J=[(g,"vend/docs/"+d+"/"+f,hf(MT[d+"/"+f[:-3]]["repo"])) for g,v in G.items() for d in v for f in os.listdir("vend/docs/"+d) if d+"/"+f[:-3] in MT]
    for p in sorted(os.listdir("praise/md")): J+=[("praised",os.path.join(r,f),hf(p)) for r,_,F in os.walk("praise/md/"+p) for f in F if f.endswith(".md")]
    with Pool(2) as p: R=p.map(one,J,chunksize=40)
    pickle.dump(R,open("vend/apply.pkl","wb")); import collections
    c=collections.Counter(); w=collections.Counter()
    for g,f,s,n,O in R: c[g]+=len(O); w[g]+=n
    print({g:(c[g],round(1000*c[g]/w[g],1)) for g in c})
