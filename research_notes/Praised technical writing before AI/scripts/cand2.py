import sys; from cand import *
IMP="(?:Add|Build|Call|Change|Check|Choose|Click|Clone|Configure|Copy|Create|Define|Delete|Download|Edit|Enable|Ensure|Enter|Execute|Export|Fix|Generate|Import|Include|Install|Launch|Make|Merge|Move|Open|Paste|Pick|Press|Pull|Push|Put|Read|Remove|Rename|Replace|Restart|Review|Run|Save|Select|Send|Set|Start|Stop|Submit|Test|Type|Update|Upload|Use|Verify|Wait|Write)"
Q='(quote :text #"^\\[!")'
A=dict(
 ol='(list :ordered true)', ol2='(list :ordered true > (item) . (item))', oli='(list :ordered true > (item))',
 calls=Q, calls2=f'(section {Q} . {Q})',
 colonend='(paragraph :prose #":$")', colonsec='(section (paragraph :prose #":$") . (section))', colonnext='(section (paragraph :prose #":$") . [(list) (table) (code :inline false) (quote) (paragraph)])',
 cell='(cell)', cell0='(cell :text #"^\\s*$" :index (> 0))',
 para='(paragraph)', codesec='(section (code :inline false) . (section))',
 codepara='(paragraph :text #"(?s)(?:`[^`\\n]+`.*?){7}")',codepara5='(paragraph :text #"(?s)(?:`[^`\\n]+`.*?){5}")')
B=dict(
 s='(sentence)', semi='(sentence :prose #";")',
 absx='(sentence :prose #"(?i)\\b(?:exactly|only|every)\\b.*\\b(?:exactly|only|every|never|nothing|no|not)\\b")',
 hyph3='(sentence :prose #"\\b[a-z]+-[a-z]+-[a-z]+")', hyphs='(sentence :prose #"\\b[a-z]{3,}-[a-z]{3,}\\b.*\\b[a-z]{3,}-[a-z]{3,}\\b")',
 late=f'(sentence :prose #"^{IMP}\\\\b(?:\\\\s+\\\\S+){{5,}}?\\\\s(?:if|unless)\\\\s")',
 imp=f'(sentence :prose #"^{IMP}\\\\b")', digits='(sentence :prose #"\\d.*\\s\\S*\\d.*\\s\\S*\\d.*\\s\\S*\\d")',
 eg2='(sentence :prose #"(?i)\\b(?:for example|for instance|e\\.g\\.|such as|suppose|imagine|say you|let.s say|consider|example)\\b")',
 long='(paragraph :prosewords (> 100))')
B={k:v.replace("\\\\","\\") for k,v in B.items()}
if __name__=="__main__": R=run(A,B,"cand2.pkl"); print(sum(len(v) for v in R.values()))
