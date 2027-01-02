# Guide only. Free massive lattice scalar in 4D (a positive-transfer Gaussian model, neutral,
# with momentum multiplicities). a_i(x) = sum_{transverse k} log((1+e^{-x_i th})/(1-e^{-x_i th})),
# cosh th = 1 + (m^2 + lambda_perp)/2. A(x) = 8a_1(x)+4a_2(D_1x)+2a_3(D_2D_1x)+a_4(D_3D_2D_1x).
import numpy as np, itertools
def a(x, i, m):
    perp = [x[c] for c in range(4) if c != i]
    lam = 0.0
    grids = np.meshgrid(*[4*np.sin(np.pi*np.arange(n)/n)**2 for n in perp], indexing='ij')
    lam = sum(grids)
    th = np.arccosh(1 + (m*m + lam)/2)
    e = np.exp(-x[i]*th)
    return float(np.sum(np.log1p(e) - np.log1p(-e)))
def A(x, m):
    tot = 0.0; y = list(x)
    for k in range(4):
        tot += 2**(3-k) * a(tuple(y), k, m); y[k] *= 2
    return tot
worst = 0; n = 0; rows = []
for m in [0.2, 0.3, 0.5, 0.8, 1.0, 1.5, 2.0, 3.0]:
    for x in [(D,)*4 for D in range(3, 17)] + [(3,4,5,6), (4,4,4,12), (5,5,8,8), (3,3,3,9), (6,6,6,3)]:
        s = A(x, m)
        if s <= 0.01:
            s2 = A(tuple(2*t for t in x), m); r = s2/(70*s*s); n += 1
            worst = max(worst, r); rows.append((m, x, s, s2, r))
print("cases with A<=1/100:", n, " max A(2x)/(70A^2) =", worst)
for row in sorted(rows, key=lambda t: -t[4])[:5]: print("m=%.2f x=%s A=%.3e A(2x)=%.3e ratio=%.3e" % row)
# smallest cube side entering s_0<=1/100 at each mass (entrance side in lattice units)
for m in [0.05, 0.1, 0.2, 0.5, 1.0]:
    D = next(D for D in range(3, 400) if A((D,)*4, m) <= 0.01)
    print("m=%.2f: first cube with s_0<=1/100 is D=%d, m*D=%.2f" % (m, D, m*D))
