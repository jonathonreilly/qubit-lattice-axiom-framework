"""Guide (row 2544): size of the UV limitation, INPUT line 317. a Psi(a,G) at the radiation reading (2^10, 10),
and along Y-independent samples close to it. Own Bessel integrals by quadrature in the rapidity variable."""
from mpmath import mp, mpf, cosh, exp, quad, inf, findroot, log
mp.dps = 25
Kb = lambda n, z: quad(lambda s: exp(-z*cosh(s))*cosh(n*s), [0, 1, 3, 8])
A = lambda m: 8*Kb(3, m)/Kb(3, 2*m)
B = lambda m: Kb(3, 4*m)/(8*Kb(3, 2*m))
y = lambda m: 6 + 2*m*Kb(2, 2*m)/Kb(3, 2*m)
def aPsi(a, G):
    f = lambda m: (A(m)-64)/(y(m)-6) - (a-64)/(G-6)
    lo, hi = mpf('0.5'), mpf(14)
    for _ in range(60):
        mid = (lo+hi)/2
        if f(mid) > 0: hi = mid
        else: lo = mid
    k = y(lo); q = (G-6)/(k-6); return a*((1-q)/64+q*B(lo)), q
for a, G in ((1024, 10), (1034, mpf('10.05')), (1100, mpf('10.3')), (1448, mpf('11.5'))):
    v, q = aPsi(mpf(a), mpf(G)); print(f"a={a} G={float(G):.2f}  a*Psi={float(v):.4f}  q={float(q):.4f}  one-step test (a*Psi<1): {v<1}")
