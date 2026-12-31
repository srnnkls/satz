import warnings; warnings.filterwarnings("ignore")
import pickle,re,json,collections,numpy as np,scipy.sparse as sp,pandas as pd
from sklearn.linear_model import LogisticRegression
V,X,n,nai,M=pickle.load(open("feat.pkl","rb")); V=np.array(V); rows=pd.read_pickle("rows.pkl"); nh=X.shape[0]-nai
hg=rows.drop_duplicates("hid").sort_values("hid").dataset_id.values; genre=np.r_[rows.dataset_id.values,hg]; fam=np.r_[rows.fam.values,np.repeat("human",nh)]; model=np.r_[rows.model.values,np.repeat("human",nh)]; y=np.r_[np.ones(nai),np.zeros(nh)]
rate=lambda C,m:(sp.diags(1000/np.maximum(m,1))@C).tocsr()
# dev groups: repository documents by credit, one per repository and credit
G={}; rep=collections.defaultdict(list)
for c in("c-noai","c-estab","c-estab2","c-pool"):
    ix={a:i for i,a in enumerate(M[c][0])}
    for l in open(f"../wild/{c}.jsonl"):
        r=json.loads(l)
        if r["status"]!="ok": continue
        seen=set()
        for d in sorted(r["docs"],key=lambda d:d["period"]):
            if d["name"] not in ix or M[c][1][ix[d["name"]]]<300: continue
            k=d["credit"]; k="human repo docs to 2024" if k=="none" and d["period"] in("-2014","2015-18","2019-22","2022-24") else re.sub("claude:","repo ",k) if k.startswith("claude") else "repo "+k if k in("codex","copilot","gemini","cursor") else None
            if k and re.match("repo (fable|sonnet)",k): k=k.rsplit(" ",1)[0]
            if k and (k,d["period"]) not in seen: seen.add((k,d["period"])); rep[k].append((c,ix[d["name"]]))
def stack(L): cs=sorted({c for c,_ in L}); return sp.vstack([M[c][2][[i for d,i in L if d==c]] for c in cs]).tocsr(),np.concatenate([M[c][1][[i for d,i in L if d==c]] for c in cs])
for k,L in rep.items():
    if len(L)>=15: G[k]=stack(L)
for g,k in(("docs-human","human design docs"),("pr-human","human PRs"),("held","human articles"),("pr-opus4.6","PR opus 4.6"),("pr-opus4.7","PR opus 4.7"),("pr-opus4.8","PR opus 4.8"),("pr-opus5","PR opus 5"),("pr-opus5.5","PR opus 5.5"),("pr-opus5.6","PR opus 5.6"),*((g,g) for g in M if g.startswith("essay"))): G[k]=(M[g][2],M[g][1])
sets=[json.loads(l) for f in("banb","banc") for l in open(f"../wild/{f}.jsonl")]
HUM=["human design docs","human repo docs to 2024","human PRs","human articles"]
def cut(g,lo,hi=1e9): A,m=G[g]; k=(m>=lo)&(m<hi); return A[k],m[k]
SHOW=["repo opus 4.5","repo opus 4.6","repo opus 4.7","repo opus 4.8","repo opus 5","repo opus 5.5","repo opus 5.6","repo fable","repo sonnet","repo codex","repo copilot","PR opus 5","PR opus 5.5","essay-claude-opus-5.5","essay-gpt-6.2-sol","essay-gemini-3.8-flash","essay-gemini-4-argon","essay-gemini-4-neon","essay-deepseek-v4.1-flash-1017","essay-grok-4.7","essay-mistral-large-4","essay-qwen4-max"]
def report(score,name,lo=300,hi=1e9,target=.01):
    """limit at which the human groups are reported at `target` on average; then what is caught"""
    s={g:score(*cut(g,lo,hi)) for g in HUM+SHOW if g in G}; HU=[g for g in HUM if len(s[g])]; ts=np.unique(np.concatenate([s[g] for g in HU])); f=np.mean([[np.mean(s[g]>t) for t in ts[::5]] for g in HU],0); T=ts[::5][np.argmax(f<=target)]
    r=[f"{name:26s} T {T:7.1f} | FP "+" ".join(f"{100*np.mean(s[g]>T):4.1f}" for g in HUM)," | "+" ".join(f"{100*np.mean(s[g]>T):3.0f}" if g in s and len(s[g]) else "  -" for g in SHOW)]; print("".join(r),flush=True); return T,s
def header(): print(" "*39+"FP design repo PR articles | "+" ".join(re.sub("essay-(claude-)?","e:",g).replace("repo ","r:")[:11] for g in SHOW))
