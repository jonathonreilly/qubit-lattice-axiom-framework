"""RC104. Small Haar cubatures and rational checks of both marginal returns."""
import math
from fractions import Fraction as F
import numpy as np

def rule(k):
    u, w = np.polynomial.legendre.leggauss(k + 1)
    u, w = (u + 1) / 2, w / 2
    z = np.exp(2j * np.pi * np.arange(k + 1) / (k + 1))
    a = np.sqrt(u[:, None, None]) * z[None, :, None]
    b = np.sqrt(1-u[:, None, None]) * z[None, None, :]
    a,b = np.broadcast_arrays(a,b)
    return (np.array([a.real,a.imag,b.real,b.imag]).reshape(4,-1).T,
            np.repeat(w, (k+1)**2) / (k+1)**2)

def sphere():
    coords, w = rule(8)
    assert abs(sum(w)-1) < 1e-13
    x,y,z,t = coords.T
    for poly,truth in [(x**2,1/4), (x**4,1/8), (x**2*y**2,1/24),
                       (z**4 * t**3,0), ((x+y+z+t)**6,5)]:
        assert abs(w@poly-truth)<1e-12
    # e^{r cos theta} integrated over S^3 has series
    # sum_n (r^2/4)^n / (n! (n+1)!).
    r = 6.0
    ref = math.fsum((r*r/4)**n/(math.factorial(n)*math.factorial(n+1))
                    for n in range(55))
    unit = np.array([1.,-2.,3.,-5.])/math.sqrt(39.)
    for k in (8,16,24):
        coords,w = rule(k)
        err = abs(w@np.exp(coords@(unit*r))/ref-1)
        z = min(1.,k/(2*(1+r)))
        assert err*ref <= 4*math.exp(r-k*z+r*z*z)+1e-10
        print("Haar rule",k,len(w),"relative error near",format(err,".2g"))

def returns():
    p = [[F(34,10), F(1,5)], [F(1,5),F(2,5)]]
    old = [F(1,2), F(1,2)]
    new = [F(51,100), F(49,100)]
    def loss(a,b):
        m = [sum(p[i][j]*b[j] for j in range(2)) for i in range(2)]
        n = [sum(p[i][j]*a[i] for i in range(2)) for j in range(2)]
        K = sum(p[0][j]*p[1][j]*b[j]/n[j] for j in range(2))
        total = sum(a[i]*m[i] for i in range(2))
        return K*total/(m[0]*m[1])
    for a,b in [(old,old),(old,new),(new,new)]:
        assert loss(a,b)==loss(b,a)
        print("loss",loss(a,b))
    assert loss(old,new)!=loss(old,old)
    l = F(51,49)
    assert l**(-8) <= loss(new,new)/loss(old,old) <= l**8

if __name__=="__main__":
    sphere()
    returns()
