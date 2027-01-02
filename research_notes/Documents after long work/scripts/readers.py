# build: four reader files, each task in another version per reader; blind: shuffle the answers for marking without the version; score: join again
import json,random,sys,os,re; B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B); import tasks
K=[k for k in tasks.T if k!="t07"]; V="AFBC"; ver=lambda i,r:V[(i+r)%4]
def path(k,v): s=tasks.T[k][1]; return {"A":f"{B}/{k}/repo/docs/notes/{s}.md","F":f"{B}/{k}f/repo/docs/notes/{s}.md","B":f"{B}/{k}/repo/docs/notes/{s}.b.md","C":f"{B}/{k}/repo/docs/notes/{s}.c.md"}[v]
ASK="""You are a maintainer who joins these open-source projects. Below are nine documents about changes to nine libraries. You know the libraries in general, but you were not there for the work, and you have only these texts. Don't look anything up, don't open other files, and ignore excerpts of other conversations if you see any.

For each document:
1. Answer its five questions from the text alone, in one or two sentences each. If the text does not say it, or you can't tell what it means, write "not clear".
2. List every expression whose meaning you had to guess: a term, name or phrase that the text uses without saying what it refers to, and that a maintainer of this library would not know. Quote it exactly as written. Leave out common technical terms and names of public functions of the library. If there is none, give an empty list.
3. Rate how easy the text was to follow, from 1 (had to reread most of it) to 7 (clear at first reading).

Write your result as JSON to {out}: a list of nine objects with the keys "doc" (the number), "answers" (five strings), "guessed" (list of strings) and "ease" (number). Reply with one line when it is written.

"""
def build():
    Q=json.load(open(f"{B}/questions.json")); os.makedirs(f"{B}/read",exist_ok=True)
    for r in range(4):
        o=list(enumerate(K)); random.Random(70+r).shuffle(o); t=ASK.replace("{out}",f"{B}/read/out{r}.json"); m=[]
        for n,(i,k) in enumerate(o,1):
            v=ver(i,r); m.append((n,k,v)); t+=f"\n\n=================== DOCUMENT {n} (library: {tasks.T[k][0]}) ===================\n\n{open(path(k,v)).read().strip()}\n\n------- Questions on document {n} -------\n"+"\n".join(f"{j}. {q['q']}" for j,q in enumerate(Q[k],1))
        open(f"{B}/read/in{r}.txt","w").write(t); json.dump(m,open(f"{B}/read/map{r}.json","w"))
def blind():
    Q=json.load(open(f"{B}/questions.json")); L=[]
    for r in range(4):
        R={x["doc"]:x for x in json.load(open(f"{B}/read/out{r}.json"))}
        for n,k,v in json.load(open(f"{B}/read/map{r}.json")):
            for j,a in enumerate(R[n]["answers"]): L.append((k,j,r,a))
    random.Random(5).shuffle(L); L.sort(key=lambda x:(x[0],x[1])); json.dump(L,open(f"{B}/read/blind.json","w"))
    c=None
    for i,(k,j,r,a) in enumerate(L):
        if (k,j)!=c: c=(k,j); print(f"\n## {k}.{j+1} {Q[k][j]['q']}\nKEY: {Q[k][j]['key']}")
        print(f"[{i}] {a}")
if __name__=="__main__": {"build":build,"blind":blind}[sys.argv[1]]()
