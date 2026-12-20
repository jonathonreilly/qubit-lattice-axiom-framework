"""OP110. Finite identities, not a Wilson simulation."""
from fractions import Fraction as F
from math import log, log1p, exp, isclose
from itertools import product

def dot(u, v):
    return sum(x*y for x,y in zip(u,v))

def mean(rows, probs):
    return tuple(dot(col, probs) for col in zip(*rows))

def size(x):
    return dot(x,x)

# Pure states are constant on adjacent intervals in quantile space.
# Each vector here is a flattened unit projector.
states = [(F(1), F(0)), (F(3,5), F(4,5)), (F(0), F(1))]
P = [tuple(x*y for x,y in product(row,repeat=2)) for row in states]
mass = [F(1,5), F(2,7), F(18,35)]
cuts = [sum(mass[:i]) for i in range(4)]
rho = mean(P,mass)
c = size(rho)
def split(t):
    amounts = [min(m,max(F(0),t-x)) for x,m in zip(cuts,mass)]
    lo = mean(P,amounts)
    hi = tuple(x-y for x,y in zip(rho,lo))
    q00 = size(lo)/c
    q01 = dot(lo,hi)/c
    q11 = size(hi)/c
    assert q00 + 2*q01 + q11 == 1 and q00*q11 >= q01*q01
    h = q00-2*t*(q00+q01)+t*t
    assert c*h == size(tuple(a-t*b for a,b in zip(lo,rho)))
    # Integrate the mean child purity directly with density 6 t(1-t).
    weighted = 6*((1-t)*size(lo)+t*size(hi))
    assert weighted == 6*c*(t*(1-t)+h)
    return h, weighted

def integrate_piecewise(fun):
    # Simpson is exact through degree three, including weighted child purity.
    return sum((b-a)*(fun(a)+4*fun((a+b)/2)+fun(b))/6
               for a,b in zip(cuts,cuts[1:]))

s = 6*integrate_piecewise(lambda t:split(t)[0])
assert 0 < s <= 2
assert integrate_piecewise(lambda t:split(t)[1])/(1+s) == c
for r in range(1,34):
    tests = [split(F(i,r))[0] for i in range(1,r)]
    grid = F(6,r)*sum(tests)
    assert grid <= 2*s+F(8,r*r) and s <= 2*grid+F(8,r*r)
    assert all(s*s >= 4*h**3 for h in tests)
print("continuous quantile model, exact parent purity",c,"integrated charge",s)
print("median compensation, grid and max bounds through grid size 33 pass")

# A two-step tree. Integrate over the second threshold exactly conditional
# on a first threshold and child, using a different independent copy.
for t in (F(1,10), F(1,3), F(3,4), F(9,10)):
    child_weight = split(t)[1]
    joint_weight = child_weight*integrate_piecewise(lambda z:split(z)[1])
    assert joint_weight/(1+s)**2 == child_weight*c/(1+s)
assert integrate_piecewise(lambda t:split(t)[1])**2/(1+s)**2 == c*c
for k in (1,3,5):
    for path in product((F(0), F(1,4), F(2)),repeat=k):
        prod = F(1)
        for x in path:
            prod /= 1+x
        assert min(1,sum(path))/2 <= 1-prod <= min(1,sum(path))
print("product martingale and clipped loss pass")

def median_cdf(t):
    return 3*t*t-2*t**3
def larger_integral(t):
    return 2*t**3-F(3,2)*t**4
assert median_cdf(F(2,3))-median_cdf(F(1,3)) == F(13,27)
assert 2*(larger_integral(F(1))-larger_integral(F(1,2))) == F(11,16)
assert F(4,5)*log(0.01) < log(F(29,625))
assert (F(1,5)**2 + F(4,5)**2/100)==F(29,625)
print("central and length constants, negative expected log decrement pass")

# Adversarial signed L with values +/-6 and known mean x. Compute the
# expectation and second moment of the random-length product by summation.
r = F(5,6)
for x in (F(0),s,F(1),F(2)):
    y = (2-x)/3
    y2 = ((2-x)**2+(36-x*x)/18)/9
    assert y2 <= F(2,3)
    assert 1/(3*(1-y)) == 1/(1+x)
    moment = 1/(9*(1-r)*(1-y2/r))
    assert moment <= F(10,3)
    for d in (1,3,16,100):
        assert (float(1/(1+x)**2 + (moment-1/(1+x)**2)/d))**d <= exp(10/3)
print("signed randomized reciprocal, worst second moment",F(10,3))
def two_level(u):
    return (1+u*u)/(1+u)**2
for x in (0.5,0.9):
    assert isclose(two_level(x)**5,(1+x*x)**5/(1+x)**10)
for side in (100, 10000, 1000000):
    time = 8*log(side)
    massive = side**3 * log1p(exp(-time))
    assert massive <= 2*side**-5
    hidden = 1-two_level(exp(-time/side**2))
    assert 0.49 < hidden <= 0.5
    assert abs(exp(-1/side**2)-1) <= 1/side**2
    # Nonzero massless oscillator cube and a collection of gapped signs.
    bound = int(side/(12*time))
    count = (2*bound+1)**3-1
    if bound:
        assert time*2*3.142*(3**0.5)*bound/side <= 1
        assert -count*log1p(-exp(-1)) >= count/3
    assert side + log(log1p(exp(-time))) > 0
print("massive, massless cube, fixed-rate multiplicity and slow hidden checks pass")
