# same reader test, now within strata of length AND position, for the relations and the grammar that survived
import pickle,collections,math
out=pickle.load(open("readers.pkl","rb")); X=out["dev"]+out["test"]
def mh(X,f):
    st=collections.defaultdict(lambda:[0,0,0,0])
    for e,pa,po,q,pr,w,o in X:
        if f not in o: continue
        st[(min(w//6,6),o["first"],o["last"],o["clause-splice"])][(0 if q else 1)+(0 if o[f] else 2)]+=1
    n=d=v1=v2=v3=0
    for a,b,c,dd in st.values():
        N=a+b+c+dd; n+=a*dd/N; d+=b*c/N; P=(a+dd)/N;Q=(b+c)/N;R=a*dd/N;S=b*c/N; v1+=P*R; v2+=P*S+Q*R; v3+=Q*S
    se=math.sqrt(v1/(2*n*n)+v2/(2*n*d)+v3/(2*d*d)); return n/d,math.log(n/d)/se
for f in("low-cos","the-new-subj","the-new","that-is-attr","is-what","bare-relative","if-tail","appos-tail","neg-verb-pair","so-clause","obj-pronoun-end","neg-subj","thing-verb","body-verb","no-link","short5","comparative-no-than"): print(f"{f:20s} {mh(X,f)[0]:.2f} z={mh(X,f)[1]:.1f}")
