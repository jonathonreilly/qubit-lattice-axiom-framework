"""PS317. Exact comparisons of central and widened windows."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def test_transition(a, t, b, width):
    # Unit square root stationary vector proportional to (1,a).
    prob = (1/(1+a*a), a*a/(1+a*a))
    psi = (1, a)

    def r(i, j, n):
        p = psi[i]*psi[j]/(1+a*a)
        return p + t**n*((i == j)-p)

    def heat(n):
        return 1+t**n

    k = F(20)
    den = heat(b)**2
    total = affinity = clipped = odd_mean = odd_second = 0
    for i, j, z, w in product(range(2), repeat=4):
        u = r(i, z, b//2)*r(j, w, b//2)
        v = r(i, w, b//2)*r(j, z, b//2)
        h = lambda c: min(k, max(1/k, c))
        odd = (u*u-v*v)/(u*u+v*v)
        odd_mean += u*u*odd/den
        odd_second += u*u*odd**2/den
        total += u*u / den
        affinity += u*v / den
        clipped += u*u*h(v/u) / den
        assert h(v/u)*h(u/v) == 1
    assert total == 1
    assert odd_mean == odd_second
    assert 1-affinity <= odd_mean <= 2*(1-affinity)
    assert (odd_second >= 5*odd_mean**2) == (t == F(1, 2))
    assert affinity == heat(2*b)/den
    assert affinity <= clipped <= affinity + 1/k
    # Replacing the thermal measure by the stationary pair gives a different answer.
    if a < F(1, 100) and t > F(9, 10):
        assert clipped < F(85, 100)
        assert prob[1] < F(1, 10000)

    u = b//2-width
    # Preserve both end rows of each window. Compare to independent stationary paths.
    mass = var1 = var2 = 0
    for i,j,z,w in product(range(2), repeat=4):
        def density(l, h, n):
            return r(l,h,n)*(1+a*a)/(psi[l]*psi[h])
        base = (prob[i]*prob[j]*prob[z]*prob[w] *
                density(i,j,width)*density(z,w,width))
        k1 = density(j,z,u)
        k2 = density(w,i,u)
        mass += base*k1*k2
        var1 += base*(k1-1)**2
        var2 += base*(k2-1)**2
    assert mass == heat(b)
    assert var1 == var2 == heat(b-2*width)-1
    assert var1 > heat(b)-1


def massless():
    # pi < 22/7. A geometric upper for the Taylor tail gives exp(pi)<24.
    x = F(22, 7)
    assert sum(x**j/factorial(j) for j in range(14)) + (
        x**14/factorial(14))/(1-x/15) < 24
    assert F(23,25)**6 < F(61,100)
    assert 1-F(61,100)-F(1,20) > F(3,10)
    assert 1-F(15,100)-F(1,20)-F(40,10000) > F(79,100)


if __name__ == "__main__":
    for a, t in product((F(1),F(1,3),F(1,10**8)),(F(1,2), F(999,1000))):
        test_transition(a, t, 16, 4)
    massless()
    print("PS317 thermal affinity, clipping, window, rare state and massless tests passed")
