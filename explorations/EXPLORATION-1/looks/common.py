import csv, collections
import numpy as np
def load(path):
    by = collections.defaultdict(dict)
    for r in csv.DictReader(open(path)):
        by[r["Source"]][r["Year"]] = float(r["Mean"])
    return by
def annual(d):
    yrs = collections.defaultdict(list)
    for k, v in d.items(): yrs[int(k[:4])].append(v)
    ys = sorted(y for y in yrs if len(yrs[y]) == 12)
    return np.array(ys), np.array([np.mean(yrs[y]) for y in ys])
def ols(x, y):
    X = np.column_stack([np.ones_like(x, dtype=float), x - x.mean()])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b
    n = len(y)
    s2 = r @ r / (n - 2)
    se_ols = np.sqrt(s2 / ((x - x.mean()) ** 2).sum())
    rho = (r[1:] @ r[:-1]) / (r @ r)
    neff = max(3.0, n * (1 - rho) / (1 + rho))
    se_ar = np.sqrt((r @ r / max(neff - 2, 1)) / ((x - x.mean()) ** 2).sum())
    # Newey West, lag floor(4 (n/100)^(2/9)) with a floor of 2
    L = max(2, int(4 * (n / 100) ** (2 / 9)))
    xc = x - x.mean()
    u = xc * r
    S = (u @ u)
    for l in range(1, L + 1):
        S += 2 * (1 - l / (L + 1)) * (u[l:] @ u[:-l])
    se_nw = np.sqrt(S) / (xc @ xc)
    return dict(slope=b[1], se_ols=se_ols, se_ar=se_ar, se_nw=se_nw, rho=rho, n=n, neff=neff, resid=r, a=b[0], xm=x.mean())
def seg(ys, v, a, b):
    m = (ys >= a) & (ys <= b)
    return ols(ys[m].astype(float), v[m])
