"""How far does word rarity alone go on MedReadMe's span annotation?

usage: python -I jargon_frequency_baseline.py jargon.json     (needs: pip install wordfreq)
data:  https://raw.githubusercontent.com/chaojiang06/medreadme/main/dataset/jargon.json
"""
import bisect, collections, json, statistics, sys
from wordfreq import zipf_frequency

def zipf(w): return zipf_frequency(w, "en")
def is_word(w): return any(c.isalpha() for c in w)

def auc(pos, neg):
    neg = sorted(neg)
    wins = sum((bisect.bisect_left(neg, x) + bisect.bisect_right(neg, x)) / 2 for x in pos)
    return wins / len(pos) / len(neg)

def f1(rows, t):
    tp = sum(1 for z, y in rows if z < t and y); fp = sum(1 for z, y in rows if z < t and not y)
    fn = sum(1 for z, y in rows if z >= t and y)
    return 2 * tp / (2 * tp + fp + fn), tp / (tp + fp), tp / (tp + fn)

data = json.load(open(sys.argv[1]))
spans, rows = collections.defaultdict(list), collections.defaultdict(list)
for s in data:
    marked = set()
    for start, end, label, *_ in s["entities"]:
        marked.update(range(start, end))
        words = [w for w in s["tokens"][start:end] if is_word(w)]
        if words: spans[label].append(min(map(zipf, words)))
    for i, w in enumerate(s["tokens"]):
        rows[s["split"]].append((zipf(w) if is_word(w) else 9.0, i in marked))   # punctuation/numbers never flagged

every = [r for v in rows.values() for r in v if r[0] < 9]
print("token AUC of rarity, marked vs unmarked: %.3f" % auc([-z for z, y in every if y], [-z for z, y in every if not y]))
print("splits:", {k: len(v) for k, v in rows.items()})
t = max((x / 20 for x in range(20, 140)), key=lambda t: f1(rows["train"], t)[0])
print("threshold tuned on train: zipf < %.2f -> test token F1 %.3f P %.3f R %.3f" % (t, *f1(rows["test"], t)))
for k, v in sorted(spans.items(), key=lambda kv: -len(kv[1])):
    print("%-28s n=%4d  median rarest-word zipf %.2f  all words zipf>=3: %.2f" % (k, len(v), statistics.median(v), sum(x >= 3 for x in v) / len(v)))
