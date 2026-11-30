# /// script
# dependencies = ["numpy"]
# ///
import sys
sys.path.insert(0, ".")
from common import *
by = load(sys.argv[1])
N = 0
for s in ["GCAG", "GISTEMP"]:
    ys, v = annual(by[s])
    last = int(ys[-1])
    print("==", s, "annual means, complete years", int(ys[0]), "to", last)
    base = seg(ys, v, 1970, 2010)
    print(f"1970-2010: slope {10*base['slope']:.3f} C/decade n={base['n']} se_ols {10*base['se_ols']:.3f} se_ar1 {10*base['se_ar']:.3f} se_nw {10*base['se_nw']:.3f} rho {base['rho']:.2f}")
    N += 1
    for a in (2010, 2011, 2013, 2015):
        r = seg(ys, v, a, last); N += 1
        d = r["slope"] - base["slope"]
        out = []
        for k in ("se_ols", "se_ar", "se_nw"):
            se = (r[k] ** 2 + base[k] ** 2) ** 0.5
            out.append(f"{k} diff {10*d:.3f} +- {10*1.96*se:.3f}")
        print(f"{a}-{last}: slope {10*r['slope']:.3f} C/decade n={r['n']} rho {r['rho']:.2f}; ratio to 1970-2010 {r['slope']/base['slope']:.2f}; " + "; ".join(out))
        N += 3
print("comparisons:", N)
