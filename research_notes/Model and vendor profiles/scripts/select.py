# rules per profile: reported in at least 10% of the version's documents and at odds of 3 or more to human ones on half of the repositories, and in 8% at odds of 2.5 on the other half
import pickle,json,hashlib,collections,sys
M=json.load(open("meta.json")); h=lambda k:int(hashlib.sha1(M[k]["repo"].encode()).hexdigest(),16)%2==0; P={g:(w,L) for g,w,L in pickle.load(open("shares.pkl","rb"))}
V={"claude-5":["claude-opus-5","claude-fable-5","claude-sonnet-5","claude-fable-5.1"],"claude-5.5":["claude-opus-5.5","claude-opus-5.6","claude-sonnet-5.5","claude-sonnet-5.6","claude-haiku-5.5","claude-fable-5.2"],"gemini":["gemini"],"codex":["codex"],"human":["human"]}
F={v:{s:[(g,f) for g in G for f in P[g][0] if h(f"{g}/{f[:-3]}")==(s=="dev")] for s in("dev","test")} for v,G in V.items()}
R=sorted({r for _,L in P.values() for r,_ in L}); sh=lambda v,s,r:sum((r,f) in P[g][1] for g,f in F[v][s])/len(F[v][s]); od=lambda a,b:(a+.005)/(1-a+.005)/((b+.005)/(1-b+.005))
print({v:{s:len(x) for s,x in d.items()} for v,d in F.items()}); K={}
for r in R:
    o=[]; 
    for v in("claude-5","claude-5.5","gemini","codex"):
        a,b,c,d=sh(v,"dev",r),sh("human","dev",r),sh(v,"test",r),sh("human","test",r); i=a>=.1 and od(a,b)>=3; t=i and c>=.08 and od(c,d)>=2.5; K.setdefault(v,[]).extend([r] if t else []); o.append(f"{100*a:3.0f}/{100*c:3.0f}{'*' if t else '?' if i else ' '}")
    if "*" in " ".join(o) or "?" in " ".join(o): print(f"{r:22s} human {100*sh('human','dev',r):3.0f}/{100*sh('human','test',r):3.0f} | "+" | ".join(o))
json.dump(K,open("select.json","w"))
