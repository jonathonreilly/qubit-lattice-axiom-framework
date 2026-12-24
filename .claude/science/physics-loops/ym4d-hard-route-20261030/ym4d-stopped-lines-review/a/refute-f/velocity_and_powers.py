# (1) Free gapless mode with velocity v: Pi = pi^2/(90 v^3).  Shows which input excludes a tiny Pi without a gap.
# (2) Power counting of D (2018) on the free massless scalar with unit speed.
import math
def Pi_v(v, n=20000, Q=60.0):
    # t=1: -(1/(2 pi^2)) int k^2 log(1-exp(-v k)) dk
    h = Q/v/n; s = 0.0
    for i in range(1, n+1):
        k = i*h
        w = 1 if i == n else (4 if i % 2 else 2)
        s += w*(-k*k*math.log(-math.expm1(-v*k)))
    return s*h/3/(2*math.pi**2)
print("free gapless scalar with omega = v|k|:  Pi(t) for every t")
for v in (0.5, 1, 2, 5, 10, 100):
    print("  v=%6.1f  Pi=%.4e   pi^2/(90 v^3)=%.4e" % (v, Pi_v(v), math.pi**2/90/v**3))
# (2) low-energy masses for bilinears of a free massless field: mass of the vacuum vector in 0<E<=h
# T_00: two-particle states, |<pq|T00|0>|^2 ~ (E_p E_q + p.q)^2 ; d3p/2E d3q/2E
def mass(h, amp, n=24):
    # Monte-Carlo free: use scaling exactly: mass(h) = h^(2*deg+4) * const ; compute const by crude grid
    tot = 0.0
    for i in range(n):
        for j in range(n):
            p = (i+.5)/n; q = (j+.5)/n
            if p+q > 1: continue
            for k in range(n):
                c = -1+2*(k+.5)/n
                tot += (p*p*q*q/(4*p*q))*amp(p, q, c)**2*(2/n)/(n*n)
    return tot
a00 = lambda p, q, c: p*q*(1+c)
print("\nT00 on the vacuum of a free massless scalar: amplitude of degree 2, so nu(0,h] = const*h^8, const ~ %.3g" % mass(1, a00))
print("D (2008) only claims nu(0,h] <= C h^6, D (2012) only o(h^2); the charge multiplier costs R^4 (D 31526).")
for R in (10, 100, 1000):
    print("  R=%5d: R^4 * sqrt(R^-6) * sqrt(R^-2) = %.2f  (borderline; D's o() in (2012) makes it vanish);  free field: R^4*R^-4*R^-4 = %.1e" % (R, R**4*R**-3.0*R**-1.0, float(R)**-4))
