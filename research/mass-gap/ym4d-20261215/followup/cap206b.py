"""Finite tests for FC206b, Python 3 standard library. No continuum inference."""
from itertools import product
from math import cos, exp, factorial, log, pi, sin, sqrt
from random import Random

def close(a, b):
    assert abs(a-b) < 1e-10 * max(1, abs(a), abs(b)), (a, b)

def multiplier(d, a):
    return 2*(sin(d*a)*cos(a)-d*cos(d*a)*sin(a))/(pi*d*(d*d-1))

# Direct character integrals and the hemisphere blind spot.
for d in range(2, 90):
    a = pi/3
    m = 2048
    step = a/m
    val = 2*step/(pi*d)*sum((4 if j % 2 else 2)*sin(d*j*step)*sin(j*step)
                             for j in range(1, m))
    val = (val + 2*step*sin(d*a)*sin(a)/(pi*d))/3
    assert abs(val-multiplier(d, a)) < 1e-9
    assert abs(val)*d*d > .10
    if d % 2:
        close(multiplier(d, pi/2), 0)
for b in (1, 2):
    k = 68*b
    assert exp(6*b)-sum((6*b)**j/factorial(j) for j in range(16)) > 0
    tail = sum((6*b)**j/factorial(j) for j in range(k, 2*k))
    assert 0 < tail < 2*(6*exp(1)*b/k)**k

# A positive Gram kernel with nonuniform prefixes. Discrete counting measure.
states = list(product(range(2), repeat=4))
rng = Random(206)
B = [[rng.random()**4 + .001 for j in range(6)] for x in states]
K = [[sum(a*b for a,b in zip(x,y)) for y in B] for x in B]

def mass(z):
    support = [i for i,x in enumerate(states) if x[:len(z)] == z]
    return (sum(K[i][i] for i in support),
            sum(K[i][j]**2 for i in support for j in support))

y0, w0 = mass(())
actual = 2*log(y0)-log(w0)
ordinary = root = entropy = 0.
for i in range(4):
    rec = list(product(range(2), repeat=i))
    normal = sum(sqrt(mass(z)[1]) for z in rec)
    mean = 0.
    for z in rec:
        y,w = mass(z)
        kids = [mass(z+(a,)) for a in (0,1)]
        h = [q[0]/y for q in kids]
        r0 = [sqrt(q[1]/w) for q in kids]
        g = sum(r0)
        kl = sum(t*log(t*g/r) for t,r in zip(h,r0))
        cross = (1-sum(t*t for t in r0))/2
        p = r0[0]**2 + cross
        cov = r0[0]**2-p*p
        assert -1e-12 <= cov <= g*g-1+1e-12
        assert 2*log(g) <= cov/(p*(1-p))+1e-12
        ordinary += (y/y0)*2*(log(g)-kl)
        entropy += (y/y0)*kl
        mean += sqrt(w)*g/normal
    root += 2*log(mean)
close(ordinary, actual)
close(root, actual)
assert entropy > .001

# Hiding the common frame destroys the conditional covariance.
def conditional_cov(rows):
    p = sum(t[0]*t[2] for t in rows)
    q = sum(t[1]*t[2] for t in rows)
    return sum(x*y*w for x,y,w in rows)-p*q

# A two-link Z2 row with separate gauge flips on the two rows.
# Holonomies are X xor Z and X' xor Z', Z and Z' are the tree frames.
rows = [(z,w,x,y,(1+.6*(-1)**(x+y+z+w))/16)
        for z,w,x,y in states]
close(conditional_cov([(x,y,m) for z,w,x,y,m in rows]), 0)
for pin in (0,1):
    close(conditional_cov([(x,y,4*m) for z,w,x,y,m in rows
                           if z==w==pin]), .15)
# Normalized massive convolution example. The pointwise square
# has degree-one coefficient 4x and degree-two coefficient 4x^2.
for steps in (4,8,16):
    x = .2**steps
    sig = (4*multiplier(2,pi/3)**2*2*x
           + 9*multiplier(3,pi/3)**2*4*x*x/3)/(1+4*x*x)
    assert .01 < sig/x < .5
print("FC206b passed: cap modes, Taylor tail, both telescopes, KL loss, frame and product controls")

