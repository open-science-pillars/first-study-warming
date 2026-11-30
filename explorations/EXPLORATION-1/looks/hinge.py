# /// script
# dependencies = ["numpy", "statsmodels", "matplotlib"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
import statsmodels.api as sm
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
by = load(sys.argv[1])
N = 0
fig, axs = plt.subplots(2, 1, figsize=(7, 8))
for s in ["GCAG", "GISTEMP"]:
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]
    last = int(ys[-1])
    print("==", s, "hinge model on annual means 1970 to", last)
    rows = []
    for b in range(2000, 2019):
        h = np.maximum(ys - b, 0)
        X = sm.add_constant(np.column_stack([ys - 1970, h]))
        f = sm.OLS(v, X).fit(); fh = sm.OLS(v, X).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
        N += 2
        rows.append((b, 10 * f.params[2], 10 * f.bse[2], f.tvalues[2], 10 * fh.bse[2], 10 * (f.params[1] + f.params[2]), f.rsquared))
        print(f"break {b}: slope change {10*f.params[2]:.3f} C/decade, ols se {10*f.bse[2]:.3f}, t {f.tvalues[2]:.2f}, hac se {10*fh.bse[2]:.3f}, slope after {10*(f.params[1]+f.params[2]):.3f}, slope before {10*f.params[1]:.3f}, r2 {f.rsquared:.4f}")
    best = max(rows, key=lambda r: r[3])
    print("largest t over scan:", f"break {best[0]} t {best[3]:.2f}")
    axs[0].errorbar([r[0] for r in rows], [r[1] for r in rows], yerr=[1.96 * r[2] for r in rows], label=s, capsize=2, alpha=.8)
    # quadratic
    X = sm.add_constant(np.column_stack([ys - 1970, (ys - 1970) ** 2]))
    q = sm.OLS(v, X).fit(); N += 1
    print(f"quadratic: curvature coefficient {2*100*q.params[2]:.3f} C per decade per decade-squared-equivalent (2 x coefficient x 100), t {q.tvalues[2]:.2f}, r2 {q.rsquared:.4f}")
    l = sm.OLS(v, sm.add_constant(ys - 1970)).fit(); N += 1
    print(f"straight line r2 {l.rsquared:.4f}; residual lag-1 autocorr {np.corrcoef(l.resid[1:], l.resid[:-1])[0,1]:.2f}")
    axs[1].plot(ys, v, "o-", ms=3, label=s)
    axs[1].plot(ys, l.fittedvalues, "--", lw=1)
axs[0].axhline(0, c="k", lw=.5); axs[0].set_xlabel("break year"); axs[0].set_ylabel("slope change, C/decade (95% ols interval)"); axs[0].legend()
axs[1].set_ylabel("annual mean anomaly, C (own baselines)"); axs[1].set_xlabel("year"); axs[1].legend()
import os; os.makedirs("figures", exist_ok=True)
fig.tight_layout(); fig.savefig("figures/hinge-scan.png", dpi=110)
print("comparisons:", N)
