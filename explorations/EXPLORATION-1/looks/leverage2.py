# /// script
# dependencies = ["numpy"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
by = load(sys.argv[1]); N = 0
def hinge(ys, v, b):
    X = np.column_stack([np.ones_like(ys), ys - 1970, np.maximum(ys - b, 0)])
    P = np.linalg.inv(X.T @ X); B = P @ X.T @ v; r = v - X @ B; s2 = r @ r / (len(ys) - 3)
    return 10 * B[2], 10 * np.sqrt(s2 * P[2, 2]), B[2] / np.sqrt(s2 * P[2, 2])
for s in ["GCAG", "GISTEMP"]:
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]
    res = v - np.polyval(np.polyfit(ys, v, 1), ys); order = np.argsort(res)
    hi = [int(y) for y in ys[order[-4:]]]; lo = [int(y) for y in ys[order[:4]]]
    sets = {"none": [], "recalled warm 2015 2016 2023 2024": [2015, 2016, 2023, 2024], "recalled cool 2011 2012 2021 2022": [2011, 2012, 2021, 2022],
            "recalled warm and cool together": [2015, 2016, 2023, 2024, 2011, 2012, 2021, 2022],
            f"4 largest positive residuals {sorted(hi)}": hi, f"4 largest negative residuals {sorted(lo)}": lo, "both of those": hi + lo}
    print("==", s, "change of slope C/decade, ols se, t, n kept")
    for nm, d in sets.items():
        k = ~np.isin(ys, d)
        for b in (2010, 2012):
            c, se, t = hinge(ys[k], v[k], b); N += 1
            print(f"  leave out {nm:55s} break {b}: change {c:.3f} se {se:.3f} t {t:.2f} n {k.sum()}")
print("comparisons:", N)
