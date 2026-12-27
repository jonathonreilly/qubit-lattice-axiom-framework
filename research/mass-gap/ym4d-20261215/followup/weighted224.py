"""WL224. Local algebra and finite controls. Run python3 -I weighted224.py."""
from fractions import Fraction as Q
from itertools import product
import math
from scipy.special import i1e
from scipy.integrate import quad
import numpy as np

def slope():
    r = Q(19,4)
    assert 2*(r-1)**2 >= r**2 and ((r+1)/(r-Q(1,2)))**3<4
    ratio = lambda x: 2*(2*x+1)/x**2
    assert ratio(r)==Q(336,361) and ratio(r)<1 and ratio(Q(4))==Q(9,8)
    def logZ(x):
        return x + math.log(2*i1e(x)/x)
    for b,r,d in product((2.,8.,32.,128.),(4.75,4.9,5.),(.001,.01,.2,.6,1.,1.5,2.)):
        w=np.array([1-d,math.sqrt(d*(2-d))])
        n=np.array([1.,0.])
        den=np.linalg.norm(r*n+w)
        moment=np.linalg.norm(r*n+w/2)
        num=np.linalg.norm((r-1)*n+2*w)
        g=num+r+1-2*den
        B=.5+moment-den
        assert B>0 and 0<=g+1.e-12<=(336/361)*B
        logchi=logZ(b*num)+logZ(b*(r+1))-2*logZ(b*den)
        logmoment=b/2+logZ(b*moment)-logZ(b*den)
        assert logchi>=-1.e-10 and logchi-logmoment<2
    w=np.array([.999,math.sqrt(1-.999**2)])
    den=np.linalg.norm(4*n+w)
    assert np.linalg.norm(3*n+2*w)+5-2*den > .5+np.linalg.norm(4*n+w/2)-den

def weighted():
    rows=[(Q(2,7),Q(1,3),Q(-2)),(Q(4,7),Q(3,5),Q(1)),(Q(1,7),Q(3,7),Q(6))]
    mu=sum(p*w for p,w,f in rows)
    z=sum(p*w*f for p,w,f in rows)/mu
    err=sum(p*w*(f-z)**2 for p,w,f in rows)
    pair=sum(p*t*w*v*(f-g)**2 for p,w,f in rows for t,v,g in rows)
    assert pair/(2*mu)==err and pair/2 !=err
    # Direct hemisphere integration on S^3, with the other sphere
    # analytically integrated and a common exponential removed.
    def costs(b):
        out={}
        for s,t in product((-1,1),repeat=2):
            def integrand(x):
                h=math.sqrt(26+10*t*x)
                exponent=5*s*x+h-11-int(s<0)-int(t<0)
                return math.exp(b*exponent)*math.sqrt(1-x*x)*2*i1e(b*h)/(b*h)
            for j in (-1,1):
                out[s,t,j]=quad(lambda u:integrand(j*u),0,1,
                                epsabs=1.e-50, epsrel=1.e-8)[0]
        Z=sum(out.values())
        p=sum(v for (s,t,j),v in out.items() if j<0)/Z
        # Sign disagreement costs sign mismatch plus two hemisphere errors.
        bound=sum((int(s!=t)+2*int(j!=s))*v for (s,t,j),v in out.items())/Z
        return p*(1-p),bound/(p*(1-p))
    a,b=costs(5.)
    c,d=costs(10.)
    assert .5 < c/a*math.exp(10)<2 and d<.1*b

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    slope()
    weighted()
    print("WL224 slope, weighted variance and rare hemisphere checks passed")
