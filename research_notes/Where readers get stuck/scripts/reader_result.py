# does the reader model pick the sentence a person asked about? Other comments show how often it picks the last sentence anyway
import json,glob,numpy as np,collections
key=json.load(open("readkey.json")); import sys; A={}
for f in glob.glob(sys.argv[1] if len(sys.argv)>1 else "rd/out?.json"): A.update(json.load(open(f)))
def perm(a,b,n=20000):
    r=np.random.default_rng(1); z=np.r_[a,b]; d=np.mean(a)-np.mean(b); return np.mean([ (lambda p: np.mean(p[:len(a)])-np.mean(p[len(a):]))(r.permutation(z))>=d for _ in range(n)])
H=collections.defaultdict(lambda: collections.defaultdict(list)); W=[]
for n,k in key.items():
    if n not in A: continue
    p=[int(x[0]) for x in A[n]][:3]; g="other" if k["kind"]=="other" else "stuck"
    for q in {g,k["kind"]}:
        H[q]["three"].append(any(t in p for t in k["target"])); H[q]["first"].append(p[0] in k["target"]); H[q]["chance"].append(1-np.prod([1-3/k["n"]]*len(k["target"])))
    if g=="stuck" and k["phrase"]:
        for s,w in A[n]:
            if int(s) in k["target"]: W.append((k["phrase"],w))
for q,h in H.items(): print(f"{q:6} {len(h['three']):3d} documents: sentence among its three {100*np.mean(h['three']):.0f}%, its first choice {100*np.mean(h['first']):.0f}%, by chance {100*np.mean(h['chance']):.0f}%")
print("one-sided p, stuck above other:",perm(H["stuck"]["three"],H["other"]["three"])); print(W)
