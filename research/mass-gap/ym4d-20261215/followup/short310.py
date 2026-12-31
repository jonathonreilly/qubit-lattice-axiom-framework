"""UC310. Two-state rational controls and a failed rare-sector shortcut."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

idx = (0, 1)
pairs = list(product(idx, repeat=2))


def trial(r, c, s):
    assert c*c + s*s == 1
    t, d, M = 10, 3, 7
    omega = (c, s)

    def R(n, x, y):
        h = r**n
        return (1-h)*omega[x]*omega[y] + int(x == y)*h

    def root(q):
        n = 10**20
        w = F(isqrt((q*n*n).numerator // (q*n*n).denominator), n)
        assert w*w <= q < (w+F(1,n))**2
        return w

    # Tilted reference from one fixed bridge. The 1/q factor is necessary.
    lag = 3
    q = [R(lag, 0, i)**2/R(2*lag, 0, 0) for i in idx]
    assert sum(q) == 1
    cap = R(lag, 0, 0)*R(lag, 1, 1)/R(lag, 0, 1)**2
    for x, y in pairs:
        h = [R(lag, x, i)*R(lag, i, y)/(q[i]*R(2*lag, x, y)) for i in idx]
        assert sum(q[i]*h[i] for i in idx) == 1
        assert max(h) <= cap**2 * min(h)
        assert sum(q[i]**2*h[i] for i in idx) < 1
    envelope = sum(max(R(lag,x,i)*R(lag,i,y)/R(2*lag,x,y)
                       for x,y in pairs) for i in idx)
    assert (1+r**lag)**2/(1+r**(2*lag)) <= envelope <= cap
    # Uniform two-point reference. Group identical sampled rows.
    mult = (51, 49)
    b = F(50, 49)
    L = {}
    for x, y in pairs:
        B = [F(mult[i], 50)*R(1,x,i)*R(1,i,y) for i in idx]
        S = sum(B)/R(2,x,y)
        assert 1/b <= S <= b
        for i in idx:
            L[i,x,y] = B[i]/S
        assert sum(L[i,x,y] for i in idx) == R(2,x,y)
    p = {}
    for i, j in pairs:
        p[i,j] = sum(L[i,x,y]*R(d,y,z)*L[j,z,w]*R(d,w,x)
                     for x,y,z,w in product(idx, repeat=4))/(1+r**t)
        proxy = F(mult[i]*mult[j], 2500)*R(t//2,i,j)**2/(1+r**t)
        assert proxy/b**2 <= p[i,j] <= proxy*b**2
    assert sum(p.values()) == 1
    A = sum(root(p[i,j]*p[k,l]*p[i,l]*p[k,j])
            for i,j,k,l in product(idx, repeat=4))
    purity = (1+r**(2*t))/(1+r**t)**2
    assert purity/b**8 <= A and A+F(16,10**20) <= purity*b**8
    f = (s/c, -c/s)
    assert sum(omega[x]**2*f[x]**2 for x in idx) == 1
    assert sum(omega[x]**2*f[x] for x in idx) == 0
    loss = 0
    for i in idx:
        a = [sum(omega[x]*L[i,x,y]*omega[y] for y in idx) for x in idx]
        loss += r**(2*M)*a[0]*a[1]*(f[0]-f[1])**2/sum(a)
    assert loss <= b**2*r**(2*M)*(1-r*r) <= b**2*(1-r**(2*M))/M
    # C has grouped weights; B = R diag(multiplicity/50) R has
    # the same nonzero eigenvalues without square roots in its entries.
    def entry(x, y):
        return sum(F(mult[i], 50)*R(1,x,i)*R(1,i,y) for i in idx)
    tr = entry(0,0)+entry(1,1)
    det = entry(0,0)*entry(1,1)-entry(0,1)**2
    assert det == r*r*F(mult[0]*mult[1], 2500)
    lo = (tr+root(tr*tr-4*det))/2
    hi = lo + F(1, 10**20)
    assert 1/b <= lo <= hi <= b
    gam_lo, gam_hi = det/hi**2, det/lo**2
    assert r*r-2*(b-1) <= gam_lo <= gam_hi <= r*r+2*(b-1)
    for n in range(1, 12):
        assert ((1+r**(2*n))/b**(2*n) <= 1+gam_lo**n
                <= 1+gam_hi**n <= (1+r**(2*n))*b**(2*n))
    if r > F(99,100):
        assert purity < F(41,50)
        # Repeating only the common label makes the entire report constant.
        wrong_S = 2*R(1,0,1)**2/R(2,0,0)
        assert wrong_S < 1/b and 1 > purity*b**8
        assert r**(2*M) > b**2*(1-r**(2*M))/M
    else:
        assert purity > F(41,50)


trial(F(1,2), F(3,5), F(4,5))
trial(F(9999,10000), F(60,901), F(899,901))
assert 4*4 + 2 == 18  # four spatial incidences, two temporal
assert F(6*6,100) + F(1,2) < 1
print("UC310 uniform list, double circle, spectrum, late loss and bad list passed")
