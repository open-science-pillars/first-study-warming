# /// script
# dependencies = ["numpy"]
# ///
import sys, csv, collections
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1])))
print("columns", list(rows[0].keys()))
by = collections.defaultdict(dict)
for r in rows:
    by[r["Source"]][r["Year"]] = float(r["Mean"])
for s, d in by.items():
    ks = sorted(d)
    v = np.array([d[k] for k in ks])
    yrs = collections.Counter(k[:4] for k in ks)
    incomplete = sorted(y for y, c in yrs.items() if c != 12)
    # gaps: months missing between first and last
    y0, m0 = map(int, ks[0].split("-")); y1, m1 = map(int, ks[-1].split("-"))
    expect = (y1 - y0) * 12 + (m1 - m0) + 1
    print(s, "rows", len(ks), "first", ks[0], "last", ks[-1], "expected_rows", expect, "years_not_12_months", incomplete)
    print(s, "mean", round(v.mean(), 3), "min", v.min(), "max", v.max(), "nan", int(np.isnan(v).sum()))
    for a, b in [("1850", "1900"), ("1951", "1980"), ("1981", "2010")]:
        sel = [d[k] for k in ks if a <= k[:4] <= b]
        if sel: print(s, "mean", a, b, round(float(np.mean(sel)), 3), "n", len(sel))
common = sorted(set(by["GCAG"]) & set(by["GISTEMP"]))
print("common months", len(common), common[0], common[-1])
a = np.array([by["GCAG"][k] for k in common]); b = np.array([by["GISTEMP"][k] for k in common])
print("mean difference GISTEMP minus GCAG over common months", round(float((b - a).mean()), 3), "sd", round(float((b - a).std()), 3), "corr", round(float(np.corrcoef(a, b)[0, 1]), 4))
print("comparisons: 0")
