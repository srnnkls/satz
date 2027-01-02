# one hour of GitHub Archive (only review-comment lines) from stdin: first comments by people on prose files; no names are kept
import sys,json,re,hashlib
P=re.compile(r"\.(?:md|mdx|markdown|rst|adoc)$",re.I); X=re.compile(r"(?i)license|changelog|cmakelists"); n=m=k=0
h=lambda s: hashlib.sha256(str(s).encode()).hexdigest()[:12]
B=re.compile(r"(?i)bot\b|\[bot\]|copilot|coderabbit|gemini|claude|cursor|greptile|sourcery|codex|ellipsis")
for l in sys.stdin.buffer:
    try: e=json.loads(l)
    except ValueError: continue
    if e.get("type")!="PullRequestReviewCommentEvent": continue
    n+=1; c=e["payload"]["comment"]; path=c.get("path") or ""
    if not P.search(path) or X.search(path): continue
    m+=1; u=c.get("user") or {}; p=e["payload"].get("pull_request") or {}; pu=p.get("user") or {}; who=u.get("login") or (e.get("actor") or {}).get("login")
    if c.get("in_reply_to_id") or u.get("type")=="Bot" or B.search(who or "") or (who and who==pu.get("login")): continue
    k+=1; H=(c.get("diff_hunk") or "").split("\n")
    print(json.dumps(dict(id=c["id"],repo=h(e["repo"]["name"]),who=h(who),path=path,body=c.get("body") or "",head=H[0],hunk=H[1:][-80:],cut=len(H)>81,oline=c.get("original_line"),ostart=c.get("original_start_line"),side=c.get("side"),pr=h(f"{e['repo']['name']}#{p.get('number')}"),prbot=pu.get("type")=="Bot",ai=bool(re.search(r"(?i)generated with|co-authored-by: (?:claude|copilot|cursor)|claude code|🤖",p.get("body") or "")))))
print(n,m,k,file=sys.stderr)
