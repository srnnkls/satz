# the hours of GitHub Archive that were read. Each one goes through collect.py:
#   curl -sL https://data.gharchive.org/$HOUR.json.gz | gzip -dc | grep -F '"PullRequestReviewCommentEvent"' | python3 -I collect.py | gzip > arc/$HOUR.gz
import datetime as d,random
def hours(a,b,h0,h1,skip=()):
    return [f"{x}-{h}" for x in (a+d.timedelta(i) for i in range((b-a).days+1)) if x.weekday()<5 and x not in skip for h in range(h0,h1)]
random.seed(20270102); main=random.sample(hours(d.date(2023,1,2),d.date(2025,9,26),7,22),600); late=random.sample(hours(d.date(2025,10,13),d.date(2026,6,12),7,22),200)
off={d.date(2025,12,24)+d.timedelta(i) for i in range(10)}; more=[h for h in hours(d.date(2025,10,13),d.date(2026,2,27),8,21,off) if h not in set(late)]; random.seed(8); random.shuffle(more)
print("\n".join(late+main+more[:1000]))
