# the 15 MB parser on gold treebanks, one thread: accuracy by greedy heads, and speed
import os,sys,json,time,numpy as np,onnxruntime as ort; from tokenizers import Tokenizer
M="sift/package/model/"; mf=json.load(open(M+"manifest.json")); so=ort.SessionOptions(); so.intra_op_num_threads=1; so.inter_op_num_threads=1
P=ort.InferenceSession(M+"parser.onnx",so,providers=["CPUExecutionProvider"]); Rl=ort.InferenceSession(M+"relations.onnx",so,providers=["CPUExecutionProvider"]); T=Tokenizer.from_file(M+"tokenizer/tokenizer.json"); T.no_padding(); T.no_truncation()
print([(i.name,i.shape) for i in P.get_inputs()],[o.name for o in P.get_outputs()])
def read(f):
    S=[];c=[]
    for l in open(f):
        l=l.rstrip("\n")
        if not l:
            if c: S.append(c)
            c=[]
        elif l[0]!="#":
            a=l.split("\t")
            if a[0].isdigit(): c.append((a[1],a[3],int(a[6]),a[7]))
    return S
def run(S,bs=16):
    S=sorted(S,key=len); ok=[0]*4; t0=time.perf_counter()
    for b in range(0,len(S),bs):
        B=S[b:b+bs]; E=[T.encode([w[0] for w in s],is_pretokenized=True) for s in B]; L=max(len(e.ids) for e in E); W=max(map(len,B)); ids=np.zeros((len(B),L),np.int64); am=ids.copy(); ws=np.zeros((len(B),W),np.int64); wm=np.zeros((len(B),W),bool)
        for i,e in enumerate(E):
            ids[i,:len(e.ids)]=e.ids; am[i,:len(e.ids)]=1; seen=set()
            for j,w in enumerate(e.word_ids):
                if w is not None and w not in seen: seen.add(w); ws[i,w]=j
            wm[i,:len(B[i])]=True
        ty={i.name:i.type for i in P.get_inputs()}; wm2=wm if "bool" in ty["word_mask"] else wm.astype(np.int64); o=P.run(None,{"input_ids":ids,"attention_mask":am,"word_starts":ws,"word_mask":wm2}); H=np.zeros((len(B),W),np.int64)
        for i,s in enumerate(B): H[i,:len(s)]=o[1][i,:len(s),:len(s)+1].argmax(-1)
        r=Rl.run(None,{"relation_dependent":o[2],"relation_heads":o[3],"selected_heads":H})[0].argmax(-1); u=o[0].argmax(-1)
        for i,s in enumerate(B):
            for j,w in enumerate(s):
                if w[1]=="PUNCT": continue
                h=H[i,j]==w[2]; ok[0]+=1; ok[1]+=mf["upos"][u[i,j]]==w[1]; ok[2]+=h; ok[3]+=h and mf["relations"][r[i,j]].split(":")[0]==w[3].split(":")[0]
    d=time.perf_counter()-t0; n=sum(map(len,S)); return f"tags {100*ok[1]/ok[0]:.1f} UAS {100*ok[2]/ok[0]:.1f} LAS {100*ok[3]/ok[0]:.1f} | {n/d:.0f} tokens/s, {1e6*d/n:.0f} µs per token"
for t in("ewt","gum"): print(t,run(read(f"sift/{t}.conllu")))
