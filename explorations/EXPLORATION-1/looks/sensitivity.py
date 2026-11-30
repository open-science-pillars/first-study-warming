# /// script
# dependencies = ["numpy", "scipy"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
from scipy.stats import theilslopes
by = load(sys.argv[1])
N = 0
def hinge_t(ys, v, b):
    X = np.column_stack([np.ones_like(ys), ys - 1970, np.maximum(ys - b, 0)])
    P = np.linalg.inv(X.T @ X); B = P @ X.T @ v; r = v - X @ B
    s2 = r @ r / (len(ys) - 3)
    return B[2] * 10, np.sqrt(s2 * P[2, 2]) * 10, B[2] / np.sqrt(s2 * P[2, 2])
for s in ["GCAG", "GISTEMP"]:
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]
    print("==", s, "annual, hinge at 2012 and 2010, leaving things out (slope change C/decade, ols se, t)")
    drops = {"none": [], "last year": [2025], "last 2 years": [2024, 2025], "last 3 years": [2023, 2024, 2025],
             "2015 and 2016": [2015, 2016], "2023 and 2024": [2023, 2024], "2015, 2016, 2023, 2024": [2015, 2016, 2023, 2024]}
    for name, d in drops.items():
        k = ~np.isin(ys, d)
        for b in (2010, 2012):
            c, se, t = hinge_t(ys[k], v[k], b); N += 1
            print(f"  leave out {name:24s} break {b}: change {c:.3f} se {se:.3f} t {t:.2f} n {k.sum()}")
    print("  Theil-Sen slopes C/decade, annual:")
    for a, b in [(1970, 2010), (2011, 2025), (2015, 2025)]:
        k = (ys >= a) & (ys <= b); sl, ic, lo, hi = theilslopes(v[k], ys[k]); N += 1
        print(f"   {a}-{b}: {10*sl:.3f} (95% range {10*lo:.3f} to {10*hi:.3f}) n {k.sum()}")
    # monthly
    d = by[s]
    keys = sorted(d)
    t = np.array([int(k[:4]) + (int(k[5:]) - 0.5) / 12 for k in keys]); y = np.array([d[k] for k in keys])
    k = (t >= 1970) & (t < 2026)
    t, y = t[k], y[k]
    print("  monthly values 1970 to end of the last complete year, n", len(y))
    for b in (2010, 2015):
        X = np.column_stack([np.ones_like(t), t - 1970, np.maximum(t - b, 0)])
        P = np.linalg.inv(X.T @ X); B = P @ X.T @ y; r = y - X @ B
        L = 24; U = X * r[:, None]; S = U.T @ U
        for l in range(1, L + 1):
            G = U[l:].T @ U[:-l]; S += (1 - l / (L + 1)) * (G + G.T)
        V = P @ S @ P
        rho = r[1:] @ r[:-1] / (r @ r); N += 1
        print(f"   break {b}: change {10*B[2]:.3f} C/decade, newey west se (24 lags) {10*np.sqrt(V[2,2]):.3f}, slope before {10*B[1]:.3f}, monthly residual lag-1 autocorr {rho:.2f}")
    for a, b in [(1970, 2010), (2011, 2025)]:
        k = (t >= a) & (t < b + 1); sl, ic, lo, hi = theilslopes(y[k][::1], t[k]); N += 1
        print(f"   monthly Theil-Sen {a}-{b}: {10*sl:.3f} (95% range {10*lo:.3f} to {10*hi:.3f}) n {k.sum()}")
print("comparisons:", N)
