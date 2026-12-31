import os
import urllib.request,urllib.parse,json,time,random,sys
A='https://en.wikipedia.org/w/api.php?format=json&'
def q(**k):
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(A+urllib.parse.urlencode(k),headers={'User-Agent':'text-measures-research/0.1 (generic client)'}),timeout=40) as r: return json.load(r)
        except Exception as e: err=e; time.sleep(3*(t+1))
    print('fail',err,file=sys.stderr); return {}
random.seed(3); out=open(os.environ['WORK']+'/r_measures/data/wikiq/articles.jsonl','w'); n=0
for proj in ('Computing','physics','engineering','military history','medicine'):
    for c in ('FA','GA','B','C','Start'):
        T=[];cont={}
        for _ in range(3):
            d=q(action='query',list='categorymembers',cmtitle=f'Category:{c}-Class {proj} articles',cmlimit=500,cmnamespace=1,**cont); T+=[m['title'][5:] for m in d.get('query',{}).get('categorymembers',[])]; cont=d.get('continue',{})
            if not cont: break
        random.shuffle(T); T=T[:45]
        for t in T:
            d=q(action='query',prop='extracts',explaintext=1,exsectionformat='wiki',titles=t,redirects=1); 
            for p in d.get('query',{}).get('pages',{}).values():
                if p.get('extract'): out.write(json.dumps(dict(title=t,cls=c,proj=proj,text=p['extract']))+'\n'); n+=1
            time.sleep(.12)
        print(proj,c,len(T),n,flush=True)
