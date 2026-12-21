"""RT139 rational checks. No measurements of Wilson probabilities."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, prod

if not __debug__:
    raise RuntimeError('RT139 requires assertions enabled')

def exp_upper(x, n=100):
    """Taylor series with a geometric majorant from the next term."""
    assert 0 <= x < n + 2
    return (sum(x**j / factorial(j) for j in range(n + 1))
            + x**(n+1) / factorial(n+1) / (1 - x/(n+2)))

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i+j] += u*v
    return out

def initial():
    z, K, c = F(251, 1000), F(21, 2), F(101, 100)
    d = z**8
    # For 0 < d' <= d, use exp(t)<=1/(1-t) on t=alpha*d'^2.
    alpha = (1+F(1, 4)+F(1, 16))*F(5, 8)
    assert alpha*d*(1+c*d) < c-1
    assert c*d*17**3*exp_upper(F(5, 2)) < 1
    assert c**3*z**20 < F('1.1e-12')
    assert (c*K)**3*z**20*exp_upper(F(41, 2)) < 1
    # Perturbation at fixed width. This particular bootstrap then fails.
    assert c*F(26, 100)**8*17**3*sum(F(5, 2)**j/factorial(j) for j in range(6)) > 1
    for r in range(0, 8, 2):
        n = 256+r
        assert 20*8 <= 5*n//8 <= 3*(n//4)
        assert 2*(n//4) <= n//2
        assert (n+8)//4 == n//4+2 and 5*(n+8)//8 == 5*n//8+5

def moments():
    q, eta = F('1.000001'), F('1e-16')
    assert exp_upper(F(5, 2*10**7)) < q
    assert exp_upper(F(25, 8*10**7))*(1+eta) < F('1.000002')
    budget = 4*(F('1.000002')-q**(-2))
    assert budget < F('1.7e-5') < (5-4*F('1.000002'))/2
    assert 2*q*budget < F('4e-5')
    assert mul([1,-2,1], [1,2,3]) == [1,0,0,-4,3]
    a = mul([1,2,3], [1,2,3])
    b = mul([1,1,1,1], [2,6])
    assert [2*i-j for i,j in zip(a,b)] == [0,0,12,16,12]
    ratio = 3*sum(q**j for j in range(4))**2/(1+2*q+3*q**2)
    assert 8 < ratio < F('8.1')  # 8 would fail for q>1.
    assert F('10.1')*(1+eta) < F('10.8')
    L = F('4e-5')
    assert (1+F('.09')/3)/(F(1,3)-eta) < F('3.1')
    assert F('3.1')+(1+F('3.1')*eta) < F('4.2')
    assert F('10.1')+F('.09')*(F('2.7')+L**5/4) < F('10.5')
    # A fifth entry invalidates (5) with the complementary moment removed.
    v = [F(1)]*4+[F(1, 10**8)]
    U = lambda j: sum(t**j for t in v)/4
    H = sum(t**4-F(4,3)*t**3+F(1,3) for t in v[:4])
    truncated = 4*(U(4)-1)-F(16,3)*(U(3)-1)
    assert truncated < H <= truncated+F(4,3)*sum(v[4:])**3
    # Exactly four perturbed roots with a zero first-order displacement.
    for j in (10**7, 10**9, 10**11):
        v = [1+F(1,j), F(1), F(1), 1-F(1,j)]
        assert 1 < U(8) <= 1+F('10.5')*(U(4)-1)

def tails():
    q, K, b = F('1.000001'), F('10.5'), F('1.1e-12')
    u = F('1e-8')  # sqrt(eta) upper bound
    a = F('5.122')
    assert (a-3)**2 > F(9,2) and a**2*4/3 < 6**2
    t = F('.00633')
    assert t**2 > F('4e-5')
    assert 2*a+4*q*u < 11*(1-6*t)
    assert 11**3*u < F('.09')
    assert 2+F(2,3)*11**3*u < F('1.42')**2
    assert K**5*b**4 < u**5 and b < F('.005')**5
    # h <= w^2, w < u. Bernoulli's inequality on the right.
    assert (1+u**2)**4*(1+F('1.42')*u)**5 < 1+4*F('1.8')*u
    # All powers after dividing the left surplus by w are nonnegative.
    assert F('7.2')+7*F('.005') < F('7.7')*(1-4*t)
    assert (F('7.7')**3*K)**5*b**2 < F('.09')**5

def scores():
    P = F(1000,1251)
    determinant = lambda row: prod(1-F(5,4)*x for x in row)
    def score(row):
        return sum(x*x for x in row) + F(30,13)*sum(map(prod, combinations(row,3)))
    extremal = (P,1-P)
    assert determinant(extremal) > F(1,2000)
    assert score(extremal) < F('.6793')
    assert determinant([F(1,2)]*2) == F(9,64)
    boundary = (F(4,5), F(1,5))
    assert determinant(boundary) == 0 and score(boundary) == F(17,25)
    for i in range(1,20):
        for j in range(1,21-i):
            row = [F(k,20) for k in (i,j,20-i-j)]
            if max(row) <= P:
                assert determinant(row) >= determinant(extremal)
                assert score(row) <= score(extremal)

if __name__ == '__main__':
    initial()
    moments()
    tails()
    scores()
    print('RT139: rational bounds, moment identities, omitted level and score controls OK')
