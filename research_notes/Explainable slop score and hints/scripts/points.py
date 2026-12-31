from final2 import *; from scipy.stats import spearmanr
from three import wc,MM,gm
B={"colon":1,"dash":1,"neg2b":1,"notY":1,"insert":1,"s40":1,"p150":3}
V={"old marks: score only":{"score":1},"seven marks, 1 each":dict(B,p150=1),"paragraph 3":B,"paragraph 5":dict(B,p150=5),"no dash":{k:v for k,v in B.items() if k!="dash"},"no colon":{k:v for k,v in B.items() if k!="colon"},"no neg2":{k:v for k,v in B.items() if k!="neg2b"},"no notY":{k:v for k,v in B.items() if k!="notY"},"no insert":{k:v for k,v in B.items() if k!="insert"},"no s40":{k:v for k,v in B.items() if k!="s40"},"no p150":{k:v for k,v in B.items() if k!="p150"},"+semi .5":dict(B,semi=.5),"+two 1":dict(B,two=1),"+two 2":dict(B,two=2),"+figure+candor":dict(B,figure=1,candor=1),"s40 2":dict(B,s40=2),"only two+p150*3+s40":{"two":1,"p150":3,"s40":1}}
P_=lambda F,m:sum(v*F[k] for k,v in m.items())
W5=lambda F:H[H.group==F]
hd=H[H.g.isin(["fresh-humanbefore2022","docs-human","readme-human","repo-human"])]; O5=H[H.g=="fresh-OpusFable5x"]; O4=H[H.g=="fresh-Opus4x"]; FHr=H[H.g=="fresh-humanbefore2022"]
def mod(F,m): v=P_(F,m); x=(v-v.groupby(e.scenario_id).transform("mean")).groupby(e.model).mean(); return wc(x,-MM.crowd_elo[x.index],np.minimum(gm,100)[x.index])
if __name__=="__main__":
    print(f"{'':26s} essays eqlen | 87 models, pairs | docs  down/up | limit at 5% human docs: opus5 opus4 | with wording gate 40: human opus5 opus4")
    for n,m in V.items():
        a=[acc(P_(GB,m),sb),acc(P_(GB,m),T3.sn),mod(GS,m),acc(P_(GS,m),T3.mn),acc(P_(GD,m),dp)]; d=(P_(GD,m).loc[dp.a].to_numpy()-P_(GD,m).loc[dp.b].to_numpy()); h=P_(hd,m); L=h.quantile(.95)
        print(f"{n:26s} {a[0]:.2f}  {a[1]:.2f} | {a[2]:.2f} {a[3]:.3f} | {a[4]:.2f} {(d>1e-9).sum()}/{(d<-1e-9).sum()} | limit {L:.1f}: {(P_(O5,m)>L).mean():.2f} {(P_(O4,m)>L).mean():.2f} | {((h>L)&(hd.score>40)).mean():.3f} {((P_(O5,m)>L)&(O5.score>40)).mean():.2f} {((P_(O4,m)>L)&(O4.score>40)).mean():.2f}")
