"""Exact interval checks of the two-secant Wilson comparison. Python 3."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("enable assertions")


def lo(x):
    assert 0 <= x <= 3
    return sum(x**i / factorial(i) for i in range(14))


def hi(x):
    return lo(x) + x**14 / (factorial(14) * (1 - x / 15))


def certificate(D, alpha0, h0, rows, debug=False):
    eps = F(1,4*D)
    old = 1
    h = F(h0)
    assert lo(F(alpha0)) >= 5
    cost = F(alpha0)
    for row in rows[:3]:
        cost *= 1+F(row[1])/(1-F(1,D))
    assert hi(cost) < 4*(1+h)
    for j,row in enumerate(rows):
        k = row[0]
        B,d,L,u,a,new = map(F,row[1:])
        if j >= 3:
            assert B == F(rows[j-3][3])
        assert k >= old and h**k < u**old
        w = F(k,D)
        E = hi(w*F(3,2))
        S = E*w/(1-w)
        assert 4*(1+u) < lo(F(3,2)*(1-w))
        assert 0 < d-eps and 2*d < B-eps < B < L
        p = lo(a)/4
        q = lo(a*(d-eps))-1
        r = lo(a*(B-d-eps))-1
        C = E*(1+u)-p*(1+q)*(1+r)
        assert p*q*(1+r)>E*u and 4*E*(1+u)>hi(a*(1+B))
        lower = p*q*r+(B-d-eps)/d*(p*q*(1+r)-E*u)**2/C
        upper = 2*E*u+d*S*a
        z = (L-B+eps)/(d-eps)
        numerator = hi(a*B)*(hi(a*(L-B+eps))-1-(L-B+eps)/d*(1-1/lo(a*d)))
        K = numerator/(q*r)
        predicted = (1+z)*E*u+K*upper
        if debug:
            print(j,k,float(lower/upper),float(K),float(predicted),float(new))
        assert lower > upper and predicted < new
        if j==2:
            assert p*q*r < upper  # the top alone loses the certificate
        old,h = k,new
    return old,h


first = [
 (21, '.035', '.009', '.50', '2.7e-7', '.120', '.000644'),
 (41, '.035', '.009', '.50', '5.92e-7', '.188', '.00175'),
 (84, '.034', '.009', '.35', '2.26e-6', '.330', '.00318'),
 (168, '.50', '.125', '3', '1.02e-5', '.062', '.00509'),
 (344, '.50', '.115', '3', '2.03e-5', '.102', '.0154'),
 (832, '.35', '.07', '3', '4.16e-5', '.250', '.15'),
]
if __name__=='__main__':
    k,h=certificate(30000, '1.60944', '.4865', first,True)
    assert k%8==0 and 32*k<=30000 and h <= F(1,4)
    print('All six spatial enlargements pass the G4 bounds.')
