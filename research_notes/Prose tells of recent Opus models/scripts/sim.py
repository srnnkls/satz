# relative half-width of 95% cluster (document) bootstrap CI for a corpus rate, neg-binomial docs
import random,math,statistics as st
random.seed(7)
def pois(l):
    if l<=0: return 0
    if l>50: return max(0,round(random.gauss(l,math.sqrt(l))))
    L=math.exp(-l);k=0;p=1.0
    while True:
        p*=random.random()
        if p<L: return k
        k+=1
def doc(r,L,cv2):  # doc-level rate gamma with squared CV cv2
    rr=random.gammavariate(1/cv2,r*cv2) if cv2>0 else r
    return pois(rr*L/1000)
def analytic(r,L,cv2,n):  # rel SE of pooled rate, equal length
    mu=r*L/1000
    return math.sqrt((1/mu+cv2)/n)
print("docs needed for 95% CI half-width of +-20% of the rate; cv2 = squared CV of per-document true rate")
print("rate/1k  len  cv2=0.5  cv2=1  cv2=3")
for r in(0.1,0.3,1,3,10):
    for L in(500,1000,2000):
        print(r,L,*[math.ceil((1/(r*L/1000)+c)*(1.96/0.2)**2) for c in(0.5,1,3)])
# power: log rate ratio 2, Wald, per group n docs, alpha .05/.005, power .8
print("docs per side to detect ratio 2 (power .8) alpha .05 | .005")
for r in(0.1,0.3,1,3):
    for L in(500,1000,2000):
        out=[]
        for z in(1.96,2.807):
            for c in(1,3):
                v=(1/(r*L/1000)+c)+(1/(2*r*L/1000)+c)
                out.append(math.ceil(v*((z+0.84)/math.log(2))**2))
        print(r,L,out)
# check by simulation: coverage of analytic width
for r,L,c,n in((1,1000,1,193),(0.3,1000,1,417)):
    est=[sum(doc(r,L,c) for _ in range(n))/(n*L/1000) for _ in range(1500)]
    print("sim",r,L,c,n,"rel 1.96*SD=",round(1.96*st.pstdev(est)/r,3),"analytic",round(1.96*analytic(r,L,c,n),3))
