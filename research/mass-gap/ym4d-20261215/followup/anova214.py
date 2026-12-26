"""Finite controls for AV214, standard library, no Wilson endpoint estimate."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, exp, factorial, fsum, log2, pi, prod, sin


def binary_law(p):
    for x in product((0, 1), repeat=len(p)):
        yield x, prod(q if a else 1-q for a, q in zip(x, p))


def anonymous(p):
    # X0 uniform, hence 2 X0 - 1 spans the centered input.
    mass = [Q(0)]*(len(p)+1)
    corr = [Q(0)]*len(mass)
    for x, prob in binary_law(p):
        count = sum(x)
        mass[count] += prob
        corr[count] += (2*x[0]-1)*prob
    ratio = sum(b*b/a for a,b in zip(mass,corr))
    # Independent comparison from convolution of the decoy count laws.
    y = [Q(1)]
    for q in p[1:]:
        y = [(1-q)*a+q*b for a,b in zip(y+[0],[0]+y)]
    expected = sum((a-b)**2/(2*(a+b)) for a,b in zip(y+[0],[0]+y))
    assert expected == ratio
    total_var = sum(q*(1-q) for q in p)
    assert Q(1,4)/total_var <= ratio <= 1
    return ratio


def one_link():
    for n in (2,4,6,8):
        flat = [Q(1,2)]*(n+1)
        assert anonymous(flat) == Q(1,n+1)
        biased = [Q(1,2)] + [Q(1,128), Q(127,128)]*(n//2)
        assert anonymous(biased) > Q(3,4)


def components():
    # Exact Bernoulli orthogonal products. A function of count is symmetric.
    p = [Q(1,2), Q(1,3), Q(2,5), Q(4,5), Q(3,4), Q(1,7)]
    n = len(p)-1
    law = [(x,prob,(-2)**sum(x) + sum(x)**2) for x,prob in binary_law(p)]
    coeff, norm = {}, {}
    for size in range(n+2):
        for D in combinations(range(n+1),size):
            variance = prod(p[i]*(1-p[i]) for i in D)
            dot = sum(prob*f*prod(x[i]-p[i] for i in D) for x,prob,f in law)
            coeff[D] = dot/variance
            norm[D] = dot*dot/variance
    assert sum(norm.values()) == sum(prob*f*f for x,prob,f in law)
    s,t = [],[]
    for j in range(n+1):
        subsets = list(combinations(range(1,n+1),j))
        s.append(sum(norm[(0,)+J] for J in subsets))
        t.append(sum(norm[J] for J in subsets))
        if j == n:
            break
        for J in subsets:
            for i in set(range(1,n+1))-set(J):
                Ji = tuple(sorted(J+(i,)))
                assert coeff[(0,)+J]-coeff[Ji] == (p[i]-p[0])*coeff[(0,)+Ji]
    # Dropping the mixed term is invalid with unequal laws.
    assert coeff[(0,)] != coeff[(1,)]
    alpha = 1/min(q*(1-q) for q in p[1:])
    for j in range(n):
        assert s[j] <= (j+1)*alpha*(t[j+1]+2*s[j+1])


def iteration():
    for l in (1,2,4,8,16,32,256,4096):
        k = 8*(1+int(log2(l)))
        b = Q(1,2*k)
        B = l**3
        alpha = b/B
        for j in range(1,k+1):
            assert factorial(j)*b**(j-1) <= (k*b)**(j-1)
        assert factorial(k)*b**k <= alpha*B*k*Q(1,2)**(k-1)
        assert B*k*Q(1,2)**(k-1) <= Q(1,16)


def sphere():
    # Polar quadrature on S^3. For v=b e0 use the x1 coordinate.
    steps = 2048
    theta = [pi*(j+0.5)/steps for j in range(steps)]
    for k in (1,3,11,29):
        mass = fsum(k*(sin(t)/sin(t/k))**2 * sin(t/k)**2 for t in theta)
        assert abs(2*mass/(steps*k)-1) < 1e-12
        assert all((sin(t)/sin(t/k))**2 <= k**2+1e-12 for t in theta)
    for b in (1,4,16,64,256):
        w = [exp(b*(cos(t)-1))*sin(t)**2 for t in theta]
        mean = fsum(a*cos(t) for a,t in zip(w,theta))/fsum(w)
        var = fsum(a*sin(t)**2 for a,t in zip(w,theta))/(3*fsum(w))
        assert abs(b*var-mean) < 1e-12
        # n=b concentrated decoys. The invariant sum retains at least 1/5.
        assert 1/(1+4*b*var) > 1/5


if __name__ == '__main__':
    for test in (one_link, components, iteration, sphere):
        test()
        print(test.__name__, 'ok')
