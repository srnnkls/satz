import re; s=open("vendors.py").read(); a=s[:s.index("rd=lambda g")]
a=a.replace('GEN=["ccnews","gutenberg","medium","writingprompts","xsum","arxiv"]; PER=450','GEN=["ccnews","gutenberg","medium","writingprompts","xsum","arxiv","reddit","hn","linkedin","se","amazon"]; PER=350').replace("sample(600,random_state=2)","sample(min(400,sum(hh.dataset_id==g)),random_state=2)").replace("for m in OLD: sel","for m in []: sel")
exec(a); ess={m:[nq(z) for z in E[E.model==m].text if len(z.split())>=100] for m in EM}
pickle.dump((P[["v","split","g","m","d","t"]],ht,held,ess),open("vdata.pkl","wb")); print(P.groupby(["split","v"]).size().to_dict(),"human limit set",len(held)); print(P[P.split=="train"].groupby(["v","g"]).size().unstack().to_string())
