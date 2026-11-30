# /// script
# dependencies = ["numpy", "matplotlib"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
by = load(sys.argv[1]); N = 0
fig, axs = plt.subplots(2, 2, figsize=(9, 6))
def acf(r, k=8): r = r - r.mean(); return [float(r[l:] @ r[:len(r)-l] / (r @ r)) for l in range(1, k + 1)]
for j, s in enumerate(["GCAG", "GISTEMP"]):
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]
    X1 = np.column_stack([np.ones_like(ys), ys - 1970]); X2 = np.column_stack([X1, np.maximum(ys - 2010, 0)])
    r1 = v - X1 @ np.linalg.lstsq(X1, v, rcond=None)[0]; r2 = v - X2 @ np.linalg.lstsq(X2, v, rcond=None)[0]; N += 2
    print(s, "straight line residual sd", round(float(r1.std(ddof=2)), 3), "autocorrelation lags 1 to 8:", " ".join(f"{a:.2f}" for a in acf(r1)))
    print(s, "hinge (break 2010) residual sd", round(float(r2.std(ddof=3)), 3), "autocorrelation lags 1 to 8:", " ".join(f"{a:.2f}" for a in acf(r2)))
    axs[0, j].plot(ys, r1, "o-", ms=3, label="straight line"); axs[0, j].plot(ys, r2, "s-", ms=3, label="hinge at 2010"); axs[0, j].axhline(0, c="k", lw=.5)
    axs[0, j].set_title(s + " annual residuals, C"); axs[0, j].legend(fontsize=7)
    axs[1, j].bar(np.arange(1, 9) - .2, acf(r1), .4, label="straight line"); axs[1, j].bar(np.arange(1, 9) + .2, acf(r2), .4, label="hinge"); axs[1, j].axhline(0, c="k", lw=.5)
    axs[1, j].axhline(2 / np.sqrt(len(ys)), c="grey", ls="--"); axs[1, j].axhline(-2 / np.sqrt(len(ys)), c="grey", ls="--"); axs[1, j].set_xlabel("lag, years (dashed: plus or minus 2 over root n)"); axs[1, j].legend(fontsize=7)
os.makedirs("figures", exist_ok=True); fig.tight_layout(); fig.savefig("figures/residuals-acf.png", dpi=110)
print("comparisons:", N)
