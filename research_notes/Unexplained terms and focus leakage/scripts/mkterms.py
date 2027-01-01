# moves the two rules from std/clarity to std/terms and writes the tables
import re,sys; sys.argv=["x","y"]; exec(open(os.environ["WORK"]+"/vend/mk2.py").read())
p=os.environ["REPO"]+"/crates/satz/std/clarity.md"; PAD=["surface","story","posture"]; NN=[y for y in N if y not in("step","edge","window","hook","core")]; AB=[y for y in NN if y not in PAD]
pl=lambda w:"halves" if w=="half" else w+"es" if w.endswith(("s","ch","sh")) else w[:-1]+"ies" if w.endswith("y") else w+"s"
E=sorted({f"{x} {y}" for (x,y) in set(C)|set(W) if y in NN and x not in plain and est(x,y) and re.fullmatch(r"[a-z]+(?:-[a-z]+)*",x)})
def cut(name):
    global t
    m=re.search(rf"(?m)^  {name}: .*\n",t); t=t.replace(m[0],"",1); return m[0]
T={n:cut(n) for n in("abstract","settled","be","article","plain","established","padding","full","adjective")}
t=re.sub(r'(?m)^  # "the minutes ledger": nouns that models.*\n(?:  #.*\n)*',"",t); t=re.sub(r"(?m)^  # Terms people used before 2022.*\n","",t); t=re.sub(r'(?m)^  # Nouns that add little.*\n',"",t); t=re.sub(r"(?m)^  # An adjective before the noun leaves.*\n","",t)
a=t.index("## unexplained-term\n"); b=t.index("## unseen-work\n"); rules=t[a:b]; t=t[:a]+t[b:]; open(p,"w").write(t)
rules=rules.replace('''`abstract` lists the nouns. `established` in `[lint.data]` adds the terms your
readers know.
''','''`abstract` lists the nouns, and `established` the terms that pass. Add those your
readers know in `[lint.data]`.
''').replace("None of the pin machinery is dead, since one backend still calls it.","The change touches the receipt format and its verification story for no benefit.")
h=f'''---
description: Terms made up in a text that nobody could look up. Off until enabled.
default: off
params:
  min-words: 300
data:
  # Nouns that models make terms with and people rarely do.
  abstract: [{", ".join(sorted({w for n in AB for w in(n,pl(n))}))}]
  # A sentence with one of these explains the term or uses plain words.
{T["settled"]}{T["be"]}{T["article"]}{T["plain"]}  # Nouns that add little to the word before them: "the endpoint surface".
  padding: [{", ".join(w for n in PAD for w in((n,pl(n)) if n!="posture" else (n,)))}]
  # An adjective before the noun leaves nothing to keep.
{T["full"]}{T["adjective"]}  # Terms that ten Stack Exchange posts up to 2021 use after an article, or two
  # software projects and three posts.
  established: [{", ".join(E)}]
---

# Terms

Terms that came up while a text was written and that its reader meets for the
first time: "the credit gate", "the advisory path". The reader can't look them up,
and the text does not say what they are.

Whether a term is made up is a question of use. The `established` table holds
{len(E):,} terms that people wrote before models did, counted in 6.8 million posts on
software from Stack Exchange. "The happy path" and "the attack surface" are in it
and pass.

'''
open(os.environ["REPO"]+"/crates/satz/std/terms.md","w").write(h+rules.rstrip("\n")+"\n"); print(len(AB),"nouns",len(E),"terms",len(h)//1000,"KB")
