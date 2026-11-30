# /// script
# dependencies = ["numpy", "scipy", "statsmodels"]
# ///
import sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, ".")
from common import *
from scipy import stats
import statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
by = load(sys.argv[1]); N = 0
rng = np.random.default_rng(7)
for s in ["GCAG", "GISTEMP"]:
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]; n = len(ys)
    for b in (2010, 2012):
        X = sm.add_constant(np.column_stack([ys - 1970, np.maximum(ys - b, 0)]))
        f = sm.OLS(v, X).fit(); res = f.resid
        print(f"== {s} annual hinge, break {b}: change {10*f.params[2]:.3f} C/decade; residual lag-1 {res[1:]@res[:-1]/(res@res):.2f}")
        for rho in (0.0, 0.2, 0.4, 0.6):
            S = rho ** np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
            g = sm.GLS(v, X, sigma=S).fit(); neff = n * (1 - rho) / (1 + rho)
            df = max(neff - 3, 3); q = stats.t.ppf(0.975, df); N += 1
            print(f"  fixed rho {rho}: change {10*g.params[2]:.3f} se {10*g.bse[2]:.3f} 95% half width {10*q*g.bse[2]:.3f} (t quantile {q:.2f} on {df:.1f} df); interval includes zero: {abs(g.params[2]) < q*g.bse[2]}")
        # moving block bootstrap
        L = 5; B = 4000; ch = np.empty(B)
        for i in range(B):
            nb = int(np.ceil(n / L)); st = rng.integers(0, n - L + 1, nb)
            rs = np.concatenate([res[a:a + L] for a in st])[:n]
            yb = f.fittedvalues + rs
            ch[i] = np.linalg.lstsq(X, yb, rcond=None)[0][2]
        lo, hi = np.percentile(ch, [2.5, 97.5]); N += 1
        print(f"  moving block bootstrap (block {L} years, {B} draws, residuals of the hinge fit): change 95% range {10*lo:.3f} to {10*hi:.3f}; share of draws at or below zero {np.mean(ch<=0):.3f}")
    d = by[s]; keys = sorted(d)
    t = np.array([int(k[:4]) + (int(k[5:]) - 0.5) / 12 for k in keys]); y = np.array([d[k] for k in keys])
    k = (t >= 1970) & (t < 2026); t, y = t[k], y[k]
    for b in (2010,):
        ex = np.column_stack([t - 1970, np.maximum(t - b, 0)])
        mod = SARIMAX(y, exog=ex, order=(1, 0, 1), trend="c").fit(disp=False, maxiter=200); N += 1
        p = mod.params; se = mod.bse
        print(f"== {s} monthly hinge break {b} with ARMA(1,1) noise: change {10*12*0+10*p[2]:.3f} C/decade, se {10*se[2]:.3f}, z {p[2]/se[2]:.2f}; AR coef {p[3]:.2f} MA coef {p[4]:.2f}; n {len(y)}")
print("comparisons:", N)
