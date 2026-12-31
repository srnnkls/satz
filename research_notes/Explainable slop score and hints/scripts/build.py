# all human judgements as pairs: text a is the worse one with weight y in (0,1], both texts on disk for satz
import pandas as pd,json,gzip,ast,re,os,hashlib,glob,shutil
M=os.environ["WORK"]+"/m/"; T=M+"text/"; shutil.rmtree(T,ignore_errors=True); os.makedirs(T); P=[]; seen={}
def put(t):
    t=str(t).replace("\r\n","\n").strip()+"\n"; k=hashlib.sha1(t.encode()).hexdigest()[:16]
    if k not in seen: seen[k]=len(t.split()); d=T+k[0]; os.makedirs(d,exist_ok=True); open(f"{d}/{k}.md","w").write(t)
    return k
def pair(s,g,worse,better,w=1.,**x):
    a,b=len(str(worse).split()),len(str(better).split())
    if min(a,b)<80 or max(a,b)>4000 or str(worse).strip()==str(better).strip(): return
    P.append(dict(set=s,group=str(g),a=put(worse),b=put(better),w=w,na=a,nb=b,**x))
# SlopBench: mean of five readers, for slop, need of revision and quality
h=pd.read_parquet(M+"sb/data/human_preferences/test.parquet"); sg=lambda v:1 if v.startswith("left") else -1 if v.startswith("right") else 0
for pid,x in h.groupby("pair_id"):
    r=x.iloc[0]; can=sorted([(r.left_id,r.text_left),(r.right_id,r.text_right)]); L=can[0][0]
    f=lambda c:sum(sg(v)*(1 if l==L else -1) for v,l in zip(x[c],x.left_id))/len(x)
    s,n,q=f("slop"),f("needs_revision"),-f("quality"); o={"slop":s,"rev":n,"qual":q,"cmp":r.comparison}; t=s+n+q
    if t==0: continue
    a,b=(can[0][1],can[1][1]) if t>0 else (can[1][1],can[0][1]); k=1 if t>0 else -1; pair("slopbench",r.task_id,a,b,abs(t)/3,slop=k*s,rev=k*n,qual=k*q,cmp=r.comparison)
# LAMP: drafts before and after an expert's edit
for i,x in enumerate(json.load(open(M+"../r_slop/gh/ce/Writing_Alignment/LAMP/LAMP-train-val-test.json"))): pair("lamp",x["instruction"][:200],x["preedit"],x["postedit"])
# HelpSteer3: human edits whose summary speaks of the writing, good against bad edits, and preferences whose reasons do
W=r"verbos|wordy|repetit|redundan|too long|rambl|fluff|padd|unnecessar|concise|succinct|readab|easier to|hard to (?:read|follow|understand)|convolut|flow|streamlin|simplif|generic|vague|robotic|unnatural|clich"; F=r"incorrect|inaccura|factual|wrong|error|false|mistake|outdated"
rd=lambda p:[json.loads(l) for l in gzip.open(M+"hs3/"+p+".jsonl.gz")]; en=lambda x:x["domain"] in("general","stem") and x["language"]=="english"; nocode=lambda *t:not any("```" in str(z) for z in t)
for x in rd("edit/train")+rd("edit/validation"):
    if en(x) and re.search(W,str(x["change_summary"]).lower()) and nocode(x["original_response"]): pair("hs3-edit",hashlib.sha1(str(x["context"]).encode()).hexdigest(),x["original_response"],x["edited_response"],facts=bool(re.search(F,str(x["change_summary"]).lower())))
for x in rd("preference/train")+rd("preference/validation"):
    if not en(x) or not nocode(x["response1"],x["response2"]) or not int(x["overall_preference"]): continue
    v=x["individual_preference"]; v=ast.literal_eval(v) if isinstance(v,str) else v; r=" ".join(i["reasoning"] or "" for i in v).lower(); p=int(x["overall_preference"]); a,b=(x["response1"],x["response2"]) if p>0 else (x["response2"],x["response1"])
    pair("hs3-pref",hashlib.sha1(str(x["context"]).encode()).hexdigest(),a,b,min(1,abs(p)/2),writing=bool(re.search(W,r)),facts=bool(re.search(F,r)))
# Arena: people's choices between recent models, English, no code
for f in glob.glob(M+"arena/*.parquet"):
    d=pd.read_parquet(f); d=d[(d.language=="en")&(~d.is_code.astype(bool) if d.is_code.dtype!=object else d.is_code.astype(str)=="False")&d.winner.isin(["model_a","model_b"])]
    for r in d.itertuples():
        A,B=[["".join(c["text"] or "" for c in m["content"] if c["type"]=="text") for m in z if m["role"]=="assistant"] for z in(r.conversation_a,r.conversation_b)]
        if len(A)!=1 or len(B)!=1 or not nocode(A[0],B[0]): continue
        a,b,ma,mb=(B[0],A[0],r.model_b,r.model_a) if r.winner=="model_a" else (A[0],B[0],r.model_a,r.model_b); pair("arena",r.id,a,b,ma=ma,mb=mb)
D=pd.DataFrame(P); D.to_pickle(M+"pairs.pkl"); D["close"]=(D.na/D.nb).between(.8,1.25); print(D.groupby("set").agg(n=("a","size"),close=("close","sum"),worse_words=("na","median"),better_words=("nb","median"))); print(len(seen),"texts")
