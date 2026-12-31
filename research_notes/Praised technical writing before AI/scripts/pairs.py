# the candidates on 33 human/Opus documents written to the same brief
import cand,cand2,pandas as pd,numpy as np
S=cand.S+"more/pairs/"
def one(g): 
    a=cand.q(S+g,{**cand.C,**cand2.A}); b=cand.q(S+g,{**cand.P,**cand2.B}); d=pd.DataFrame({k:{**a[k],**b.get(k,{})} for k in a}).T; return d
H,O=one("human"),one("opus"); ids=H.index.intersection(O.index); H,O=H.loc[ids],O.loc[ids]
sh=lambda a,b:(lambda d:100*d[a].sum()/max(d[b].sum(),1))
F={"sections opening bare %":sh("sec-bare","h"),"… on a list":sh("sec-list","h"),"split headings %":sh("split-h","h"),"headings >7 words %":sh("long-h","h"),"code right after code %":sh("code-code","code"),"examples per 1k":lambda d:1000*d.eg.sum()/d.w.sum(),"you per 1k":lambda d:1000*d.you.sum()/d.w.sum(),"condition %":sh("cond","s"),"absolute %":sh("abs","s"),"absolute twice %":sh("absx","s"),"semicolon %":sh("semi","s"),"3+ code spans %":sh("code3","s"),"7+ spans para %":sh("codepara","para"),"5+ spans para %":sh("codepara5","para"),"two hyphen words %":sh("hyphs","s"),"late condition %":sh("late","imp"),"no example, 800+ (docs %)":lambda d:100*((d.eg2==0)&(d.w>=800)).sum()/max((d.w>=800).sum(),1),"paras >100 %":sh("long","para")}
print(len(ids),"pairs; words",H.w.sum(),O.w.sum()); print(pd.DataFrame({n:{"human":f(H),"opus":f(O)} for n,f in F.items()}).T.round(1).to_string())
