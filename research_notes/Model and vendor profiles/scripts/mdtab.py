# the table of habits by generation, in Markdown, over all documents
import pickle
P={g:(w,L) for g,w,L in pickle.load(open("shares.pkl","rb"))}
V={"Human":["human"],"Claude 4.5–4.8":["claude-opus-4.5","claude-opus-4.6","claude-opus-4.7","claude-opus-4.8","claude-sonnet-4.5","claude-sonnet-4.6","claude-haiku-4.5"],"Opus 5, Sonnet 5, Fable 5":["claude-opus-5","claude-fable-5","claude-sonnet-5"],"Fable 5.1":["claude-fable-5.1"],"Claude 5.5":["claude-opus-5.5","claude-opus-5.6","claude-sonnet-5.5","claude-sonnet-5.6","claude-haiku-5.5","claude-fable-5.2"],"Gemini":["gemini"],"Codex":["codex"]}
F={v:[(g,f) for g in G for f in P[g][0]] for v,G in V.items()}
R="absolute-word announced-claim bracketed-remark denied-alternative interrupted-sentence joined-colon joined-dash joined-semicolon long-sentence packed-item packed-sentence praise-word stacked-negation stock-image absent-subject acting-thing joined-and missing-that needless-own trailing-so unchanged-state unmet-noun verdict-opener what-cleft abstract-verb tricolon bare-section split-heading bold-emphasis bold-run-in-head long-emphasis emphatic-word ensured-result outlined-document slop ai-wording".split()
print("| Rule | "+" | ".join(f"{v} ({len(x)})" for v,x in F.items())+" |\n|"+"---|"*(len(V)+1))
for r in R: print(f"| `{r}` | "+" | ".join(f"{100*sum((r,f) in P[g][1] for g,f in x)/len(x):.0f}%" for x in F.values())+" |")
