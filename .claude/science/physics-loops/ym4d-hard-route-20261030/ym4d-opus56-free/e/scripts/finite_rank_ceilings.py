# Elementary symmetric functions e_{m+1}(w) of the normalised weights
#   w_i = lambda_i(B)^n / Z(n;B),  B = (2n)^3,
# for scale-invariant gapless torus data.  Such a value is a ceiling for any
# threshold eta_m in a criterion "e_{m+1}(w) <= eta_m implies a gap".
# Datum 1: free Weyl fermion, antiperiodic in all directions (Proposition W).
#   Tr e^{-tH}/vac = prod_k (1+exp(-t w_k))^2, w_k = 2 pi |k+1/2|/L.
# Datum 2: free photon without zero modes (NOT a torus datum of the compact theory; guide only)
#   Tr = prod_{k != 0} (1-exp(-t w_k))^{-2}, w_k = 2 pi |k|/L.
# Everything in units L = 2n = 1, t = n = 1/2 (aspect r = 2) or t = 1/r.
from math import pi, sqrt, exp, log, factorial
from fractions import Fraction

def shells(half, cut):
    """list of (|k|, multiplicity) with k in Z^3 (+1/2 if half)"""
    d = {}
    R = int(cut) + 2
    for a in range(-R, R+1):
        for b in range(-R, R+1):
            for c in range(-R, R+1):
                x = (2*a+half)**2 + (2*b+half)**2 + (2*c+half)**2
                if x == 0: continue
                if x <= 4*cut*cut:
                    d[x] = d.get(x, 0) + 1
    return [(sqrt(x)/2, m) for x, m in sorted(d.items())]

W = shells(1, 14)
P = shells(0, 14)

def logZ(kind, t):
    s = 0.0
    if kind == 'weyl':
        for k, m in W:
            s += 2*m*log1p(exp(-t*2*pi*k))
    else:
        for k, m in P:
            s += -2*m*log1p(-exp(-t*2*pi*k))
    return s
from math import log1p

def elem(kind, t, jmax):
    # power sums of normalised weights
    F1 = logZ(kind, t)
    p = [None] + [exp(logZ(kind, j*t) - j*F1) for j in range(1, jmax+1)]
    e = [1.0]
    for l in range(1, jmax+1):
        s = 0.0
        for j in range(1, l+1):
            s += (-1)**(j-1)*e[l-j]*p[j]
        e.append(s/l)
    return e, p, F1

if __name__ == '__main__':
    for r in (2.0, 1.5, 1.0):
        for kind in ('weyl', 'photon'):
            e, p, F1 = elem(kind, 1/r, 12)
            print('aspect', r, kind, 'log N = %.5f' % F1, 'purity = %.5f' % p[2])
            print('   m : e_{m+1}(w)   (m+1)! e_{m+1} = prob. that m+1 draws are all different')
            for m in (1, 2, 3, 4, 6, 8, 10):
                print('  %2d : %.4e   %.4e' % (m, e[m+1], factorial(m+1)*e[m+1]))
