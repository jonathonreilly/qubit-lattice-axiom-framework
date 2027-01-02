"""Guide (checker 2542): within-orbit moments of y with density y^a (y+2x)^a e^{-y}, y>0.
Criterion fixed before the run: for a in {3/2, 5/2} and x on a log grid, require
1+a <= Var y <= 1+2a (to 1e-9 relative) and x + E y > 1+2a; also check
Var y = n + a Cov(y,r), Cov = n(1-q) - 2xq. Floating point; guide only."""
from math import exp, log, fsum

def moments(a, x, n=200000, Y=80.0):
    # substitution y = u^2 to resolve the y^a endpoint; trapezoid in u
    U = Y**0.5; h = U/n
    s0=s1=s2=sr=syr=0.0
    acc = [[],[],[],[],[]]
    for j in range(1, n+1):
        u = j*h; y = u*u
        w = (0.5 if j == n else 1.0) * h * 2*u * exp(a*log(y) + a*log(y+2*x) - y)
        r = y/(y+2*x)
        acc[0].append(w); acc[1].append(w*y); acc[2].append(w*y*y); acc[3].append(w*r); acc[4].append(w*y*r)
    s0, s1, s2, sr, syr = (fsum(v) for v in acc)
    nmean = s1/s0; var = s2/s0 - nmean**2; q = sr/s0; cov = syr/s0 - nmean*q
    return nmean, var, q, cov

bad = 0
for a in (1.5, 2.5):
    for x in (1e-3, 1e-2, 0.1, 0.5, 1, 2, 5, 10, 50, 200, 1e3, 1e4):
        n_, v, q, c = moments(a, x)
        ok = (1+a)*(1-1e-9) <= v <= (1+2*a)*(1+1e-9) and x + n_ > 1+2*a
        ok2 = abs(v - (n_ + a*c)) < 1e-6*v and abs(c - (n_*(1-q) - 2*x*q)) < 1e-6*max(1,abs(c))
        bad += (not ok) + (not ok2)
        print(f"a={a} x={x:<8g} n={n_:.6f} Var={v:.6f} [{1+a},{1+2*a}] x+n-(1+2a)={x+n_-(1+2*a):.3e} ok={ok} ids={ok2}")
print("violations", bad)
