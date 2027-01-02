# satz's AI score for every Markdown document (the part up to the comment), one value per case
import pickle,re,json,subprocess,os,sys,shutil
C=[c for c in pickle.load(open("cases.pkl","rb")) if re.search(r"(?i)\.(md|mdx|markdown)$",c["path"])]; S=pickle.load(open("score.pkl","rb")) if os.path.exists("score.pkl") else {}
T=[c for c in C if c["id"] not in S and sum(1 for l in c["doc"] for w in l.split())>=150]; shutil.rmtree("sd",ignore_errors=True); os.makedirs("sd")
open("score.toml","w").write("[lint.config.ai-wording]\nmax = -1000\nmin-words = 120\n")
for c in T: open(f"sd/{c['id']}.md","w").write("\n".join(c["doc"])+"\n")
from concurrent.futures import ThreadPoolExecutor
def run(fs):
    p=subprocess.run([os.environ["SATZ"],"lint",*fs,"--config","score.toml","--enable","ai-wording","--disable","duplicate-content,duplicate-heading","--format","json"],capture_output=True,text=True)
    if p.stderr.strip(): print(p.stderr[:300])
    return [x for x in json.loads(p.stdout) if x["rule"]=="ai-wording"]
fs=[f"sd/{c['id']}.md" for c in T]
with ThreadPoolExecutor(3) as e:
    for r in e.map(run,[fs[i:i+200] for i in range(0,len(fs),200)]):
        for x in r: S[int(re.search(r"(\d+)\.md$",x["path"]).group(1))]=float(re.search(r"scores (-?[\d.]+)",x["message"]).group(1))
for c in T: S.setdefault(c["id"],None)
pickle.dump(S,open("score.pkl","wb")); shutil.rmtree("sd"); v=[s for s in S.values() if s is not None]; print(len(T),"new,",len(v),"scored; above 40:",sum(s>40 for s in v),"above 20:",sum(s>20 for s in v))
