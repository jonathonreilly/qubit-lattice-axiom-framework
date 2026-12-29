"""Exact controls for CA276. Run with python3 critic276.py."""
from fractions import Fraction as F
from itertools import product

c, L, eta = F(19, 20), F(21, 200), F(1, 10**8)
a = 1-c*c
assert a == F(39,400)
assert 1+L+L**2/(2*(1-L/3)) < F(10,9)
x, d, y = F(949,1000), F(3287,10000), F(3152,10000)
assert 1-L/2+L**2/8 < x < c and a < (c*d)**2
assert y*y < 1-x*x and y-d*x > 0 and (y-d*x)**2 > F(1,10**5)
assert eta**2*(400000**2+512) < F(1,32)
assert eta*(400000+128+4) < F(1,32)
assert 1+2/c**2 < 4  # e^{-1/2}<2/3 and 2^k >= k+1
assert 12**2*6*eta < F(3,1000)**2
assert 144**2*18*eta < F(62,1000)**2
r = F(3,8)
assert (6*r-F(3,1000))**2 > (12+F(62,1000)+42*r*r)/5

def passes(n,w):
    # Solve sqrt(A)+sqrt(B) >= n*c with no floating comparisons.
    A, B = 1+(n-1)*w, (n-1)**2*(1-w)
    t = (n*c)**2-A-B
    return t <= 0 or 4*A*B >= t*t

for l in (1,2,17,100,10**6):
    n = 1+39*l*l
    threshold = a-F(1,400*l*l)+F(38,400*l)
    assert passes(n,threshold)
    assert passes(n,threshold-F(1,10**8*l))
    assert not passes(n,threshold+F(1,10**8*l))
assert passes(10**12,F(9,100)) and not passes(10**12,F(1,10))

# Directly enumerate a lifted sign transfer. Its half-step eigenvalue is u.
# This independently checks the projected predictor loss and the two anchors.
for u,j in product((F(1,3),F(4,5),F(49,50)),(8,16)):
    r = u*u
    def T(x,y,t):
        return (1+x*y*t)/2
    signs = (-1,1)
    states = list(product(signs,repeat=3))
    p = {(x,z,v): T(x,z,u)*T(z,v,u)*T(v,x,r**(j-1))/(1+r**j)
         for x,z,v in states}
    assert sum(p.values()) == 1
    def mean(f):
        return sum(p[t]*f[t] for t in states)
    def fix(i,f):
        return {t:sum(2*p[q]*f[q] for q in states if q[i] == t[i])
                for t in states}
    z = {t:t[1] for t in states}
    ell = mean({t:t[0]*t[1] for t in states})
    rho = mean({t:t[0]*t[2] for t in states})
    assert ell == (u+r**j/u)/(1+r**j)
    assert rho == (r+r**(j-1))/(1+r**j)
    proj = fix(0,z)
    loss = r**j*(1-mean({t:proj[t]**2 for t in states}))/(1+r**j)
    assert loss == r**j*(1-r)*(1-r**(2*j-1))/(1+r**j)**3
    assert loss <= 1-(1+r**j)/(1+r**(j-1))
    f = z
    for k in range(1,7):
        left,right = fix(0,f),fix(2,f)
        f = {t:(left[t]+right[t])/2 for t in states}
        overlap = mean({t:z[t]*f[t] for t in states})
        assert overlap == ell**2*((1+rho)/2)**(k-1)
        assert (1+r**j*overlap**2)/(1+r**j) >= ((1+r**j)/(1+r**(j-1)))**(2*k)

print("CA276 exact constants, diagonal threshold, perturbed controls and lifted sign chains passed")
