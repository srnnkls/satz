from banv import new,old
from common import *
gr={"Human design docs and manuals":["docs-human"],"Human PRs":["pr-human"],"Human articles":["held"],"PRs Opus 4.6-4.8":["pr-opus4.6","pr-opus4.7","pr-opus4.8"],"PRs Opus 5+":["pr-opus5","pr-opus5.5","pr-opus5.6"],"Essays Opus 5+":["essay-claude-opus-5","essay-claude-opus-5.5"],"Essays Fable":["essay-claude-fable-5.2"],"Essays GPT":["essay-gpt-5.6-sol","essay-gpt-6-sol","essay-gpt-6.1-sol","essay-gpt-6.2-sol"],"Essays Gemini":["essay-gemini-3.8-flash","essay-gemini-4-argon","essay-gemini-4-neon"],"Essays Argon":["essay-gemini-4-argon"],"Essays DeepSeek":["essay-deepseek-v4-pro-0813","essay-deepseek-v4.1-flash-1017"],"Essays Grok":["essay-grok-4.7"],"Essays Mistral":["essay-mistral-large-4"],"Essays Qwen":["essay-qwen4-max"],"Opus docs one session":["pairs-opus"],"their originals":["pairs-human"]}
print("group: 300+ words: n new old | 100-300: n new")
for k,L in gr.items():
    a=np.concatenate([new(M[g][2],M[g][1]) for g in L]); b=np.concatenate([old(M[g][2],M[g][1]) for g in L]); m=np.concatenate([M[g][1] for g in L]); q=m>=300; r=(m>=100)&(m<300)
    print(f"{k:32s} {q.sum():5d} {100*np.mean(a[q]>20):5.1f} {100*np.mean(b[q]>20):5.1f} | at 15: {100*np.mean(a[q]>15):5.1f} | {r.sum():5d} "+(f"{100*np.mean(a[r]>20):5.1f}" if r.sum() else ""))
A,m=M["docs-human"][2],M["docs-human"][1]
