# Exact-rational intervals for the chain differences d_j (row 2146's transfer operator T).
# All quantities are positive and monotone in the r_n, so lower/upper runs give enclosures.
# Outward rounding on a 10^-P grid. Truncation N: lower run drops positive terms; upper run
# adds row 2146's operator error (j-1)*||T||^(j-2)*2*(N+2)^2*r_{N+1}^4 with ||T|| <= 101/100.
import sys
from fractions import Fraction as Fr
P = 10**140
def dn(x): return Fr((x.numerator*P)//x.denominator, P)
def up(x): return Fr(-((-x.numerator*P)//x.denominator), P)
def bessel(n, b, terms=70):
    # I_n(b) = sum_k (b/2)^(2k+n)/(k!(k+n)!) ; lower = partial sum, upper = partial + 2*next
    h = Fr(b)/2; s = Fr(0); t = h**n
    f = 1
    for i in range(1, n+1): f *= i
    t = t/f
    for k in range(terms):
        s += t
        t = t*h*h/((k+1)*(k+1+n))
    return s, s+2*t
def logiv(lo, hi):
    def at(z, m, upper):
        s = Fr(0); zz = z
        for i in range(m):
            s += zz/(2*i+1); zz = zz*z*z
        if upper: s += abs(zz)/(1-z*z)
        else: s -= abs(zz)/(1-z*z)
        return 2*s
    zl = (lo-1)/(lo+1); zh = (hi-1)/(hi+1)
    return dn(at(zl, 60, False)), up(at(zh, 60, True))
def run(b, N=14, J=8):
    I1 = bessel(1, b)
    rlo = [Fr(1)]+[dn(bessel(n+1, b)[0]/I1[1]) for n in range(1, N+2)]
    rhi = [Fr(1)]+[up(bessel(n+1, b)[1]/I1[0]) for n in range(1, N+2)]
    out = {}
    Z = {}
    for tag, r, rnd in (("lo", rlo, dn), ("hi", rhi, up)):
        M = [[sum((l+1)*r[l] for l in range(abs(n-m), n+m+1, 2) if l <= N) for m in range(N+1)] for n in range(N+1)]
        if tag == "hi":
            # entries with l > N dropped: add crude tail (l+1) r_l <= (N+2) r_{N+1} * count
            M = [[M[n][m] + sum((N+2)*r[N+1] for l in range(abs(n-m), n+m+1, 2) if l > N) for m in range(N+1)] for n in range(N+1)]
        v = [Fr(1)]+[Fr(0)]*N
        zs = [Fr(1), Fr(1)]
        for j in range(2, J+1):
            v = [rnd(r[n]**4*sum(v[m]*M[n][m] for m in range(N+1))) for n in range(N+1)]
            z = rnd(sum(v[n]*(n+1)*r[n] for n in range(N+1)))
            if tag == "hi":
                z += (j-1)*Fr(101,100)**(j-2)*2*(N+2)**2*r[N+1]**4
            zs.append(z)
        Z[tag] = zs
    r1 = (rlo[1], rhi[1])
    print("beta", b, "r1 in [%.12f, %.12f]" % (float(r1[0]), float(r1[1])))
    c = [logiv(Z["lo"][j], Z["hi"][j]) for j in range(J+1)]
    for j in range(2, J+1):
        lo = c[j][0]-2*c[j-1][1]+c[j-2][0]; hi = c[j][1]-2*c[j-1][0]+c[j-2][1]
        out[j] = (lo, hi)
        print(" d_%d in [%.8e, %.8e]  rank %d" % (j, float(lo), float(hi), 4*j))
    return out
if __name__ == "__main__":
    for b in (Fr(1), Fr(7,10)): run(b)
