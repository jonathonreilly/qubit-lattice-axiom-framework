"""AC240 exact scalar and finite-channel tests. Python 3, standard library."""
from fractions import Fraction as Q
from itertools import product


def resolvent_cost():
    for B, y in product([Q(1, 50), Q(1, 3), Q(2), Q(10**6)],
                        [Q(0), Q(1, 8), Q(1), Q(30), Q(10**9)]):
        r = 1 / (1+B)
        lhs = r*r*y + (1+B*r)**2
        diff = ((1+2*B)*(1+r*y)**2 - (1+y)*lhs)*(1+B)**2
        assert diff == B**2*(1+2*B) + 2*B*y*(1+y) >= 0
    # Reusing the unscaled trial r=1 loses the claimed linear bound.
    B, y = Q(3), Q(1, 4)
    assert (1+y)*(y+(1+B)**2) > (1+2*B)*(1+y)**2


def oscillator():
    a = Q(1, 2)
    for m, L, b in product([7, 127, 10**6], [1, 13, 10**5], [1, 7, 10**9]):
        r = Q(m*L, m*L+1)
        inv = 1/r-r
        wh = 1-r*r
        kh = inv+2*r
        kw = inv + 4*(1-r)**2/(2*r+b)
        kz = inv + (2*r+b)**2/(2*r+b)
        v = 1/inv
        # Schur residual after regressing on noisy acceleration
        obs = 4*(1-r)**2*v+2*r+b
        cov = 2*(r-1)*v
        assert v-cov**2/obs == 1/kw
        dh, dw, dz = [a*inv/(1+a*k) for k in (kh, kw, kz)]
        assert dh/(1+4*a/b) <= dw <= (1+2*a*(2+b))*dz
        assert dz <= dh <= wh
        assert Q(1, 4*L) <= m*dh <= m*dw <= Q(2, L)
        assert wh*m <= Q(2, L)


def finite_simulation():
    # Binary side signal. Exact arbitrarily small entry and a failed symbol.
    # A list with different empirical likelihood normalization on the two rows.
    p = Q(1, 2**90)
    pi = (1-p, p)
    f = (Q(0), Q(2**45))
    assert sum(w*x*x for w, x in zip(pi, f)) == 1
    weights = ((Q(1, 5), Q(7, 10)), (Q(9, 10), Q(3, 10)))
    decoder = ((Q(1, 10), Q(7, 10)), (Q(1, 2), Q(1, 4)))
    trial = ((Q(2), Q(-3)), (Q(1), Q(2)))
    deriv = ((Q(2), Q(1, 2)), (Q(5), Q(-4)))
    target = ((Q(1, 2), Q(1, 2)), (Q(1, 4), Q(3, 4)))
    violated = False
    for i in range(2):
        pr = [v/max(1, sum(weights[i])) for v in weights[i]]
        out = [sum(pr[j]*decoder[j][k] for j in range(2)) for k in range(2)]
        fail = 1-sum(out)
        assert fail > 0
        assert all(a <= b for a, b in zip(out, target[i]))
        true = (1-sum(pr))*f[i]**2
        for j in range(2):
            avg = sum(decoder[j][k]*trial[i][k] for k in range(2))
            grad = sum(decoder[j][k]*deriv[i][k] for k in range(2))
            true += pr[j]*((f[i]-avg)**2+grad**2/2)
        cost = [(f[i]-trial[i][k])**2+deriv[i][k]**2/2 for k in range(2)]
        raw = sum(out[k]*cost[k] for k in range(2))
        assert true <= raw+fail*f[i]**2
        assert raw <= sum(target[i][k]*cost[k] for k in range(2))
        violated |= true > raw
    assert violated
    # A rare-label-only error has tiny probability but full squared input price.
    assert pi[1]*f[1]**2 == 1 > p


def concentration():
    # Exponent arithmetic in the Hoeffding/net and alphabet estimates.
    assert 80-2*4-2*24 == 24
    assert 4-3 == 1 and 4*80 < 400
    assert Q(10, 100)*2 < Q(1, 2)
    assert Q(1, 2)*(8-Q(1, 2))**2 > 20
    assert Q((16-3)**2, 8) > 20


if __name__ == "__main__":
    resolvent_cost()
    oscillator()
    finite_simulation()
    concentration()
    print("AC240 exact checks passed: price, Gaussian controls, rare failure, decoder and exponents")
