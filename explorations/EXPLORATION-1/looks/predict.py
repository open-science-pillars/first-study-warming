# /// script
# dependencies = ["numpy", "matplotlib"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
by = load(sys.argv[1])
N = 0
fig, ax = plt.subplots(2, 1, figsize=(7, 8))
for j, s in enumerate(["GCAG", "GISTEMP"]):
    ys, v = annual(by[s])
    A = seg(ys, v, 1970, 2010); B = seg(ys, v, 2011, 2025)
    la = lambda t: A["a"] + A["slope"] * (t - A["xm"]); lb = lambda t: B["a"] + B["slope"] * (t - B["xm"])
    print("==", s)
    print(f"line A (1970-2010): {10*A['slope']:.3f} C/decade; line B (2011-2025): {10*B['slope']:.3f} C/decade")
    for t in (2025.0, 2026.5, 2027.0, 2028.0):
        print(f"  at {t}: A {la(t):.3f} C, B {lb(t):.3f} C, B minus A {lb(t)-la(t):.3f} C")
    print("  annual means minus line A, 2011 to 2025:", " ".join(f"{int(y)}:{v[ys==y][0]-la(y):.2f}" for y in range(2011, 2026)))
    ra = v[(ys >= 1970) & (ys <= 2010)] - la(ys[(ys >= 1970) & (ys <= 2010)])
    print(f"  residual sd about line A over 1970-2010 (annual): {ra.std(ddof=2):.3f} C; mean annual residual about A over 2011-2025: {np.mean(v[ys>=2011]-la(ys[ys>=2011])):.3f} C; about B over 2011-2025: {np.mean(v[ys>=2011]-lb(ys[ys>=2011])):.3f} C")
    d = by[s]; keys = sorted(d)
    t = np.array([int(k[:4]) + (int(k[5:]) - 0.5) / 12 for k in keys]); y = np.array([d[k] for k in keys])
    # monthly scatter about the line, using each line, over 1970-2010 for A and 2011-2025 for B (monthly)
    ka = (t >= 1970) & (t < 2011); kb = (t >= 2011) & (t < 2026)
    sa = (y[ka] - la(t[ka])).std(); sb = (y[kb] - lb(t[kb])).std()
    r1 = lambda r: r[1:] @ r[:-1] / (r @ r)
    print(f"  monthly sd about A over 1970-2010 {sa:.3f} C (lag-1 {r1(y[ka]-la(t[ka])-(y[ka]-la(t[ka])).mean()):.2f}); about B over 2011-2025 {sb:.3f} C (lag-1 {r1(y[kb]-lb(t[kb])-(y[kb]-lb(t[kb])).mean()):.2f}); N months {ka.sum()} and {kb.sum()}")
    k26 = t >= 2026
    if k26.any():
        print(f"  months of the last partial year in the file: {k26.sum()}; mean minus A {np.mean(y[k26]-la(t[k26])):.3f} C; mean minus B {np.mean(y[k26]-lb(t[k26])):.3f} C (working data, already public, not a check)")
    N += 8
    # separation: months needed. B minus A at mid 2027 relative to sd of a k-month mean with AR(1) noise
    for k in (6, 12, 24):
        for rho in (0.64, 0.8):
            neff = k * (1 - rho) / (1 + rho)
            se = sb / np.sqrt(max(neff, 1)); gap = lb(2027.0) - la(2027.0)
            print(f"  mean of {k} new months: neff {neff:.1f} (monthly rho {rho}), se of the mean about {se:.3f} C against gap B minus A near 2027 of {gap:.3f} C, ratio {gap/se:.2f}")
    N += 6
    ax[j].plot(t, y, lw=.6, c="grey"); tt = np.linspace(1970, 2028, 50)
    ax[j].plot(tt, la(tt), label="line A: 1970-2010 carried forward"); ax[j].plot(tt, lb(tt), label="line B: 2011-2025 carried forward")
    ax[j].set_title(s); ax[j].legend(fontsize=7); ax[j].set_ylabel("anomaly, C (own baseline)")
os.makedirs("figures", exist_ok=True); fig.tight_layout(); fig.savefig("figures/two-lines.png", dpi=110)
print("comparisons:", N)
