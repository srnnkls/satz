import re; from cand import run,q
s=open("draft/.satz/lint/document.md").read()
def cnt(rule): b=s[s.index("## "+rule):]; b=b[:b.index(" @b)")]; return b[b.rindex("(count ")+7:]
A={"h":"(heading)","bare":cnt("bare-section"),"split":cnt("split-heading"),"quote":'(quote)',"alert":'(quote :text #"^\\[!")'}
B={"s":"(sentence)","semi":cnt("semicolon-habit"),"abs":cnt("absolute-habit"),"br":cnt("bracket-habit"), **{"w_"+w:'(sentence :prose #"(?i)\\b'+w+'\\b")' for w in "exactly only every each whole entire nothing never always all same itself own never-ever anything everything alone exact".split()},"eg":'(sentence :prose #"(?i)\\b(?:for example|for instance|e\\.g\\.|such as|suppose|imagine|say you|let.s say|consider|examples?)\\b")'}
if __name__=="__main__": run(A,B,"cand3.pkl")
