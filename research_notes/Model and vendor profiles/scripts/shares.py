# share of documents each rule reports, by credited version, limits as shipped
import json,subprocess,os,sys,collections,pickle,hashlib
from concurrent.futures import ThreadPoolExecutor
S=os.environ["WORK"]+"/"; B=os.environ["SATZ"]; C=S+"vend/cfg"; os.makedirs(C,exist_ok=True); open(C+"/satz.toml","w").write('[lint]\nenable = ["std/clarity","std/grammar","std/document","std/prose","std/cohesion","std/ai-text","std/typeset","std/vendor"]\ndisable = ["duplicate-heading","duplicate-content","similar-content","semantic-content","outdated-reference"]\n')
D=S+"vend/docs/"; 
def run(g):
    L=json.loads(subprocess.run([B,"lint","--format","json",D+g],cwd=C,capture_output=True,text=True).stdout or "[]"); w={os.path.basename(x["f"]["address"]):x["w"] for x in json.loads(subprocess.run([B,"query","--json","--path",D+g,"(file :prosewords (>= 300) @w) @f"],capture_output=True,text=True).stdout)}
    return g,w,{(x["rule"],os.path.basename(x["path"])) for x in L}
with ThreadPoolExecutor(4) as e: R=list(e.map(run,sorted(os.listdir(D))))
pickle.dump(R,open(S+"vend/shares.pkl","wb")); print({g:len(w) for g,w,_ in R})
