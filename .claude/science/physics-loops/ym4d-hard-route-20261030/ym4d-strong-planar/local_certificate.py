"""Exact price checks for FINISH row 1889. Run under the machine numeric lock."""

from fractions import Fraction as F
from functools import lru_cache
from math import ceil, factorial
import atexit
import os
import resource
import signal
import sys


def check_resident_memory(*_):
    unit = 1 if sys.platform == "darwin" else 1024
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * unit >= 1_400_000_000:
        raise MemoryError("numeric job reached its RSS stop")


def guard():
    if not __debug__:
        raise RuntimeError("the exact replay requires Python assertions")
    if os.getpriority(os.PRIO_PROCESS, 0) < 10:
        raise RuntimeError("the numeric job must have niceness at least 10")
    check_resident_memory()
    if signal.getsignal(signal.SIGALRM) != check_resident_memory:
        signal.signal(signal.SIGALRM, check_resident_memory)
        signal.setitimer(signal.ITIMER_REAL, 0.25, 0.25)
        atexit.register(signal.setitimer, signal.ITIMER_REAL, 0.0)


BMAX = F(64, 125)
D = F(59, 5000)
DS = F(11, 2500)
ETA = F(7, 90)
Y_OLD = F(29090793258785186118200000000000000000000,
          4 * 57935406997525775571031979165207758882207)


def susceptibility(n, defect=D, error=F(0)):
    """Four times the covariance bound. error is the full extra log oscillation."""
    return (1 + ETA * (n * defect + error)) / (1 - n * defect / 4 - error)


def curvature_upper(t):
    """Upper bound for M(sqrt(t)) from six positive Bessel coefficient ratios."""
    u = t/4
    top = bottom = F(0)
    for j in range(6):
        d = F(factorial(2*j+2),factorial(j)*factorial(j+1)**2*factorial(j+2))
        ratio = F(2*j+3,2*(j+2)*(j+3)**2*(j+4))
        term = d*u**j
        top += term*ratio
        bottom += term
    return top/bottom


@lru_cache(maxsize=32)
def leaf_defect(b):
    """Two secants under the Taylor integral. Return an outward seven-place rational."""
    assert 0 <= b <= F(53,100)
    value = 25*b**4*sum(k*curvature_upper(n*b*b) for k,n in [(5,26),(6,21),(1,16)])/24
    return F(ceil(value*10**7),10**7)


def finite_loss(b, power):
    """Physical boundary allowance (7a), with no local price rescaling."""
    assert 0 <= b < F(27,50) and 1 <= power <= 128
    return (2976 + 496/(1-b/F(27,50))) / 2**power


def through_cap(b, m, raw):
    if not F(1279,2500) <= b <= F(53,100) or m not in (2,3,4):
        return raw
    if F(519,1000) <= b <= F(21,40):
        return min(raw, F((9975,10011,10047)[m-2],10000))
    caps = (1001,1006,1010) if b <= F(513,1000) else (1003,1008,1012)
    return min(raw,F(caps[m-2],1000))


def leaf_refinements():
    # All decimals below are exact for Fraction. Curvature and moment estimates are in §2.1.
    broad = ("0.53","0.0132","0.0048",F(1,1000),"0.5","1.42")
    narrow = ("0.513","0.0119","0.0045",F(1,1200),"0.509","1.4")
    assert F("1.42")**2/(24*(1-F("1.42")**2/30)) <= F("0.1")
    for cfg in (broad,narrow):
        b,D0,Ds,err,smin,k=map(F,cfg)
        assert 25*b**4 <= D0*(96+192*b*b) and b*b*(b+F(3,4))**2 <= 96*Ds
        assert b*b*D0 <= 4*err*(1-3*D0)
        assert b+F(3,4)+b/4 <= k and 24+F(3,2)*(1+b*b)<26
        assert 1-b*(b+F(3,4))/4-b*3*D0/(1-3*D0)>F(3,4)
        for n in (1,2,3):
            if cfg==narrow and n==1:
                T,CY,CR,gamma=map(F,("0.015","0.166","0.246","0.330"))
            elif cfg==narrow:
                T,CY,CR,gamma=map(F,("0.039","0.171","0.252","0.332"))
            else:
                T,CY,CR,gamma=map(F,("0.043","0.173","0.256","0.332"))
            assert n*D0+b*b/96<=T and (ETA+F(1,4))/(1-T/4)<=gamma
            assert (2+F(3,5)*k*k) <= CY**2*96*(1+k*k/8)*(1-T)**2
            assert (F(1,8)+F(3,64)*k*k) <= CR**2*3*(1+k*k/8)*(1-T)**2
            max_cost=through_cap(b,n+1,F(2))
            const=1+gamma*n*D0-smin*smin/26
            lin=CY*b/3
            curve=F(1,26)-gamma*b*b/96-CR*b*(1+b)/24
            assert curve>0 and const+lin*lin/(4*curve)<max_cost
            raw=susceptibility(n,D0)*susceptibility(1,Ds,n*err)
            assert F(99,100)*susceptibility(n,D0)*susceptibility(1,D0,n*err)<max_cost
            assert F(99,100)*raw<max_cost
            assert smin*smin*raw < F(1279,2500)**2*max_cost


def prices():
    direct = [susceptibility(n) for n in range(5)]
    cross = [F(0)]
    for n in range(4):
        cross.append(direct[n] * susceptibility(1, DS, F(n, 1200)))
    return direct, cross


def analytic_checks():
    b = BMAX
    assert 25 * b**4 <= D * (96 + 192 * b**2)
    assert b**2 * (b + F(3, 4))**2 <= 96 * DS
    assert b**2 * D / (4 * (1 - 3 * D)) <= F(1, 1200)
    assert 3 * (1 + 2 * ETA)**2 >= 4
    assert 4 * D <= F(1, 20)
    for n in range(4):
        assert D + F(n, 1200) <= F(1, 20)
        assert susceptibility(1, D, F(n, 1200)) <= F(100, 99)
    # Bounds in the comparison of a nonzero reference field to zero.
    assert F(31, 32) / 120 - F(27, 100) * F(1, 16) / 16 >= F(7, 1000)
    assert (1 + ETA / 16) / (4 * (1 - F(1, 16))) < F(27, 100)
    assert (F(13, 60) + F(3, 10) / 32) / F(15, 16) < F(121, 500)
    assert F(7, 1000) * F(9, 16) >= F(27, 10000)


def factors(y):
    a, c = prices()
    root = (1 - 3 * y*y) * max(a[3], c[3])
    child = (1 - 4 * y*y) * max(a[4], c[4])
    rung = (1 - 2 * y*y) * a[2]
    across = (1 - 2 * y*y) * c[2]
    return root, child, rung, across


def passes(b, y):
    ratio = b / (4 * y)
    root, child, rung, across = factors(y)
    tau = max(F(1), ratio**2 * across)
    return (
        ratio**2 * root <= 1 and ratio**2 * tau * child <= 1
        and ratio * rung <= 1 and ratio**2 * across <= tau
    )


def lower_grid(y, denominator):
    lo, hi = 0, int(BMAX * denominator) + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if passes(F(mid, denominator), y):
            lo = mid
        else:
            hi = mid
    return F(lo, denominator)


def absolute_checks():
    t = F(2, 15)
    a, p, o, ret = 10, 16, 10, F(11, 10)
    assert 1 + t * (4*a + p + o) <= a
    assert 1 + t * ((4 + ret)*a + p) <= a
    assert 5 + t * (5*a + 2*p) <= p
    assert t * (5*a + 2*o) <= o
    assert t * (1 + t * max(4*a + o, (4+ret)*a)) <= ret
    v = 20
    launch = t*v
    assert 1 + 7*t*v <= v
    assert 1 + launch + t * (5+ret)*v <= v
    for children in range(3):
        assert 1 + children*launch + t*(6-children+children*ret)*50 <= 50
    assert 1 + 7*t*50 <= 50
    assert 3*t*50 == 20


def alternate_absolute_checks():
    t = F(27, 200)
    a, p, o, ret = F(11), F("17.03"), F("10.2"), F("1.18")
    assert 1 + t*(4*a+p+o) <= a and 1 + t*((4+ret)*a+p) <= a
    assert 5 + t*(5*a+2*p) <= p and t*(5*a+2*o) <= o
    assert t*(1+t*max(4*a+o,(4+ret)*a)) <= ret
    assert 1 + 7*t*34 <= 34 and 1 + t*(6+ret)*34 <= 34
    assert all(1+k*34*t+t*(6-k+k*ret)*75 <= 75 for k in range(3))
    assert 1 + 7*t*75 <= 75 and 3*t*75 < 31
    budget = lambda z: 2976 + 496/(1-z/F("0.54"))
    assert budget(F("0.528")) == 25296 and budget(F("0.529")) < 27326
    assert F(25296,2**27) < F(1,5000)
    assert F(25296,2**32) < F(9,10**6)
    assert F(27326,2**53) < F(345,10**14)
    assert budget(F("0.513")) == 12896
    assert F(12896,2**26)<F(1,5000) and F(12896,2**31)<F(9,10**6)
    assert F(12896,2**52)<F(345,10**14)


def deletion_checks():
    x = BMAX/4
    a,c = prices()
    for den,cap in [(1-4*x,F(1432,1000)), (1-4*x*x,F(1035,1000)),
                    (1+4*x,F(814,1000))]:
        assert cap*cap*den >= 1
    assert 1-4*x*x-22*x**4 <= F(1,500)+F(1000,1079)
    upper = [F(10123,10000),F(10182,10000),F(10245,10000)]
    for m,ways,multiplier in zip((2,3,4),(8,15,22),upper):
        ret = ways*x**4+F(1,500)
        assert 0 < 1-c[m]*ret and a[m] <= multiplier*(1-c[m]*ret)
    xlo,R = F(511,4000),F(1019,1000)
    l = 1-F(131,1000)**2
    for degree in (3,4):
        assert R*upper[degree-3] <= 1+(degree-1)*l*xlo*xlo
        assert R*upper[degree-2] <= 1+degree*xlo*xlo
    assert upper[1]*x < F(131,1000)
    _,child,rung,via = factors(Y_OLD)
    def passed(b):
        r = b/(4*Y_OLD)
        tau = max(F(1),r*r*via)
        return r <= R and tau <= F(51,50) and r*r*tau*child <= 1 and r*rung <= 1
    b = F(1279,2500)
    assert passed(b)
    lo,hi = int(b*10**12), int(BMAX*10**12)+1
    while hi-lo>1:
        mid = (hi+lo)//2
        if passed(F(mid,10**12)):
            lo=mid
        else:
            hi=mid
    print("source first, 4y=b*: included lower grid point",F(lo,10**12))


def lower_walk_check():
    x=F(11,80)
    L=x+4*x**2+12*x**3+36*x**4+98*x**5+254*x**6+254*x**7
    B0=2*x**3+12*x**4+42*x**5+128*x**6
    H,B=F("0.26395"),F("0.01241")
    assert H<L and B<B0
    for hh,bb in (("0.2857","0.01283"),("0.2893","0.01290"),("0.2899","0.01292")):
        v=H*(H+4*B)
        assert L*(1+v)>F(hh) and B0+2*x**3*v>F(bb)
        H,B=F(hh),F(bb)
    assert H*(H+4*B)>F("0.0990")
    keep=x+3*x**2+10*x**3+26*x**4+86*x**5+206*x**6+62*x**7
    assert keep>F("0.2351")
    assert x**2+2*x**3+10*x**4+12*x**5+48*x**6+192*x**7<2*x**2<x
    M=keep+7*B0/2+(L-x+6*x**3)*F("0.0990")
    U=x+3*x**2+9*x**3+24*x**4+62*x**5+98*x**6
    assert M>F("0.2925") and U>F("0.22990")
    Z=F("0.2655")
    assert F("0.22990")>Z*(1-2*F("0.22990")*F("0.2925"))
    assert 2*Z*(1+H)+8*Z*B>1-H


def rung_path_floor():
    x = F(2733,20000)
    def polynomial(numbers):
        return sum(c*x**i for i,c in enumerate(numbers))
    base = polynomial([0,1,4,12,36,98,254,582])
    extra = polynomial([0,0,0,0,6,54,30])
    L = base+extra
    first_rung = polynomial([0,0,0,2,12,42,128,322])
    keep = polynomial([0,1,3,10,31,116,221,390])
    root = polynomial([0,1,3,9,24,62,116,76])
    assert extra<=3*x**3 and polynomial([0,0,1,2,10,12,48,192])<x
    assert base>F("0.261357") and L>F("0.266217")
    assert first_rung>F("0.012408") and keep>F("0.236309")
    H,B=F("0.266217"),F("0.012408")
    for h,b in [(288602,12837),(292336,12909),(292987,12921),(293101,12924)]:
        v=H*(H+4*B)
        H,B=F(h,10**6),F(b,10**6)
        assert L*(1+v)>=H and first_rung+2*x**3*v>=B
    v=H*(H+4*B)
    M=keep+7*first_rung/2+(base-x+6*x**3)*v
    u,m,z=F("0.22778"),F("0.29389"),F("0.26298")
    assert v>F("0.10106") and M>m and root>u
    assert 0<1-2*u*m and z*(1-2*u*m)<u
    assert 2*z*(1+H)+8*z*B>F("1.0004")*(1-H)
    print("restricted reset and path-floor failure at",4*x,
          "outer ratio exceeds 1.0004 on sufficiently large squares")


def finite_checks():
    def loss(z,k):
        return F(960,2**k)*(5+1/(1-z/F(8,15)))
    assert F(409,800)*F(1019,1000)*F(1012,1000)<F(528,1000)
    assert loss(F(528,1000),29)<F(1,5000)<1-F(502,1000)/(4*Y_OLD)
    y=F(12553,100000)
    b=F(1279,2500)
    r,tau=b/(4*y),F(10118,10000)
    _,child,axial,via=factors(y)
    assert r<F(101888,100000) and r*r*tau*child<1 and r*axial<1 and r*r*via<tau
    assert b*r*tau<F(528,1000)
    assert loss(F(528,1000),34)<F(9,10**6)<1-y/Y_OLD
    assert F(1019,1000)**2*factors(Y_OLD)[3] < F(1013,1000)
    assert BMAX*F(1019,1000)*F(1013,1000)<F(529,1000)
    old_q=F(2353346738694267667384213424905051914403738161281464087553401171972752313401079,
            2353346738702479319799999641014566966823254454947326752512650278303833176145920)
    assert loss(F(529,1000),55)<F(345,10**14)<1-old_q


def sharp_hand():
    B=F(513,1000)
    xb=B/4
    xlo=F(1279,10000)
    for rad,cap in [(1-4*xb,F(1434,1000)),(1-4*xb*xb,F(1035,1000)),(1+4*xb,F(814,1000))]:
        assert cap*cap*rad>1
    assert 1-4*xb**2-22*xb**4-F(1)/F("1.0795")<F("0.0022")
    A=[susceptibility(n,F("0.0119")) for n in range(5)]
    upp=[F("1.0125"),F("1.0184"),F("1.0247")]
    for m,n,cap in zip((2,3,4),(8,15,22),upp):
        cost=through_cap(B,m,F(2))
        assert A[m]<cap*(1-cost*(F("0.0022")+n*xb**4))
    rmax=F("1.0205")
    assert rmax*upp[0]<1+2*upp[0]*upp[1]*xlo**2
    assert rmax*upp[1]<1+3*(1-F("0.131")**2)*xlo**2
    assert rmax*upp[1]<1+3*xlo**2 and rmax*upp[2]<1+4*xlo**2
    assert upp[1]*xb<F("0.131")
    def valid(b,y):
        r=b/(4*y)
        V=(1-2*y*y)*F("1.001")
        tau=max(F(1),r*r*V)
        return (r<=rmax and tau<=F("1.02") and b<=B and
                r*r*tau*(1-4*y*y)*A[4]<=1 and r*(1-2*y*y)*A[2]<=1)
    b=F("0.5123")
    assert valid(b,F(12553,100000)) and valid(b,Y_OLD)
    assert b*F("1.02028")*F("1.00925")<F("0.528")
    assert rmax**2*F("0.9686")*F("1.001")<F("1.010")
    assert B*rmax*F("1.010")<F("0.529")
    lo,hi=int(b*10**12),int(B*10**12)+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if valid(F(mid,10**12),Y_OLD):
            lo=mid
        else:
            hi=mid
    print("sharp hand, 4y=b*: included lower grid point",F(lo,10**12))


def rung_lift():
    b=F("0.513")
    y=F("0.5021")/4
    R=b/(4*y)
    C,D=F("0.994"),F("1.006")
    g4,g2=1-4*y*y,1-2*y*y
    A2,A4=(susceptibility(m,F("0.0119")) for m in (2,4))
    assert C+D==2 and C/R<1 and D/R<1
    assert R<F("1.02172") and R*R<F("1.04392")
    assert g4<F("0.93698") and g2<F("0.96849")
    assert R*R*g4*A4<C and R*R*g4*F("1.010")<1
    assert max(R*g4*A4,R*R*g4*F("1.010"))*D<C
    assert max(R*g2*A2,R*R*g2*F("1.001"))*C<D and R*g2*A2<1
    assert F("1.04392")*F("0.93698")*F("1.010")*D<C
    assert F("1.04392")*F("0.96849")*F("1.001")*C<D
    r4=F("0.997"); xlo=F("0.5116")/4
    assert r4*R*F("1.0125")<1+2*F("1.0125")*F("1.0184")*xlo**2
    assert R*F("1.0184")<r4*(1+3*(1-F("0.131")**2)*xlo**2)
    assert R*F("1.0184")<1+3*xlo**2 and R*F("1.0247")<r4*(1+4*xlo**2)
    assert finite_loss(b,28)<F("0.0000485")<1-y/Y_OLD


def main():
    guard()
    analytic_checks()
    leaf_refinements()
    absolute_checks()
    alternate_absolute_checks()
    deletion_checks()
    lower_walk_check()
    rung_path_floor()
    finite_checks()
    sharp_hand()
    rung_lift()
    for y in (F(251, 2000), Y_OLD):
        b = lower_grid(y, 10**12)
        assert passes(b, y) and not passes(b + F(1, 10**12), y)
        assert passes(F(409, 800), y)
        root, child, rung, across = factors(y)
        # Comparing powers identifies the active radical without extracting a root.
        assert root >= child and root*root >= child*across and root >= rung*rung
        assert 1 < 1/root < F(51, 50)**2
        assert max(F(1), across/root) <= F(51, 50)
        print("4y", 4*y, "included lower grid point", b, "active factor", root)
    guard()


if __name__ == "__main__":
    main()
