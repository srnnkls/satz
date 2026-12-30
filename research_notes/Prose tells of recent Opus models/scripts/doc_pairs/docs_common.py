import re,glob,pickle,numpy as np,os,json
ns={}; src=open("briefs.py").read(); exec(src[:src.index('W=[]; df=')].replace('shutil.rmtree("pairs",ignore_errors=True)','None'),ns); D=ns["D"]; prose=ns["prose"]; fence=ns["fence"]
nq=lambda t:t.replace("\u2019","'"); L=lambda t:len(t.split())
def window(p,n=300): w=p.split(); a=max(0,(len(w)-n)//2); return " ".join(w[a:a+n])
