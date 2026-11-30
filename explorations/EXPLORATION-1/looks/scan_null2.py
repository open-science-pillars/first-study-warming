# /// script
# dependencies = ["numpy", "matplotlib"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
by = load(sys.argv[1]); N = 0
rng = np.random.default_rng(99)
S = 20000; breaks = list(range(2000, 2019))
def tstats(Y, ys):
    out = []
    for b in breaks:
        X = np.column_stack([np.ones_like(ys), ys - 1970, np.maximum(ys - b, 0)])
        P = np.linalg.inv(X.T @ X); B = Y @ X @ P; R = Y - B @ X.T
        s2 = (R ** 2).sum(1) / (len(ys) - 3); out.append(B[:, 2] / np.sqrt(s2 * P[2, 2]))
    return np.array(out)
fig, axs = plt.subplots(1, 2, figsize=(9, 3.6))
for j, s in enumerate(["GCAG", "GISTEMP"]):
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]; n = len(ys)
    obs = tstats(v[None, :], ys)[:, 0]; N += len(breaks)
    line = np.polyfit(ys, v, 1); fit = np.polyval(line, ys); res = v - fit; sig = res.std(ddof=2)
    print("==", s, "observed max t", round(float(obs.max()), 2), "; t profile min and max over break years 2006 to 2018:", round(float(obs[6:].min()), 2), round(float(obs[6:].max()), 2))
    def report(name, mx):
        global N
        p = float((mx >= obs.max()).mean()); se = (p * (1 - p) / S) ** .5; N += 1
        print(f"  {name}: share of {S} draws with scan max t at or above observed {p:.3f} (Monte Carlo se {se:.3f}); 95th percentile of null max t {np.percentile(mx, 95):.2f}")
        return mx
    for rho in (0.2, 0.4, 0.6):
        e = rng.standard_normal((S, n)); x = np.zeros_like(e); x[:, 0] = e[:, 0]
        for i in range(1, n): x[:, i] = rho * x[:, i - 1] + np.sqrt(1 - rho ** 2) * e[:, i]
        mx = report(f"AR(1) noise rho {rho}, sd {sig:.3f} C", tstats(fit[None, :] + sig * x, ys).max(0))
    L = 5; nb = int(np.ceil(n / L)); Yb = np.empty((S, n))
    st = rng.integers(0, n - L + 1, (S, nb))
    for i in range(S): Yb[i] = fit + np.concatenate([res[a:a + L] for a in st[i]])[:n]
    mxb = report("moving block bootstrap of the straight line residuals, block 5 years", tstats(Yb, ys).max(0))
    axs[j].hist(mxb, bins=60, color="lightgrey"); axs[j].axvline(obs.max(), c="r"); axs[j].set_title(s + ": null of the largest t (block bootstrap), observed in red"); axs[j].set_title(s + ": largest t under null; observed in red", fontsize=8)
    axs[j].set_xlabel("largest t over break years 2000 to 2018")
os.makedirs("figures", exist_ok=True); fig.tight_layout(); fig.savefig("figures/scan-null-v2.png", dpi=110)
print("comparisons:", N)
