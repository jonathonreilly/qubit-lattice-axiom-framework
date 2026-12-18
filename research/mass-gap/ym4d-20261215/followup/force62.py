"""FR62. Independent numerical identities, no Wilson scaling simulation.
Run python3 -B force62.py with NumPy. All logs natural.
"""
import math
import numpy as np

# chi = trace of one Haar SU(2) matrix, quadrature of its semicircle density.
k = np.arange(1,81)
a = np.pi*k/(len(k)+1)
w = 2*np.sin(a)**2/(len(k)+1)
x = 2*np.cos(a)
b = .22
mu = w*(1+b*b*x*x)/(1+b*b)
r = 2*b*x/(1+b*b*x*x)
q = b*b*x*x/(1+b*b*x*x)
coefficient = mu @ (r*r)/2
assert abs(mu.sum()-1) < 1e-14 and abs(mu @ r) < 1e-14

def terms(t):
    p = 1 + np.outer(r*np.exp(-12*t),x)+np.outer(q*np.exp(-32*t),x*x-1)
    h = np.sqrt(p)
    H = (h*w)@h.T
    A = mu@(H*H)@mu
    # For one edge the squared gradient of chi is 4-chi^2.
    # Compute by integrating the force difference, without differentiating A.
    score = (r[:,None]*np.exp(-12*t)+2*q[:,None]*x*np.exp(-32*t))/p
    L = w*(4-x*x)
    C = (h*L*score**2)@h.T
    C -= (h*L*score)@(h*score).T
    rate = (mu @ (H*C) @ mu)/A
    return A, rate

A0 = (1+b**4)/(1+b*b)**2
assert abs(terms(0)[0]-A0) < 1e-13
grid,weights = np.polynomial.legendre.leggauss(64)
integ = 4*sum(weight*terms(1+t)[1] for t,weight in zip(grid,weights))
assert abs(integ+math.log(A0)) < 1e-12
print('one square: −log purity, four-link force integral %.9f %.9f'%(-math.log(A0),integ))
for t in (.025,.1,.25,.5):
    e = 1e-6
    A,g=terms(t)
    slope = (math.log(terms(t+e)[0])-math.log(terms(t-e)[0]))/(2*e)
    assert abs(slope-4*g) < 2e-9
    print('t=%.3f d=%.10g (1−A)exp(24t)=%.8f'%(t,g,(1-A)*math.exp(24*t)))
assert abs((1-A)*math.exp(24*t)-coefficient)<1e-7
print('large-noise coefficient %.8f'%coefficient)

# Integrated first-hit cost using a separate expansion of the stopping tail.
for p in (.05,.25,.75):
    survival = 1.
    cost = 0.
    for j in range(5000):
        cost += survival*(1-p)**j
        survival *= (j+.5)/(j+1)
    assert abs(cost - 1/math.sqrt(p)) < 1e-12
    print('coin p=%.2f expected trials %.7f'%(p,cost))

# A rare stationary label and a thermal label have different weights.
for j in (8,32,128):
    rare = math.exp(-j)
    B=2*j
    exc=math.exp(-B/j**2)
    p_rare_thermal=(rare+(1-rare)*exc)/(1+exc)
    D=2*math.log1p(exc)-math.log1p(exc*exc)
    assert 0<D<math.log(2)
    def ret(t):
        return math.exp(-t)+rare*math.exp(-t/j**2)
    print('j=%d D=%.7f thermal rare=%.7f late ratio=%.7f'%(j,D,p_rare_thermal,ret(2*j+1)/ret(2*j)))
