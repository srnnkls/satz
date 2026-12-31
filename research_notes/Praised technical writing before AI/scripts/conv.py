import re,os,subprocess,sys,html
from concurrent.futures import ThreadPoolExecutor
import os; S=os.environ["WORK"]+"/praise/"; only=sys.argv[1:]
def sh(a,t=None): 
    r=subprocess.run(a,input=t,capture_output=True,text=True,errors="replace",timeout=60); return r.stdout
def pan(f,t): return sh(["pandoc","-f",f,"-t","gfm-raw_html","--wrap=none"],t)
def rst(t):
    t=re.sub(r":(?:ref|doc|term|pep|rfc|djadmin|ticket|setting|lookup|tfilter|ttag|download|menuselection|guilabel|issue|user|pr|gh|keyword|token|dfn|abbr|source|cpp:\w+|ghissue|ghuser):`([^`<]*?)\s*(?:<[^`>]*>)?`",r"\1",t); t=re.sub(r":[\w:+-]+:`~?(?:[\w.]*?\.)?([^`<]+?)\s*(?:<[^`>]*>)?`",r"``\1``",t); t=re.sub(r"^\.\. (?:index|_[^:]*|currentmodule|module|toctree|highlight|contents|testsetup|ipython|image|figure|tabularcolumns|sectionauthor|moduleauthor|codeauthor)::?[^\n]*\n(?:[ \t]+[^\n]*\n|\n(?=[ \t]))*","",t,flags=re.M); t=re.sub(r"^(\s*)\.\. (?:versionadded|versionchanged|deprecated|seealso|rubric|admonition|topic)::.*\n",r"\1.. note::\n",t,flags=re.M); return pan("rst",t)
def adoc(p):
    x=sh(["asciidoctor","-S","safe","-b","docbook5","-a","skip-front-matter","-o","-",p]); return pan("docbook",x)
def docbook(t):
    t=re.sub(r"<!DOCTYPE.*?\]>|<!DOCTYPE[^>]*>","",t,flags=re.S); t=re.sub(r"&(?!(?:lt|gt|amp|quot|apos|#\w+);)([\w.-]+);",lambda m:{"mdash":"—","ndash":"–","nbsp":" ","version":"14","php":"PHP"}.get(m[1],""),t); t=re.sub(r"<(?:indexterm|primary)\b.*?</indexterm>","",t,flags=re.S)
    return pan("docbook",t)
def one(a):
    n,p=a; rel=os.path.relpath(p,S+"raw/"+n); e=rel.rsplit(".",1)[-1].lower(); o=S+"md/"+n+"/"+re.sub(r"[^\w.-]+","_",rel)+".md"
    try:
        t=open(p,errors="replace").read()
        if n=="openbsd": r=sh(["mandoc","-T","markdown",p])
        elif e in("md","markdown","mdx"): r=t
        elif e=="rst" or (n=="django" and e=="txt"): r=rst(t)
        elif e in("adoc","asc") or (n=="git" and e=="txt"): r=adoc(p)
        elif e in("sgml","xml"): r=docbook(t)
        elif e in("html","xhtml"): r=pan("html",t)
        elif e in("pod",): r=pan("html",sh(["pod2html","--noindex",p]))
        elif n=="jq" and e=="yml": r=t
        elif n=="everything-curl": r=t
        else: return 0
        if n=="zguide" and False: return 0
        if len(re.findall(r"\w+",r))<150: return 0
        os.makedirs(os.path.dirname(o),exist_ok=True); open(o,"w").write(r); return 1
    except Exception as x: return 0
J=[]
for n in sorted(os.listdir(S+"raw")):
    d=S+"raw/"+n
    if not os.path.isdir(d) or (only and n not in only): continue
    L=[os.path.join(a,f) for a,_,F in os.walk(d) for f in F]; L=[f for f in L if not re.search(r"(?i)/(node_modules|tests?|\.github|changelog|releases?|RelNotes|whatsnew|po|locale|internals/contributing)/|CHANGE|LICENSE|CONTRIBUT|release|perl5\d+delta|perl\w*delta|perldelta|HISTORY|AUTHORS|code_of|CODE_OF|SUMMARY",f)]
    L.sort(key=lambda f:hash(re.sub(r"\W","",f))%10**9 if False else __import__("hashlib").sha1(os.path.relpath(f,d).encode()).hexdigest())
    J+=[(n,f) for f in L[:220]]
with ThreadPoolExecutor(4) as x: R=list(x.map(one,J))
import collections; c=collections.Counter(); 
for (n,_),r in zip(J,R): c[n]+=r
print(dict(c))
