import re
# comments in which the reader says that they did not understand the line itself
W=r"(?:\w+['’]?\w* ){0,%d}"
PAT={
"mean":r"\bwhat (?:do(?:es)?|did|is|are|would|exactly)\b[^.?!\n]{0,60}\b(?:mean|means|meant|refer(?:s|ring)? to|stand for)\b(?! by default)|\bwhat (?:do|did) (?:you|we) mean\b|\bwhat does (?:it|this|that) (?:even |actually |really )?mean\b",
"whatis":r"(?:^|[.?!:\n]\s*|\b(?:also|and|but|hm+|sorry)[,.]? )(?:what(?:'s|’s| is| are)) (?:an? |the )?[`\"“'*_]{0,2}[\w/.:+ -]{2,45}?[`\"”'*_]{0,2}(?: here| in this context| exactly)?\s*\?",
"dont":r"\b(?:don['’]?t|do not|didn['’]?t|did not|can['’]?t|cannot|couldn['’]?t) "+W%2+r"(?:understand|parse|follow|grok|get) "+W%2+r"(?:this|that|what|the|last|first|second|here|sentence|it)\b(?! change)|\bi (?:don['’]?t|do not) understand\s*[.!?]?\s*$",
"notsure":r"\b(?:not|n['’]t|un)\s?(?:\w+ )?(?:sure|certain|clear)(?: to me)?(?: on| about)? (?:what|which|who|whose) (?!to |we should|(?:is|are) the best|the best)|\bnot sure i "+W%1+r"(?:understand|follow|get)|\bdon['’]?t "+W%1+r"know what (?!to |the best)",
"unclear":r"\b(?:this|that|it|sentence|paragraph|phrase|wording|term|word|section|line|description|bullet|part|statement|reference)\b"+r"[^.?!\n]{0,25}\b(?:is|are|feels?|seems?|looks?|sounds?|reads?|was) "+W%3+r"(?:unclear|ambiguous|vague|cryptic|confusing|hard to (?:understand|follow|parse|read)|difficult to (?:understand|follow|parse|read)|not (?:\w+ )?clear)\b|\bunclear\b|\bambiguous\b",
"confuse":r"\b(?:i['’]?m|i am|i was|i got|got me|me) "+W%2+r"confused\b|\bconfus(?:es|ed) me\b|\bconfusing (?:to|for) me\b",
"define":r"\b(?:never|not|isn['’]?t|wasn['’]?t|hasn['’]?t been|haven['’]?t) "+W%2+r"(?:defined|introduced|explained)\b|\b(?:define|explain|clarify|spell out|expand) (?:what |the (?:term|acronym|abbreviation)|this (?:term|acronym|abbreviation))|\bwithout (?:defining|explaining|introducing)|\bundefined (?:term|acronym)|\bdefinition of\b|\b(?:what|who) (?:is|are) (?:\w+ ){0,2}(?:referring|meant)\b|\bjargon\b",
"reread":r"\b(?:re-?read|read)\b[^.?!\n]{0,40}\b(?:few|couple|several|three|two|multiple|many|\d) (?:of )?times\b|\bread (?:this |it )?twice\b|\b(?:had|have|took me) "+W%3+r"(?:re-?read|to parse)"}
NEG=r"(?i)\bto avoid (?:any )?confus|\bavoid(?:ing)? confus|\bless (?:confusing|ambiguous)|\bmarkdown\b|\brender|\bcode block\b|\bwhat(?:'s| is| are) the (?:reason|motivation|difference|plan|status|benefit|advantage|purpose|use case|rationale|point|impact|best|preferred|expected|recommend)|\bwhat (?:do|did) you (?:think|mean by adding)|\bunclear (?:why|whether|if|how)|\bnot (?:\w+ )?clear (?:why|whether|if|how)"
P={k:re.compile("(?i)"+v) for k,v in PAT.items()}; N=re.compile(NEG)
def strip(b): return re.sub(r"(?m)^>.*$"," ",re.sub(r"(?s)```.*?(?:```|$)"," ",b)).strip()
def hit(say):
    if len(say)>600 or N.search(say): return None
    for k,p in P.items():
        if p.search(say): return k
