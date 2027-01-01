import pickle,re,json,random,sys; from depex import rel
P=pickle.load(open("parsed.pkl","rb")); P.update({k:v for k,v in pickle.load(open("parsed2.pkl","rb")).items() if k not in P}); random.seed(4)
V=[v for v in json.load(open("relverbs.json")) if v not in("restrict","lives","focuses","doubles","matters","means","happens","exists","appears","occurs","seems","remains","differs","consists","belies")]+"calls shows names lists points changes checks reports controls stores accesses adds links loads queries reserves supplies declares promises".split()
AUX="has had can cannot could will would does did must should may might never already actually itself".split()
ANY="the a an every any each no what only first last same one two all some other".split(); ONE="the a an its their this each every another one".split()
SMALL="""and or but nor if when while that what how why where which who whose whom until unless because since before after once though although whether than as so then thus yet also not only just even both either neither
in on of to for with by from at into onto over under about between among through during without within against across along around behind below above near off out up down per via like unlike despite except beyond toward towards upon inside outside
is are was were be been being has have had do does did can cannot could will would may might must should shall let lets gets get got gives give gave makes make made takes take took uses use used using contains contain containing includes including returns return returned needs need needed sets set sends send shows show tells tell lets keeps keep leaves leave holds hold reads read writes write finds find found calls call creates create defines define provides provide requires require means mean becomes become follows following matches match represents representing whenever wherever whatever again still now here there
all most more less much many some few several every each any no such same whole entire full very too quite rather exactly nearly almost half twice always never often usually already ever later earlier soon together apart instead otherwise
longer closer better larger smaller higher lower bigger faster further fewer greater deeper harder easier sooner older shorter stronger slower worse newer""".split()
GIVE="give gives gave giving show shows showing tell tells telling told send sends sending ask asks asking offer offers teach teaches hand hands pass passes passing save saves cost costs lend grant grants assign assigns call calls calling name names make makes making made bring brings deny denies allow allows owe owes let lets letting help helps find finds keep keeps have has see sees watch hear".split()
j=lambda x:"(?:"+"|".join(sorted(set(x),key=len,reverse=True))+")"
def pos(nouns=r"[a-z]{3,}",adj=False): return re.compile(rf"\b{j(ANY)}(?: [a-z]+)? {nouns} {j(ONE)}(?: [a-z]+)? [a-z]+ {j(V+AUX)}\b" if adj else rf"\b{j(ANY)} {nouns} {j(ONE)} [a-z]+ {j(V+AUX)}\b",re.I)
NEG=re.compile(rf"\b{j(ANY)}(?: [a-z]+)? (?:{j(SMALL)}|[a-z]+ly|[a-z]+ing) {j(ONE)}(?: [a-z]+)? [a-z]+ {j(V+AUX)}\b|\b{j(GIVE)} {j(ANY)}(?: [a-z]+)? [a-z]+ {j(ONE)} ",re.I)
OPEN=re.compile(rf"(?:^|[,;:—–(] ?|\b(?:and|but|that|so|because) )(?:for|in|on|at|when|if|with|after|before|by|during|from|once|next|first|last|to|as|since|while|within|under|unless|until|without|inside|through|whenever|where|every time|each time|the (?:next|first|last) time)\b(?: [a-z'’-]+){{1,7}} {j(ONE)} ",re.I)
if __name__=="__main__":
    for a in(False,True):
        for g in(["dev-repo-human","dev-docs-human"],[x for x in P if x[:2]=="p-"],["dev-repo-opus5","fresh-OpusFable5x"]):
            hit=tp=n=f1=0; w=0; fp=[]; miss=[]
            for x in g:
                for s in P[x]:
                    t=re.sub(r" ([,.;:!?])",r"\1"," ".join(y[0] for y in s[3])); w+=len(s[3]); r="noun" in rel(s[3]); m=pos(adj=a).search(t); h=bool(m) and not NEG.search(t) and not OPEN.search(t[:m.end()])
                    n+=r; hit+=h; tp+=h and r
                    if h and not r: fp.append(t[max(0,m.start()-50):m.start()]+"[["+m[0]+"]]"+t[m.end():m.end()+30])
                    if r and not h: miss.append(t[:170])
            print("adj" if a else "plain",g[0],"per 1k",round(1000*hit/w,2),"precision",round(tp/max(hit,1),2),"recall",round(tp/max(n,1),2),"hits",hit)
            for f in random.sample(fp,min(9,len(fp))): print("     -",f)
