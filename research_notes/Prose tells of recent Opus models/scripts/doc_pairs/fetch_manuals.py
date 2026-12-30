# human documentation from releases before November 2022, from PyPI source packages
import json,urllib.request,tarfile,io,os,concurrent.futures as cf
W={"Django":"4.0","Flask":"2.0.2","pytest":"6.2.5","Scrapy":"2.5.1","SQLAlchemy":"1.4.27","celery":"5.2.1","Sphinx":"4.3.1","Twisted":"21.7.0","pip":"21.3.1","Jinja2":"3.0.3","click":"8.0.3","setuptools":"59.5.0","docutils":"0.18.1","tornado":"6.1","Pyramid":"2.0","numpy":"1.21.4","aiohttp":"3.8.1","Werkzeug":"2.0.2","attrs":"21.2.0","tox":"3.24.4"}
def g(x):
    n,v=x
    try:
        j=json.load(urllib.request.urlopen(f"https://pypi.org/pypi/{n}/{v}/json",timeout=40)); u=[a for a in j["urls"] if a["packagetype"]=="sdist"][0]; b=urllib.request.urlopen(u["url"],timeout=90).read(); o=f"sdist/{n}"; os.makedirs(o,exist_ok=True); k=0
        if u["url"].endswith(".zip"): return n,"zip"
        t=tarfile.open(fileobj=io.BytesIO(b))
        for m in t:
            p=m.name.split("/",1)[-1]
            if m.isfile() and ("doc" in p.lower().split("/")[0]) and p.endswith((".rst",".txt",".md")) and not any(s in p.lower() for s in("release","change","history","license","authors","whatsnew","/api","ref/","generated","_build","news")):
                open(f"{o}/{p.replace('/','__')}","wb").write(t.extractfile(m).read()); k+=1
        return n,u["upload_time"][:10],k
    except Exception as e: return n,"ERR",str(e)[:120]
with cf.ThreadPoolExecutor(5) as e: [print(*r) for r in e.map(g,W.items())]
