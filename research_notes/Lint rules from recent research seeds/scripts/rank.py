# skeletons that readers also object to: unreported hits, more in Opus texts of the same brief, agreement with votes and open essay pairs
import pandas as pd,pickle,random,sys,numpy as np
R=pd.read_pickle("votes.pkl"); _,_,O,idx,flag=pickle.load(open("group.pkl","rb"))
R=R[(R.new>=.25)&(R.o5_d>=7)&(R.pair_o>=R.pair_h*1.5)]
R["sc"]=(R.models/.2).clip(-1,2)+((R.essays-.5)/.05).clip(-1,2)+np.log2(R.lift)/2+np.log2(R.quoted.fillna(1).clip(.25,4))+np.log2(R.o5_d)/3
R=R[(R.models>.05)&(R.essays>=.5)].sort_values("sc",ascending=False); print(len(R))
left=list(R.index); out=[]; st={g:set(idx[g]) for g in left}
while left and len(out)<int(sys.argv[1]):
    a=left[0]; out.append(a); left=[g for g in left[1:] if len(st[g]&st[a])<.35*min(len(st[g]),len(st[a]))]
random.seed(3)
for a in out:
    r=R.loc[a]; i=[x for x in idx[a] if not flag[x]]
    print(f"{a} | n{r.n:.0f} new{100*r.new:.0f}% d{r.o5_d:.0f}/{r.human_d:.1f} lift{r.lift:.0f} o4 {r.o4_r/r.o5_r:.1f} pair {r.pair_h:.2f}/{r.pair_o:.2f} read{r.quoted:.1f}({r.nq:.0f}) essay {r.essays:.2f} models {r.models:.2f}")
    for x in random.sample(i,min(2,len(i))): print("     ",O[x][:150].replace("\n"," "))
