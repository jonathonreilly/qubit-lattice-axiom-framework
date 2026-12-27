"""RE216. Local algebra and adverse controls, not a test of the pin theorem."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import ceil, exp, acos, pi

def cover():
    tests = 0
    for d in [2, 3, 9, 22]:
        for m in [32*d, 37*d+1, 101*d-3]:
            for s in range(4*m, 9*m+1):
                n = (s+m-1)//m
                h, rem = divmod(s, n)
                R = (h-2)//2
                r = R-d
                assert 0 < r < R < m and n**3*R**3 <= s**3
                assert h*n+rem == s and 5*h >= 4*m-5
                for w in (h, h+1):
                    c = (w-1)//2
                    assert c-R >= 0 and c+R < w
                leftover = 3*s**3-n**3*3*(2*r)*(2*r+1)**2
                assert 0 <= leftover*m <= 50*(d+1)*s**3
                tests += 1
    return tests

def amplify(p, q):
    n = 1
    while 1-(1-p)**n < F(1,4):
        n += 1
    b = 1-(1-p)**n
    assert F(1,4) <= b <= F(1,2)
    gain = ((1-p)**n-(1-p-p*q)**n)/b
    assert 0 <= gain <= F(4,3)*q
    return n, gain

def reversal():
    mu = [F(1,11), F(3,11), F(7,11)]
    inds = range(len(mu))
    pairs = list(combinations_with_replacement(inds, 2))
    tests = 0
    for rho in (F(0), F(1,2), F(31,32)):
        K = [[rho*(i==j)+(1-rho)*mu[j] for j in inds] for i in inds]
        H = max(K[i][j]/mu[j] for i,j in product(inds,repeat=2))
        for flags in product((0,1),repeat=len(pairs)):
            C = {key for key, yes in zip(pairs,flags) if yes}
            u = [sum(K[i][j] for j in inds if (min(i,j),max(i,j)) in C) for i in inds]
            p = sum(a*b for a,b in zip(mu,u))
            if not 0 < p <= F(1,2):
                continue
            x = sum(a*b*b for a,b in zip(mu,u))/p
            q = 1-x
            assert 2*x*x <= x + H*p
            assert q >= F(1,2)-H*p
            n, qn = amplify(p, q)
            assert qn >= (1-rho)/4
            if p > 1/(4*H):
                assert n <= ceil(4*H)
            tests += 1
    # Without reversal an oriented first-coordinate test has x=1 at rho=0.
    assert 2 > 1+mu[0]
    return tests

def controls():
    p, rho = F(1,1000), F(999,1000)
    a = p+(1-p)*rho
    n, qn = amplify(p*a, 1-a)
    hit_same_row = p*(1-(1-a)**n)
    assert hit_same_row <= p < F(1,4) and qn < F(1,500)
    # Power decay of the gap and Gaussian half-line control.
    for L in [32, 512, 8192]:
        r = exp(-2*pi/L)
        sign_error = acos(r)/pi
        assert 0 < sign_error < 2/L**0.5
        u = exp(-L**-2)
        assert 0 < 1-u <= L**-2
    return n

if __name__ == '__main__':
    print('row covers', cover(), 'event tests', reversal(), 'rare independent pairs', controls())
