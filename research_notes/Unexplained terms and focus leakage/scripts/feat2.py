# more properties of "X Y" for the model: endings, adjectives, the phrase around it, use of each word alone in the same passage
import re,math,sys; sys.path.insert(0,"vend"); import nmod as M
AD=re.compile(r"(?:ed|al|ic|ive|able|ible|ous|ary|ent|ant|ful|less|ing|ular|an|er)$"); L=math.log
N2=["alone","in use","X given Y","X noun-like","X adjective ending","X plural","Y plural","modifier share of Y","Y general","Y names a kind","Y class","X is a Y","length of phrase","this/each"]
def f2(x,y,code,ctx=None):
    x=x.lower(); y=y.lower(); ys=M.sing(y); xs=M.sing(x); pr=M.p.get((x,y),0)+(M.p.get((x,ys),0) if ys!=y else M.p.get((x,y+"s"),0)); hx=M.h[x]+(M.h[x+"s"] if not x.endswith("s") else 0); yy=M.Y[y]+(M.Y[ys] if ys!=y else 0); hy=M.h[y]+(M.h[ys] if ys!=y else 0)
    return [0 if code else L((hx+1)/(M.X[x]+2)),L(pr+1),L((pr+.5)/(yy+50)),0 if code else L((hx+M.X[x]+1)/(4*M.u[x]+20)),float(not code and bool(AD.search(x))),float(xs!=x),float(ys!=y),L((yy+1)/(hy+1)),L((M.YD[ys]+1)/(yy+30)),L((M.KN[ys]+1)/(hy+yy+200)),L((M.KA[ys]+1)/(hy+yy+200)),L(1+M.ISA.get((x,ys),0)),0.,0.]
