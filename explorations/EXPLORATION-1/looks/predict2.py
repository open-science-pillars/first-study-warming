# /// script
# dependencies = ["numpy", "scipy", "matplotlib"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
by = load(sys.argv[1]); N = 0
fig, axs = plt.subplots(2, 1, figsize=(7, 8))
def fitseg(ys, v, a, b):
    m = (ys >= a) & (ys <= b); x = ys[m] + 0.5   # mid year placement
    r = ols(x.astype(float), v[m])
    return r
for j, s in enumerate(["GCAG", "GISTEMP"]):
    ys, v = annual(by[s]); d = by[s]; keys = sorted(d)
    t = np.array([int(k[:4]) + (int(k[5:]) - 0.5) / 12 for k in keys]); y = np.array([d[k] for k in keys])
    A = fitseg(ys, v, 1970, 2010); B = fitseg(ys, v, 2011, 2025)
    def line(R, tt): return R["a"] + R["slope"] * (tt - R["xm"])
    print("==", s, "annual means placed at year plus one half")
    for nm, R, (a, b) in (("A", A, (1970, 2011)), ("B", B, (2011, 2026))):
        k = (t >= a) & (t < b); res = y[k] - line(R, t[k])
        N += 1
        print(f"  line {nm}: slope {10*R['slope']:.3f} C/decade; mean of monthly values minus line over its own fitting span {res.mean():.3f} C (should be near zero); monthly sd {res.std():.3f}; monthly lag-1 {np.corrcoef(res[1:], res[:-1])[0,1]:.2f}")
    rA = np.corrcoef((y - line(A, t))[(t >= 1970) & (t < 2011)][1:], (y - line(A, t))[(t >= 1970) & (t < 2011)][:-1])[0, 1]
    rB = np.corrcoef((y - line(B, t))[(t >= 2011) & (t < 2026)][1:], (y - line(B, t))[(t >= 2011) & (t < 2026)][:-1])[0, 1]
    sdB = (y - line(B, t))[(t >= 2011) & (t < 2026)].std()
    # uncertainty of each line at a time tt: level at its centre and slope, first order annual noise, t quantile on neff - 2
    def line_se(R, tt, rho):
        n = R["n"]; res = R["resid"]; sd = np.sqrt(res @ res / (n - 2))
        neff = max(3.0, n * (1 - rho) / (1 + rho)); q = stats.t.ppf(0.975, max(neff - 2, 1))
        sxx = n * 0  # recompute sxx from n: x is consecutive years
        sxx = n * (n ** 2 - 1) / 12.0
        se_level = sd / np.sqrt(neff); se_slope = sd / np.sqrt(sxx) * np.sqrt(n / neff)
        return np.sqrt(se_level ** 2 + (se_slope * (tt - R["xm"])) ** 2), neff, q, se_slope
    mid = 2027.0
    for rho in (0.3, 0.5):
        sA, nA, qA, ssA = line_se(A, mid, rho); sB, nB, qB, ssB = line_se(B, mid, rho)
        N += 2
        print(f"  annual rho {rho}: line A at {mid}: {line(A, mid):.3f} C, se {sA:.3f} (slope se {10*ssA:.3f} C/decade, neff {nA:.1f}, t quantile {qA:.2f}); line B: {line(B, mid):.3f} C, se {sB:.3f} (slope se {10*ssB:.3f} C/decade, neff {nB:.1f}, t quantile {qB:.2f}); gap B minus A {line(B, mid)-line(A, mid):.3f} C")
    # the rule: new months mean m against the midpoint of the lines
    sA, _, _, _ = line_se(A, mid, 0.5); sB, _, _, _ = line_se(B, mid, 0.5)
    gap = line(B, mid) - line(A, mid); seM = 0.5 * np.hypot(sA, sB)
    print(f"  midpoint offset (difference that matters) {gap/2:.3f} C; se of the midpoint with annual rho 0.5 {seM:.3f} C")
    for rho in (0.65, 0.75, 0.85):
        row = []
        for k in (12, 18, 24, 36, 48, 60, 120):
            neff = k * (1 - rho) / (1 + rho); se_m = sdB / np.sqrt(max(neff, 1)); tot = np.hypot(se_m, seM)
            row.append(f"{k} months: half width of 95% on mean minus midpoint {1.96*tot:.3f}")
        N += 7
        print(f"  monthly rho {rho}: " + "; ".join(row))
        # months needed for months exactly on line B to support
        need = None
        for k in range(6, 241):
            neff = k * (1 - rho) / (1 + rho); tot = np.hypot(sdB / np.sqrt(max(neff, 1)), seM)
            if gap / 2 > 1.96 * tot: need = k; break
        print(f"    fewest months for which a mean exactly on line B would be supported: {need}")
    k26 = t >= 2026
    mm = y[k26].mean() - (line(A, t[k26]).mean() + line(B, t[k26]).mean()) / 2
    print(f"  working data, already public, not a check: {k26.sum()} months of the last partial year; mean minus line A {np.mean(y[k26]-line(A,t[k26])):.3f} C; mean minus line B {np.mean(y[k26]-line(B,t[k26])):.3f} C; mean minus midpoint {mm:.3f} C")
    N += 3
    tt = np.linspace(2000, 2029, 80); sel = t >= 2000
    ax = axs[j]; ax.plot(t[sel], y[sel], lw=.7, c="grey", label="monthly")
    for nm, R, col in (("A: 1970 to 2010 line", A, "tab:blue"), ("B: 2011 to 2025 line", B, "tab:red")):
        ax.plot(tt, line(R, tt), c=col, label=nm)
        se = np.array([line_se(R, x, 0.5)[0] for x in tt]); ax.fill_between(tt, line(R, tt) - 1.96 * se, line(R, tt) + 1.96 * se, color=col, alpha=.15)
    ax.set_title(s + ": bands are 95 percent for the line only"); ax.set_ylabel("anomaly, C (own baseline)"); ax.legend(fontsize=7)
os.makedirs("figures", exist_ok=True); fig.tight_layout(); fig.savefig("figures/two-lines-v2.png", dpi=110)
print("comparisons:", N)
