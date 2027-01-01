import pickle,collections,pandas as pd
R=pickle.load(open("shares.pkl","rb")); P={g:(w,L) for g,w,L in R}
COL={"human":["human"],"C4.5-7":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-sonnet-4.5","claude-sonnet-4.6","claude-haiku-4.5"],"o4.8":["claude-opus-4.8"],"o5":["claude-opus-5"],"f5":["claude-fable-5"],"s5":["claude-sonnet-5"],"f5.1":["claude-fable-5.1"],"f5.2":["claude-fable-5.2"],"o5.5":["claude-opus-5.5"],"o5.6":["claude-opus-5.6"],"s5.5":["claude-sonnet-5.5","claude-sonnet-5.6","claude-haiku-5.5"],"gemini":["gemini"],"codex":["codex"]}
rules=sorted({r for _,_,L in R for r,_ in L}); T=pd.DataFrame({c:{r:100*sum((r,f) in P[g][1] for g in G for f in P[g][0])/sum(len(P[g][0]) for g in G) for r in rules} for c,G in COL.items()}); T.loc["n"]=[sum(len(P[g][0]) for g in G) for G in COL.values()]
pd.set_option("display.width",220); pd.set_option("display.max_rows",200); print(T.round(0).astype(int).to_string())
