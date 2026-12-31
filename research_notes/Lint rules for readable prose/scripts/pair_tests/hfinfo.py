import os
import json,sys,urllib.request,concurrent.futures as cf
def q(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client'}),timeout=40) as r: return json.load(r)
    except Exception as e: return {'err':str(e)}
def info(i):
    d=q(f'https://huggingface.co/api/datasets/{i}?blobs=true')
    if 'err' in d: return f'{i}: {d["err"]}'
    lic=[t for t in d.get('tags',[]) if t.startswith('license')]
    fs=[(s['rfilename'],s.get('size')) for s in d.get('siblings',[])]
    return f'{i} | {lic} | dl {d.get("downloads")} | {[(a,round((b or 0)/1e6,2)) for a,b in fs if not a.startswith(".")][:8]}'
def search(s):
    d=q('https://huggingface.co/api/datasets?limit=12&search='+urllib.request.quote(s))
    return s+' => '+', '.join(f"{x['id']}({x.get('downloads')})" for x in d) if isinstance(d,list) else s+str(d)
if sys.argv[1]=='s':
    with cf.ThreadPoolExecutor(8) as p: print('\n'.join(p.map(search,sys.argv[2:])))
else:
    with cf.ThreadPoolExecutor(8) as p: print('\n'.join(p.map(info,sys.argv[2:])))
