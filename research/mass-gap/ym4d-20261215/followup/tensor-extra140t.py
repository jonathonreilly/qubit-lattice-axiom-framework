"""FH140. Rational controls for curl cancellation, conditional centering and a seam."""
from fractions import Fraction as F
from math import comb


def sphere_even(k):
    # E[X_1^(2k)] for Haar on S^3.
    return F(comb(2*k,k),4**k*(k+1))


def derivative():
    # A single face weight 1+X_0/2 on S^3, test field (1+X_0/3) times
    # the Haar rotation E, E X_0 = X_1, E X_1 = -X_0.
    # Use unweighted Haar and log weight zero for divergence; then use
    # polynomial tests for the first and second score identities.
    # Here Y=X_1, E Y=-X_0. Integrate E[(1+X_0/3)Y^3 exp(t X_0)]
    # at order t^1. This retains the derivative of the vector field.
    # Use order t^0 for the term from that derivative.
    x4 = sphere_even(2)
    x2y2 = (sphere_even(1)-x4)/3
    assert x4 == 3*x2y2
    assert F(1,3)*x4 - x2y2 == 0
    assert -x2y2 != 0  # Omitting the divergence.
    # Frozen commuting quaternion rotations around a plaquette.
    for v in ((1,2,3,0),(1,2,5,7),(2,0,1,1)):
        speed = v[0]+v[1]-v[2]-v[3]
        # Cross terms of Re product of four unit exponentials.
        s = [v[0],v[1],-v[2],-v[3]]
        hess = sum(x*x for x in s) + 2*sum(a*b for i,a in enumerate(s) for b in s[:i])
        assert hess == speed**2
    assert sum(x*x for x in (1,2,3,0))>0


def score():
    # Conditional product versus conditioning down to a common observation.
    p = F(1,5)
    a = {0:1-p,1:p}
    z = {x:x-p for x in a}
    var = sum(a[x]*z[x]**2 for x in a)
    for u,v in ((1,1),(3,-2)):
        obs = sum(a[x]*a[y]*(u*z[x]+v*z[y])**2 for x in a for y in a)
        assert obs==(u*u+v*v)*var
    # The projected individual scores given only their sum are identical.
    assert sum(a[x]*a[y]*((z[x]+z[y])/2)**2 for x in a for y in a)==var/2 > 0


def orders():
    for h in (4,8,16,32):
        beta = h**6
        assert F(h*h,h**3)==F(1,h)
        assert F(h,h**3)==F(1,h*h)
        assert F(h*h,h**3)>F(1,h*h)  # Absolute sum on both path factors.
        assert F(h**5,beta*h**3)==F(1,h**4)
        assert F(h**3,beta)==F(1,h**3)
        assert F(h**2,h**3)*h==1   # Side h by h, n/h in units of sqrt(n)
        assert F(h**4,h**3)==h
        # Area t and side lengths as in the mixed-face sum.
        levels = [2**i for i in range(h.bit_length())]
        assert sum(F(h*b) for a in levels for b in levels if b<=a) <= 4*h*h
        # An h by h seam saturates the first-to-second norm comparison.
        assert (h*h)**2==h*h*(h*h)
        assert (h**3)**2>h*h*h**3


if __name__=="__main__":
    for test in derivative,score,orders:
        test()
        print(test.__name__, "ok")
