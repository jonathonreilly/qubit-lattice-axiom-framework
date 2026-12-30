"""AV291 finite diagnostics, not Wilson measurements. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product


def angular():
    # The tangent covers all of [0,1/2] by the concavity proved in the note.
    t = F(233, 500)
    q = 1 - 2*t*t
    slope = 1 - 4*t**3*(1-t*t)/q**2
    value = t - t**4/q
    assert slope > 0
    assert value + slope*(F(1, 2)-t) < F(23, 60)
    assert value > F(3, 8)  # too small for this construction
    for j in range(501):
        w = F(j, 1000)
        q = 1 - 2*w*w
        ct = w/q
        assert 0 <= ct <= 1
        exponent = w*(1-ct)+(1+q*(2*ct*ct-1))/4
        assert exponent == w - w**4/q
        assert exponent <= value+slope*(w-t)
        if j == 466:
            assert exponent+w*(1-ct) > F(23, 60)  # paying both caps
        # Check angular feasibility via cos(A+B) <= cos(2 theta) if A+B<pi.
        for i in range(21):
            a, b = w*i/10, w*(20-i)/10
            p = (a+b)*(1-ct)/2
            if min(a, b) <= p/2 or p == 0:
                continue
            x, y = 1-p/a, 1-p/b
            if x+y <= 0:
                continue
            excess = x*y-(2*ct*ct-1)
            assert excess <= 0 or excess**2 <= (1-x*x)*(1-y*y)
    # Archimedes' strict bounds suffice for both UV exponents.
    blo = F(11, 3)/F(22, 7)**2
    bhi = F(11, 3)/F(223, 71)**2
    assert 6*F(23, 60)*bhi + F(14, 100) < 1 < 3*blo
    assert F(8, 3)*bhi < 1
    print("angle tangent, two-cap allocation, running, adverse exponents")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def spectral():
    # A posterior coordinate d and the full covariance pairing with u.
    levels = [F(1, 8), F(3, 4), F(3)]
    r, eta = F(1, 2), F(1, 5)
    energy = lambda a: sum(l*x*x for l, x in zip(levels, a))
    data = list(product([F(-1, 2), F(0), F(1, 2)], repeat=3))
    fail_low = fail_error = fail_gradient = False
    for d in data:
        if energy(d) > F(1, 2):
            continue
        k = sum(x*x for l, x in zip(levels, d) if l <= r)
        for u in data:
            lhs = dot(u, d)**2
            base = (1+eta)*k*dot(u, u)
            fail_low |= lhs > base
            for s in data:
                err = sum((x-y)**2 for x, y in zip(u, s))
                one = (1+1/eta)*err/r
                two = (1+1/eta)*energy(s)/r**2
                assert lhs <= base+one+two
                fail_error |= lhs > base+two
                fail_gradient |= lhs > base+one
    assert fail_low and fail_error and fail_gradient
    # Both filtering and the two payments matter.
    # Residual bracket: include time-dependent Young penalty in both rates.
    assert F(5, 8)-F(1, 4)-F(1, 12) == F(7, 24)
    assert F(5, 8)-F(1, 2)-F(1, 12) == F(1, 24)
    assert F(5, 8)-F(1, 2)-F(1, 6) < 0  # faster decay would lose it
    assert 1+51*(F(24,7)+24**2/2) < 15000
    # The entrance fee of a fixed Young slack grows linearly with T.
    for T in [100, 1000, 10000]:
        k = F(2, 3)
        assert k*F(T, 50) > k*F(12, 50)
        shift = F(1, 50)
        assert (k/(1+shift))*T < k*T-F(1,1)
    print("posterior spectral split and both omitted-cost failures")


def gaussian():
    # Conditional mean and residual from the 2x2 covariance at final precision T.
    for m in [2**k for k in (3, 6, 12, 24)]:
        T = F(m.bit_length()-1)
        for q in [1-F(1, m), 1-F(1, m*m)]:
            beta = T/4
            Vx = q/(beta*(1-q*q))
            v = (Vx+q*Vx)/2
            cov = [[v, v], [v, v+1/T]]
            residual = cov[0][0]-cov[0][1]**2/cov[1][1]
            assert residual/v == 1/(1+T*v)
            assert 1/(2*v) == beta*(1/q-1)
            for t in [F(0), 1/T, T/2, T]:
                z = v/(1+t*v)
                assert 1/(2*z) == beta*(1/q-1)+t/2
                # The variance identity from its difference quotient limit.
                h = F(1, 100)
                assert (z-v/(1+(t+h)*v))/h == z*z/(1+h*z)
            if q == 1-F(1, m):
                assert F(1, 2) <= m*residual/v < 1
                assert v > F(2, 3)
            else:
                assert m*residual/v < F(1, m)
    print("Gaussian posterior, first level, massive and collapsing scales")


def common_sign():
    # Distinct finite control. Two balanced sign sectors on cells, with a
    # product crossing. Sum by exact configurations, compare to factor masses.
    plus = lambda x: 4**sum(i > 0 for i in x)
    minus = lambda x: 4**sum(i < 0 for i in x)
    for n in [1, 3, 5, 7]:
        cells = list(product([-1, 1], repeat=n))
        one = [(1,), (-1,)]
        c = lambda x, y: F(1, 16)**sum(i != j for i, j in zip(x, y))
        A = sum(plus(x)*c(x, y)*plus(y) for x in one for y in one)
        J = sum(plus(x)*c(x, y)*minus(y) for x in one for y in one)
        assert J < A
        mass = loss = 0
        for x in cells:
            for y in cells:
                p = (plus(x)+minus(x))*c(x, y)*(plus(y)+minus(y))
                mass += p
                if sum(x)*sum(y) < 0:
                    loss += 2*p
        assert mass == 2*(A**n+J**n)
        assert 0 < loss < mass
        if n > 1:
            assert loss/mass < previous
        previous = loss/mass
    print("balanced sign: exact factorization and decreasing sign loss")


if __name__ == "__main__":
    angular()
    spectral()
    gaussian()
    common_sign()

