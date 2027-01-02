"""Krippendorff's alpha between the 11 readers of Guo et al. (2024), which the paper does not report.

usage: python -I jargon_reader_agreement.py annotation_results_meta_data.csv
data:  https://raw.githubusercontent.com/talaugust/PersonalizedJargon/main/data/annotation_results_meta_data.csv
"""
import collections, csv, sys

csv.field_size_limit(10**9)
rows = list(csv.DictReader(open(sys.argv[1])))
terms = collections.defaultdict(dict)
for r in rows: terms[r["index"] + "|" + r["entity"]][r["annotator"]] = float(r["familiarity"])

def alpha(value, dist):
    observed, n, counts = 0.0, 0, collections.Counter()
    for ratings in terms.values():
        v = [value(x) for x in ratings.values()]
        if len(v) < 2: continue
        n += len(v); counts.update(v)
        observed += sum(dist(a, b) for i, a in enumerate(v) for j, b in enumerate(v) if i != j) / (len(v) - 1)
    expected = sum(counts[a] * counts[b] * dist(a, b) for a in counts for b in counts) / (n - 1)
    return 1 - observed / expected

print(len(rows), "rows,", len(terms), "terms, scale:", sorted({r["familiarity"] for r in rows}))
print("share rated below 3 (the paper's 'unfamiliar'): %.3f" % (sum(float(r["familiarity"]) < 3 for r in rows) / len(rows)))
print("alpha, familiar (>=3) or not: %.3f" % alpha(lambda a: a >= 3, lambda a, b: a != b))
print("alpha, interval scale:        %.3f" % alpha(lambda a: a, lambda a, b: (a - b) ** 2))
per = collections.defaultdict(list)
for t in terms.values():
    for who, v in t.items(): per[who].append(v < 3)
print("share unfamiliar per reader:", sorted(round(sum(v) / len(v), 2) for v in per.values()))
