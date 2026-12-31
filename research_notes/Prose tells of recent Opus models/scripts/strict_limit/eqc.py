import subprocess,re,pickle,numpy as np,os
R,A=pickle.load(open("sealed.pkl","rb")); s=dict(((r[0]+"_"+r[1],r[2]),float(x)) for r,x in zip(R,np.load("sealed_scores.npy"))); got={}
for d in os.listdir("eqc/d"):
    o=subprocess.run([os.path.abspath("../target/release/satz"),"lint","--enable","std/ai-text","--disable","duplicate-heading,duplicate-content,similar-content,semantic-content,outdated-reference",f"d/{d}/"],cwd="eqc",capture_output=True,text=True)
    for m in re.finditer(r"d/([^/\s]+)/(\d+)\.md:.*?the wording scores (-?[\d.]+)",o.stdout): got[(m[1].rsplit("_",1)[0],m[2])]=float(m[3])
    if o.stderr: print(o.stderr[:200])
D=[(k,v,s.get(k)) for k,v in got.items()]; miss=[k for k,v,p in D if p is None]; bad=[(k,v,p) for k,v,p in D if p is not None and abs(v-p)>.051]; print("scored by satz",len(got),"not in python",len(miss),"differ",len(bad),bad[:5])
