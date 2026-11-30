# /// script
# dependencies = ["numpy"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
by = load(sys.argv[1])
rng = np.random.default_rng(20261127)
S = 5000
def tstats(Y, ys, breaks):
    out = []
    for b in breaks:
        X = np.column_stack([np.ones_like(ys), ys - 1970, np.maximum(ys - b, 0)])
        P = np.linalg.inv(X.T @ X)
        B = Y @ X @ P            # S x 3 (P symmetric)
        R = Y - B @ X.T
        s2 = (R ** 2).sum(1) / (len(ys) - 3)
        out.append(B[:, 2] / np.sqrt(s2 * P[2, 2]))
    return np.array(out)       # breaks x S
breaks = list(range(2000, 2019))
N = 0
for s in ["GCAG", "GISTEMP"]:
    ys, v = annual(by[s]); m = ys >= 1970; ys, v = ys[m].astype(float), v[m]
    obs = tstats(v[None, :], ys, breaks)[:, 0]
    imax = int(np.argmax(obs)); N += len(breaks)
    line = np.polyfit(ys, v, 1); res = v - np.polyval(line, ys)
    sig = res.std(ddof=2)
    rho_all = float(res[1:] @ res[:-1] / (res @ res))
    m2 = ys <= 2010; l2 = np.polyfit(ys[m2], v[m2], 1); r2 = v[m2] - np.polyval(l2, ys[m2])
    rho_pre = float(r2[1:] @ r2[:-1] / (r2 @ r2))
    print("==", s, "observed max t", round(float(obs.max()), 2), "at break", breaks[imax], "; t at break 2010:", round(float(obs[breaks.index(2010)]), 2), "; t at break 2015:", round(float(obs[breaks.index(2015)]), 2))
    for name, rho in [("rho from straight line residuals 1970 to 2025", rho_all), ("rho from 1970 to 2010 residuals", rho_pre)]:
        # AR(1) noise with the stationary sd equal to the residual sd of the line
        e = rng.standard_normal((S, len(ys)))
        x = np.zeros_like(e); x[:, 0] = e[:, 0]
        for i in range(1, len(ys)): x[:, i] = rho * x[:, i - 1] + np.sqrt(1 - rho ** 2) * e[:, i]
        Y = np.polyval(line, ys)[None, :] + sig * x
        T = tstats(Y, ys, breaks)
        mx = T.max(0); N += 1
        p_max = float((mx >= obs.max()).mean()); p_2010 = float((T[breaks.index(2010)] >= obs[breaks.index(2010)]).mean())
        p_2015 = float((T[breaks.index(2015)] >= obs[breaks.index(2015)]).mean())
        print(f"  null: straight line plus AR(1), {name} = {rho:.2f}, sd {sig:.3f} C, {S} draws")
        print(f"  share of null draws with scan max t at or above observed {obs.max():.2f}: {p_max:.4f}; fixed break 2010 one sided share {p_2010:.4f}; fixed break 2015 share {p_2015:.4f}; 95th percentile of null max t {np.percentile(mx, 95):.2f}")
        N += 2
print("comparisons:", N)
