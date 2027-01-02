# How many findings of each rule are left in versions B and C, compared with A
import json,subprocess,collections,sys,os
B=os.path.dirname(os.path.abspath(__file__)); K="t01 t02 t03 t04 t05 t06 t08 t09 t10".split()
def rules(f):
    p=subprocess.run([os.environ["SATZ"],"lint",f,"--enable","std/profile/claude-5.5","--enable","std/terms","--format","json"],capture_output=True,text=True,cwd=os.environ["EMPTY"])
    if p.returncode>1: sys.exit(p.stderr)
    return collections.Counter(x["rule"] for x in json.loads(p.stdout))
T={v:collections.Counter() for v in "ABCF"}; n=0
for k in K:
    if not all(os.path.exists(f"{B}/keep/{k}.{v}.md") for v in "ABCF"): continue
    n+=1
    for v in "ABCF": T[v]+=rules(f"{B}/keep/{k}.{v}.md")
print(n,"tasks"); print(f"{'rule':28}"+"".join(f"{v:>5}" for v in "ABCF"))
for r,c in T["A"].most_common(): print(f"{r:28}"+"".join(f"{T[v][r]:5}" for v in "ABCF"))
print("new in C:",{r:c for r,c in T["C"].items() if r not in T["A"]}," total",{v:sum(T[v].values()) for v in "ABCF"})
