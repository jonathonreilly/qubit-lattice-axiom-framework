"""SD311. Rational controls. The interval proof is in drift311.cpp."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

def exp_bounds(x):
    # Positive Taylor sum and remaining geometric majorant.
    assert 0 <= x < 20
    a = s = Q(1)
    for j in range(1,65):
        a *= x / j
        s += a
    return s, s + a*x/65/(1-x/66)

def signed_cover():
    for j in range(4):
        # Label with j odd bits, remaining signs even.
        w = [-1]*j + [1]*(3-j)
        a = sum(w)
        b = w[0]*w[1]+w[0]*w[2]+w[1]*w[2]
        h = w[0]*w[1]*w[2]
        assert (a,b,h) == [(3,3,1),(1,-1,-1),(-1,-1,1),(-3,3,-1)][j]
    d = Q(1251,10000)
    assert (1+d)**2*79 > 100
    assert exp_bounds(Q(11787,50000))[0]*79 > 100
    for m in [Q(0),Q(14,100)]:
        bound = Q('0.068004')*d+Q('.048')*m
        bound += Q('.18')*max(Q(0),Q('9.62')*d-Q('.145')-Q('3.12')*m)**2
        assert bound < Q('.211') and Q('.11787') + bound/4 < Q('.171')
    # SG267 A and B, plus a sign passing the new and failing the older purity.
    def purity(x,n):
        return (1+x*x/n)/(1+x)**2
    assert Q('.79') < purity(Q('.128'),1) < Q('.82')
    assert Q('.79') < purity(Q('.130'),1) < Q('.82')
    assert purity(Q('.165'),6) < Q('.79')
    # A nonzero class treated as only a pair can reverse the entropy drift.
    x = Q('.165')
    Z = 1+x
    # Positive 3 log Z +4 B/V−A/Z with A=x log(2/x), B=xA/2.
    assert exp_bounds(Q('2.5'))[0] > 2/x
    assert 3*(x-x*x/2) - Q('2.5')*x/Z > 0

def even_bose():
    # On the continuum grid q=exp(-pi |z|), use 3.14 < pi < 22/7.
    K = 10**8
    qs = {}
    for n in range(1,28):
        a = isqrt(n*K*K)
        lo,hi = Q(a,K)*Q('3.14'), Q(a+1,K)*Q(22,7)
        L = K // exp_bounds(hi)[1]
        H = K // exp_bounds(lo)[0] + 1
        qs[n] = Q(L,K),Q(H,K)
    total = sq = Q(0)
    powers = [[Q(0),Q(0)] for _ in range(4)]
    for z in product(range(-3,4),repeat=3):
        n = sum(t*t for t in z)
        if n == 0:
            continue
        l,h = qs[n]
        total += l
        sq += l*l
        for j in range(4):
            r = -1 if sum(z[:j]) % 2 else 1
            powers[j][0] += r*(l if r>0 else h)
            powers[j][1] += r*(h if r>0 else l)
    # Two and four excitations. Expanding total^4 counts each monomial <=24 times.
    assert (total**2 + sq)/2 + total**4/24 > Q('.126')
    assert (1+Q('.003')*Q('.126'))/(1+Q('.126'))**2 < Q('.79')
    assert exp_bounds(Q(6))[0] > Q(1000,3)
    # Pressure alone versus the signed auxiliary potential.
    q = Q('.044')
    assert exp_bounds(Q('3.14'))[0] > 1/q
    tail = (24*16+2)*q**4/(1-2*q)
    for j,(a,b) in enumerate(powers):
        assert max(abs(a),abs(b))+tail < (Q('.49') if j==0 else Q('.16'))
    # All excitation log terms of degree >=2 are absolutely <= w.
    w = q*Q('.49')/(2*(1-q))
    for t,b in [(Q('.49'),Q('1.14')),(Q('.16'),Q('1.03'))]:
        assert (exp_bounds(w+t)[1]+1/exp_bounds(t-w)[0])/2 < b
    assert Q('9.62')*Q('.03') < Q('.29')
    # Y4 is positive. Discarding it costs at most .07.
    assert Q('.14')+(Q('.138004')*Q('.03')+Q('.07')
                      +Q('.18')*Q('.145')**2)/4 < Q('.171')
    print("Even Bose: Z>1.126, purity<.79, one-orientation surrogate Phi/4<.171")

if __name__ == "__main__":
    signed_cover()
    even_bose()
    print("SD311 sign, parity, initial barrier and Bose controls passed")
