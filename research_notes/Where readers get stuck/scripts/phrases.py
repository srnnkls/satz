# every noun phrase of the documents in which a reader asked about a phrase: which ones did they ask about?
import warnings; warnings.filterwarnings("ignore")
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys,re,pickle,collections,math
from multiprocessing import Pool
from units import plain,clean
def init():
    global N,Z,PP,MM,UU; import spacy; from wordfreq import zipf_frequency as Z_; N=spacy.load("en_core_web_sm",disable=["ner"]); Z=Z_
    _,h,PP,MM,UU,*_=pickle.load(open(os.environ["PAIRS"],"rb"))
norm=lambda s: re.sub(r"[^a-z0-9$/]+"," ",s.lower()).strip()
sg=lambda w: w[:-1] if w.endswith("s") and not w.endswith("ss") and len(w)>3 else w
def one(c):
    ph=[sg(w) for w in norm(c["phrase"]).split()]; U=[u for u in c["U"]]; out=[]
    for u,d in zip(U,N.pipe([plain(u["text"]) for u in U])):
        if not u["new"]: continue
        before=norm(" ".join(c["doc"][:u["line"]-1]+[c["doc"][u["line"]-1][:max(0,u["col"]-1)]])); raw=u["text"]; here=norm(plain(raw)); 
        bold=norm(" ".join(re.findall(r"[*_]{1,2}([^*_]{2,60})[*_]{1,2}|[\"“]([^\"”]{2,60})[\"”]",raw) and [a or b for a,b in re.findall(r"[*_]{1,2}([^*_]{2,60})[*_]{1,2}|[\"“]([^\"”]{2,60})[\"”]",raw)])); links=norm(" ".join(re.findall(r"\[([^\]]+)\]\(",raw)))
        for ch in d.noun_chunks:
            w=[t for t in ch if t.pos_ not in("DET","PRON","NUM","PUNCT","SYM","PART","CCONJ") and t.text!="Foo" and re.search("[A-Za-z]",t.text)]
            if not w or ch.root not in w or ch.root.pos_=="PRON": continue
            t=norm(" ".join(x.text for x in w)); 
            if not t: continue
            ws=t.split(); head=ws[-1]; pairs=list(zip(ws,ws[1:])); cnt=lambda a,b: max(PP.get((a,b),0),PP.get((a,sg(b)),0),PP.get((a,b+"s"),0))
            pc=min([cnt(a,b) for a,b in pairs] or [-1]); det=next((x.lower_ for x in ch if x.pos_ in("DET","PRON")),""); after=plain(raw)[ch.end_char:ch.end_char+40] if len(plain(raw))>=ch.end_char else ""
            seen=" "+t[:-1 if t.endswith("s") else None]; hs=" "+sg(head); z=[Z(x,"en") for x in ws]
            asked=bool(u["target"]) and len(set(map(sg,ws))&set(ph))>=max(1,min(len(ph),len(ws))*.6) and (sg(head) in ph or len(ph)>1 or ph[0] in map(sg,ws))
            out.append(dict(case=c["id"],repo=c["repo"],late=c["late"],full=c["full"],text=t,asked=asked,target=bool(u["target"]),n=len(ws),pair=pc,nopair=int(pc==0),det=det,the=int(det=="the"),bare=int(det==""),
              new=int(seen not in " "+before),headnew=int(hs not in " "+before),repeat=(" "+before+" ").count(seen),
              zmin=min(z),zhead=Z(head,"en"),unk=int(min(z)<1.5),su=min(math.log10(UU.get(x,0)+UU.get(sg(x),0)+1) for x in ws),adj=int(any(x.pos_=="ADJ" for x in w)),part=int(any(x.tag_ in("VBN","VBG") for x in w[:-1])),comp=int(any(x.dep_=="compound" for x in w)),
              acr=int(bool(re.search(r"\b[A-Z][A-Z0-9]{1,6}s?\b"," ".join(x.text for x in w)))),cap=int(any(x.text[:1].isupper() and x.i>d[0].i for x in w)),hyph=int(any("-" in x.text for x in d[ch.start:ch.end])),quoted=int(t in bold),linked=int(t in links),
              expl=int(bool(re.match(r"\s*(?:\(|,? (?:which|that|i\.e\.|e\.g\.|such as|like|meaning|called|known as|is an?|are)\b|:|—|–)",after))),subj=int(ch.root.dep_ in("nsubj","nsubjpass")),pobj=int(ch.root.dep_=="pobj"),obj=int(ch.root.dep_=="dobj"),first=int(ch.start<=1),
              abst=int(bool(re.search(r"(?:tion|sion|ment|ness|ity|ance|ence|ism|ship|ing)s?$",head))),words=len([x for x in d if x.is_alpha])))
    return out
if __name__=="__main__":
    C=[c for c in pickle.load(open("kept.pkl","rb")) if c["phrase"] and c.get("found")]
    with Pool(4,init) as p: A=[x for r in p.imap_unordered(one,C,chunksize=5) for x in r]
    import pandas as pd; A=pd.DataFrame(A); g=A.groupby("case").asked.transform("sum"); print(len(C),"cases with the phrase in the line;",A.case[g>0].nunique(),"where it is a noun phrase"); A=A[g>0]; A.to_pickle("phr.pkl")
    print(len(A),"noun phrases,",A.asked.sum(),"asked about"); q=A[A.asked]; s=A[A.target&~A.asked]; o=A[~A.target]
    print(f"{'':9}{'asked':>7}{'same line':>11}{'rest of document':>18}")
    for k in ["n","pair","nopair","the","bare","new","headnew","repeat","zmin","zhead","unk","su","adj","part","comp","acr","cap","hyph","quoted","linked","expl","subj","pobj","obj","first","abst"]:
        m=[(x.groupby("case")[k].mean().mean() if k!="pair" else x[x.pair>=0].pair.median()) for x in (q,s,o)]; print(f"{k:9}{m[0]:7.2f}{m[1]:11.2f}{m[2]:18.2f}")
