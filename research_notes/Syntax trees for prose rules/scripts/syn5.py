# the same number with the small UD parser, on part of the documents; and with the halves kept apart
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,io,contextlib,pickle,random,collections,numpy as np; sys.path.insert(0,"vend"); from multiprocessing import Pool; from sklearn.metrics import roc_auc_score
with contextlib.redirect_stdout(io.StringIO()): import syn3 as Y, onx as X
def parse(S,bs=16):
    out=[]
    for b in range(0,len(S),bs):
        B=S[b:b+bs]; E=[X.T.encode([w[0] for w in s],is_pretokenized=True) for s in B]; l=max(len(e.ids) for e in E); W=max(map(len,B)); ids=np.zeros((len(B),l),np.int64); am=ids.copy(); ws=np.zeros((len(B),W),np.int64); wm=np.zeros((len(B),W),bool)
        for i,e in enumerate(E):
            ids[i,:len(e.ids)]=e.ids; am[i,:len(e.ids)]=1; seen=set()
            for j,w in enumerate(e.word_ids):
                if w is not None and w not in seen: seen.add(w); ws[i,w]=j
            wm[i,:len(B[i])]=True
        ty={i.name:i.type for i in X.P.get_inputs()}; o=X.P.run(None,{"input_ids":ids,"attention_mask":am,"word_starts":ws,"word_mask":wm if "bool" in ty["word_mask"] else wm.astype(np.int64)}); H=np.zeros((len(B),W),np.int64)
        for i,s in enumerate(B): H[i,:len(s)]=o[1][i,:len(s),:len(s)+1].argmax(-1)
        r=X.Rl.run(None,{"relation_dependent":o[2],"relation_heads":o[3],"selected_heads":H})[0].argmax(-1); u=o[0].argmax(-1)
        for i,s in enumerate(B): out.append([(w[0].lower(),X.mf["upos"][u[i,j]],X.mf["relations"][r[i,j]],H[i,j]-1) for j,w in enumerate(s)])
    return out
def links(s):
    k=collections.defaultdict(list); [k[t[3]].append(j) for j,t in enumerate(s) if t[3]>=0]; u=n=0; un=nn=0
    for i,t in enumerate(s):
        r=t[2]; c=[s[j] for j in k[i]]; m=None; N=False
        if r.split(":")[0] in("nmod","obl") and r not in("nmod:poss","obl:tmod","obl:npmod","obl:unmarked","nmod:unmarked","nmod:desc"): m=any(x[2]=="case" for x in c); N=r[0]=="n"
        elif r=="compound" and t[1] in("NOUN","PROPN") or r=="nmod:poss" and t[1] in("NOUN","PROPN") or r=="appos": m=False; N=True
        elif r.startswith("acl"): m=any(x[2]=="mark" or x[0] in Y.REL for x in c) or any(s[j][0] in Y.REL for j in range(min([i]+k[i]),i)); N=True
        elif r.startswith(("advcl","xcomp","ccomp")) and t[1] in("VERB","AUX"): m=any(x[2]=="mark" or x[0] in Y.REL|{"what","how"} for x in c)
        elif r in("conj","parataxis") and t[1]=="VERB" and t[3]>=0 and s[t[3]][1]=="VERB": m=any(x[2]=="cc" for x in c)
        if m is not None: n+=1; u+=not m; nn+=N; un+=N and not m
    return u,n,un,nn
def one(S): r=np.array([links(s) for s in parse(S)]).sum(0); return (r[0]+1)/(r[1]+2),(r[2]+1)/(r[3]+2)
if __name__=="__main__":
    random.seed(2); B=collections.defaultdict(list); [B[a[0]].append((i,S)) for i,(a,S) in enumerate(Y.O)]; J=[(q,i,S[:30]) for q in Y.G for i,S in random.sample(B[q],min(58,len(B[q])))]
    with Pool(4) as p: R=np.array(p.map(one,[j[2] for j in J],chunksize=4))
    q=np.array([j[0] for j in J]); sp=Y.idx("all")[[j[1] for j in J]]
    for n,v in(("small parser, all",R[:,0]),("small parser, nouns",R[:,1]),("spaCy, same documents",sp)): print(f"{n:24s}"," ".join(f"{g} {v[q==g].mean():.3f}" for g in Y.G),"| AUC against proposals"," ".join(f"{g} {roc_auc_score(np.r_[np.zeros((q=='proposal').sum()),np.ones((q==g).sum())],np.r_[v[q=='proposal'],v[q==g]]):.2f}" for g in Y.G if g!="proposal"))
    print("correlation of the two parsers over documents",round(np.corrcoef(R[:,0],sp)[0,1],2))
    def ixn(f): return np.array([(sum(c[k,0] for k in f)+1)/(sum(c[k,0]+c[k,1] for k in f)+2) for c,n in Y.R])
    noap=["prep","to after noun","relative clause","compound","possessive","participle","to after verb","adverbial clause","clause as object","joined clause"]; v=ixn(noap); h=np.array([a[2] for a,S in Y.O])
    for s in(True,False): print("without apposition, half",s," ".join(f"{g} {v[(Y.g==g)&(h==s)].mean():.3f}" for g in Y.G),"| AUC against proposals"," ".join(f"{g} {roc_auc_score(np.r_[np.zeros(((Y.g=='proposal')&(h==s)).sum()),np.ones(((Y.g==g)&(h==s)).sum())],np.r_[v[(Y.g=='proposal')&(h==s)],v[(Y.g==g)&(h==s)]]):.2f}" for g in Y.G if g!="proposal"))
