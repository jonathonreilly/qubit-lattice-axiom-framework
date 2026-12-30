"""RS302. Rational controls for the balanced tensor and signed products."""
from fractions import Fraction as F
from itertools import product
from math import prod


def matrix(fn):
    return [[fn(i, j) for j in range(2)] for i in range(2)]


def trace_product(mats):
    a = [[F(1), F(0)], [F(0), F(1)]]
    for b in mats:
        a = matrix(lambda i, j: sum(a[i][l]*b[l][j] for l in range(2)))
    return a[0][0]+a[1][1]


def filtered(x):
    return x*(1-x**3)


def first(x, k):
    return x**k-filtered(x)**k


def run_case(rate, scale, k):
    # D=scale*T^2/||T||^2, simple top and nonuniform vacuum.
    v = (F(3,5), F(4,5))
    def kernel(a, b):
        return matrix(lambda i,j: (a-b)*v[i]*v[j]+b*(i == j))

    powers = [scale, scale*rate**2]
    z = sum(powers)
    D = kernel(*powers)
    mu = [D[i][i]/z for i in range(2)]
    x, y = map(filtered, powers)
    G = {h:kernel(x**h,y**h) for h in range(1,k+1)}
    # Matrix action of the squared kernel is G_h(i,j)^2 / mu_i.
    Q = {h:matrix(lambda i,j: G[h][i][j]**2/mu[i]) for h in G}
    assert sum(mu) == 1
    for h in G:
        for p in (1,2,3,4):
            assert trace_product([Q[h]]*p) <= z**p*(x**((2*h-1)*p)+y**((2*h-1)*p))
    Zf = x**k+y**k
    n = 2
    second = F(0)
    for shared in product((0,1), repeat=k):
        idx = [i for i,b in enumerate(shared) if b]
        l = len(idx)
        if l == 0:
            val = Zf**2
        else:
            gaps = [j-i for i,j in zip(idx,idx[1:]+[idx[0]+k])]
            val = trace_product([Q[h] for h in gaps])
            assert val <= z**l*(x**(2*k-l)+y**(2*k-l))
            assert val <= z**l*F(1,2)**(k-l)*Zf
        second += val*F(1,n)**l*F(n-1,n)**(k-l)
    assert second-Zf**2 <= Zf*((F(1,2)+z/n)**k-F(1,2)**k)
    if k == 3:
        # Sum all 64 validation lists without the overlap calculation.
        # The closed cycle removes the square roots of the two end masses.
        mean = ms = F(0)
        for pins in product((0,1), repeat=k*n):
            prob = prod(mu[i] for i in pins)
            circles = []
            for choice in product(range(n), repeat=k):
                word = [pins[n*j+i] for j,i in enumerate(choice)]
                circles.append(prod(G[1][i][j]/mu[i] for i,j in zip(word, word[1:]+word[:1])))
            read = sum(circles)/n**k
            mean += prob*read
            ms += prob*read**2
        assert mean == Zf and ms == second
    # Test the stronger incorrect exponent 2h in place of 2h-1.
    return trace_product([Q[1]]) > z*(x**2+y**2), G[1][0][1] < 0


def scale_checks():
    # A single degree-zero training pin gives a nontrivial divisor.
    k, delta, r, lam = 4, F(1,12), F(1,16), F(7,3)
    c = 1-delta/k
    topmass = F(9,25)
    diag = lambda h: lam**h*(topmass+(1-topmass)*r**h)
    L = diag(4)/diag(2)
    theta = L/lam**2
    scale = c/theta
    assert c < theta < 1 and c < scale < 1
    assert diag(2)/(L/c)-diag(8)/(L/c)**4 == (
        topmass*filtered(scale)+(1-topmass)*filtered(scale*r**2))
    assert first(c,k) < first(scale,k)
    for k in (3,4,9,16):
        c = 1-delta/k
        for j in range(1,41):
            x = F(j,40)
            assert first(c*x,k) >= c**(k+3)*first(x,k)
            assert first(x,k)**3 <= k*x**(3*(k+1))
            assert first(x,k)+filtered(x)**k == x**k
    assert (1-F(1,8))**8 < F(1,2)
    assert (1-F(1,64))**8 > F(7,8)


if __name__ == "__main__":
    tests = [run_case(r, u, k) for r in (F(1,8),F(1,2),F(4,5))
             for u in (F(1),F(19,20)) for k in (3,4,6)]
    assert any(x for x,_ in tests) and any(y for _,y in tests)
    scale_checks()
    print("RS302 exact tensor, signed overlap, calibration and mutation checks passed")



def test_linear():
    from math import comb
    from fractions import Fraction as F
    # Choose odd t with k^2 <= (8/3)^t, so t >= 2 log k.
    for k, t in ((16,7),(64,9),(256,13)):
        assert k*k <= F(8,3)**t and t <= k
        c = 1-F(1,20*k)
        def tail(x):
            return sum(comb(t,j)*x**j*(1-x)**(t-j) for j in range(t//2+1,t+1))
        for i in range(1,33):
            x = F(i,32)
            assert x*(1-tail(x)) <= F(1,2)
            assert tail(c*x) >= c**t*tail(x)
            assert min(1,k*tail(x)) <= 11*x
    # Quantitative overlap saving for g = k/16.
    for k,g in ((256,16),(512,32),(1024,64)):
        assert (1+2*g)**g * F(4,3)**k <= 2**k


if __name__ == "__main__":
    test_linear()
    print("RS302 linear count filter and grouped overlap checks passed")
