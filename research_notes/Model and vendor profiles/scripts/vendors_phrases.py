# phrases that belong to one vendor or to one generation: found on half of the scenarios and checked on the others
import os,re,collections,numpy as np,pandas as pd; from three import e,MM
from sklearn.feature_extraction.text import CountVectorizer
fp={f[:-3]:os.path.join(d,f) for d,_,fs in os.walk("text_si") for f in fs}
x=e[["model","scenario_id"]].copy(); x=x[x.index.isin(fp)]; x["lab"]=x.model.map(MM.lab); T=[open(fp[i],errors="replace").read().lower().replace("’","'") for i in x.index]
sc=sorted(x.scenario_id.unique()); A=x.scenario_id.isin(sc[::2]).to_numpy()
V=CountVectorizer(ngram_range=(1,3),min_df=25,binary=True,token_pattern=r"[a-z][a-z']*|[—;:]"); X=V.fit_transform(T).tocsc(); N=np.array(V.get_feature_names_out()); print(X.shape,len(sc),"scenarios")
def rates(mask): return np.asarray(X[np.flatnonzero(mask)].mean(axis=0)).ravel()
def find(name,IN,OUT,models):
    a,b=rates(IN&A),rates(OUT&A); c,d=rates(IN&~A),rates(OUT&~A); k=np.flatnonzero((a>=.04)&(a/(b+.005)>=3)); ok=[j for j in k if c[j]>=.03 and c[j]/(d[j]+.005)>=2.5]
    ok.sort(key=lambda j:-(c[j]/(d[j]+.005))); print(f"\n{name}: {len(k)} found, {len(ok)} hold on the other scenarios | "+"; ".join(f"{N[j]} {100*c[j]:.0f}/{100*d[j]:.0f}" for j in ok[:14]))
lab=x.lab.to_numpy(); mod=x.model.to_numpy()
for l in("Anthropic","OpenAI","Google","Alibaba","Meta","DeepSeek","Moonshot","xAI","Zhipu","Thinking Machines"): find(l,lab==l,lab!=l,None)
an=[m for m in MM.index if MM.lab[m]=="Anthropic"]; print("\nAnthropic models",an); old=np.isin(mod,["claude-haiku-4-5","claude-opus-4-8"]); new=(lab=="Anthropic")&~old; find("Claude 5 against Claude 4",new,old,None); find("Claude 4 against Claude 5",old,new,None)
# can the wording name the vendor? a linear model, tested on other scenarios
from sklearn.linear_model import LogisticRegression; from sklearn.feature_extraction.text import TfidfTransformer
big=[l for l,n in x.groupby("lab").model.nunique().items() if n>=3]; m=np.isin(lab,big); Z=TfidfTransformer(sublinear_tf=True).fit_transform(X.tocsr()); c=LogisticRegression(C=20,max_iter=200,class_weight="balanced").fit(Z[m&A],lab[m&A]); p=c.predict(Z[m&~A]); y=lab[m&~A]
print("\nvendor named rightly on other scenarios:",f"{100*(p==y).mean():.0f}% (largest vendor {100*pd.Series(y).value_counts(normalize=True).iloc[0]:.0f}%), mean per vendor {100*np.mean([(p[y==l]==l).mean() for l in big]):.0f}% of 1/{len(big)}",{l:f"{100*(p[y==l]==l).mean():.0f}%" for l in big})
