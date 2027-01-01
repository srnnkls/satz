# sentences per document for the development half: human (ordinary and praised), Opus 5, Opus 4; files that also stand in a test group are left out
import pickle,os,sys,hashlib,collections
S=os.environ["WORK"]+"/"; sys.path.insert(0,S+"praise"); cwd=os.getcwd(); os.chdir(S+"praise"); from lib import NAMED,hsh; from cand import groups; os.chdir(cwd)
def sha(p): return hashlib.sha1(open(p,"rb").read()).hexdigest()
def load():
    J=groups(); test={sha(f"{J[g]}/{f}") for g in J if g.startswith("test-") for f in os.listdir(J[g])}; seen=set(); D={}
    for g in["dev-repo-human","dev-docs-human","dev-readme-human","fresh-humanbefore2022","dev-repo-opus5","fresh-OpusFable5x","dev-repo-opus4","fresh-Opus4x"]+[n for n in NAMED if not hsh(n)]:
        c="praised" if g[:2]=="p-" else "human" if "human" in g else "o5" if "pus5" in g or "Fable" in g else "o4"
        for f,x in pickle.load(open(S+f"praise/dump/{g}.pkl","rb")).items():
            p=f"{J[g]}/{f}"
            if not os.path.exists(p): continue
            h=sha(p)
            if h in seen or h in test: continue
            seen.add(h); s=[(t[3],t[7]) for t in x if t[2]=="sentence" and t[7]]
            if sum(len(a[1].split()) for a in s)>=150: D[c,g,f]=s
    return D
if __name__=="__main__":
    D=load(); pickle.dump(D,open("dev.pkl","wb")); n=collections.Counter(k[0] for k in D); m=collections.Counter(); [m.update({k[0]:len(v)}) for k,v in D.items()]; print(n,m)
