"""NC316. Algebra and finite diagnostics, no estimate on the Wilson zero measure."""
from cmath import exp, log, tanh
from fractions import Fraction as Q
from math import pi, sqrt, log as rlog, tan

# Coefficients and exact positive-axis inversion at ratio a/A=1/2.
for tau in (Q(1, 2), Q(999, 1000), Q(999999, 1000000)):
    for k in range(1, 101):
        assert 1/k > 0 and 1-tau**k/2 >= Q(1, 2)
    for m in (10**4, 10**6, 10**8):
        def dist(n):
            return (tau + sqrt(tau*tau + 4*n*n*(1-tau))) / (2*n*n)
        d, f = dist(m), dist(2*m)
        assert 0 < f < d < 1
        assert abs(m*m*d*d-(1-tau+tau*d)) < 1.e-14
        # Delta=A log 2. Stable evaluation of the predicted physical rate.
        rate = m * rlog((1-f)/(1-d)) if m < 10**7 else m*(d-f)
        if m >= 10**6:
            assert abs(rate - sqrt(1-tau)/2) < 2.e-6
# A narrow initial region and the scalar hiding there in the symmetric map.
A, a, delta, X, h = 1., .20, .0001, .10, .70
tau = (1-delta)/(1+delta)
assert pi*a/2 + A*delta*(1+2*exp((X+A*rlog(2))/a).real) < h
assert a*rlog(2)+A*rlog(1+delta) < h
y = 1.
assert h < y < pi*A/2 and tan(y/(2*A)) < 1
assert abs(1+exp(-pi*1j*y/y)) < 1.e-14
for k in range(1, 300):
    w = .9999*exp(2j*pi*k/300)
    u = (1+w)/(1-w)
    z = -A*log(1-w)+(A-a)*log(1-tau*w)
    assert abs(z-(a*log((1+u)/2)+(A-a)*log((1+delta*u)/(1+delta)))) < 1.e-12
    assert z.real > -h and abs(z.imag) < (h if z.real <= X else pi*A/2)
    assert abs(tanh(z/(2*A))) < 1
# A collapsing signal cannot meet a fixed positive physical lower.
for m in (1000, 10000):
    v = Q(m-1,m+1)
    assert 1-v**4*(5-4*v) < Q(40,m*m)
    assert 1-v**4 > Q(7,m)
print("NC316 map, physical rates, common scalar and slow direction passed.")
