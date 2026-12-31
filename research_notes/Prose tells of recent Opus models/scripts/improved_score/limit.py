from common import *
import os; OUT=set(os.environ.get("LEAVE_OUT","").split())  # projects whose rules turned out to be no ban
B=lambda R:(R>0).astype(np.float32).tocsr()
J,W=pickle.load(open("cand.pkl","rb"))[1000]; W=np.round(W,1); k=np.abs(W)>=.1; J,W=J[k],W[k]; print(len(J),"entries,",(W>0).sum(),"towards AI; largest",W.max(),W.min()); pickle.dump(([V[j] for j in J],W),open("final_v2.pkl","wb"))
s=lambda A,m:np.asarray(B(A)[:,J]@W).ravel()
# ban projects and controls, each a list of texts
def named(c,keep):
    nm,m,A=M[c]; I=[i for i,a in enumerate(nm) if a in keep]; return A[I],m[I]
ban=set()
for f in("banb","banc"):
    for l in open(f"../wild/{f}.jsonl"):
        r=json.loads(l)
        if r["status"]=="ok" and r.get("since") and r["repo"] not in OUT and not any(k not in("none","other") for k in r["credits"]): ban|={d["name"] for d in r["docs"]}|({r["added"]["name"]} if r["added"] else set())
b=[named(c,ban) for c in("banb","banc")]; G["ban 2026"]=(sp.vstack([x[0] for x in b]).tocsr(),np.concatenate([x[1] for x in b])); G["wild-human"]=None; w=json.load(open("../wild/scored.json"))["human"]; G["wild-human"]=named("wild-human",{r[0]["name"] for r in w})
SH=HUM+["wild-human","ban 2026"]; AI=["repo opus 4.5","repo opus 4.6","repo opus 4.7","repo opus 4.8","repo opus 5","repo opus 5.5","PR opus 4.7","PR opus 4.8","PR opus 5","PR opus 5.5","essay-claude-opus-5.5","essay-gpt-6.2-sol","essay-gemini-3.8-flash","essay-gemini-4-argon"]
for lo,hi in((300,1e9),(200,300),(100,200)):
    print(f"\nwords {lo} to {hi:.0f}: n"," ".join(f"{g}:{cut(g,lo,hi)[0].shape[0]}" for g in SH+AI))
    for T in(10,12,15,18,20,25,30):
        print(f"  T {T}: human "+" ".join(f"{100*np.mean(s(*cut(g,lo,hi))>T):5.1f}" if cut(g,lo,hi)[0].shape[0] else "    -" for g in SH)+" | AI "+" ".join(f"{100*np.mean(s(*cut(g,lo,hi))>T):3.0f}" if cut(g,lo,hi)[0].shape[0]>9 else "  -" for g in AI))
A,m=G["human articles"]; g=np.array(["ccnews","gutenberg","medium","writingprompts","xsum","arxiv","reddit","hn","linkedin","se","amazon"])[np.array([int(x) for x in M["held"][0]])//400]; z=s(A,m)
print("articles by genre at 15 and 20, 300+:",{x:(int(((g==x)&(m>=300)).sum()),round(100*np.mean(z[(g==x)&(m>=300)]>15),1),round(100*np.mean(z[(g==x)&(m>=300)]>20),1)) for x in np.unique(g) if ((g==x)&(m>=300)).sum()>20})
