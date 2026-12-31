import os
import pickle,textwrap,sys
D,surf=pickle.load(open(os.environ["WORK"]+"/gram/fam.pkl","rb"))
fam=sorted({w for k in D if len(D[k])>=4 for w,c in surf[k].items() if c>=2 or w==max(surf[k],key=surf[k].get)})
print(len(fam),file=sys.stderr)
t=open(os.environ["WORK"]+"/gram/grammar.tpl.md").read().replace("%FAMILIAR%","["+", ".join(fam)+"]")
open(os.environ["REPO"]+"/crates/satz/std/grammar.md","w").write(t)
