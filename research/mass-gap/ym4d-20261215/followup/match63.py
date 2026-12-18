"""MA63. Finite algebraic and discrimination self-checks, no fitted data."""
from fractions import Fraction as Q
from math import asinh, cos, exp, log, pi, sin, sinh

def density(c, lam, sign, mass):
    return 1 + 2*sign*mass*(c-lam)/(1-2*lam*c+lam*lam)

def main():
    cnt = 0
    for i in range(21):
        lam = Q(i,20)
        for sign in (-1,1):
            mass = (1+sign*lam)/2
            for j in range(-20,20):
                c = Q(j,20)
                v = density(c,lam,sign,mass)
                assert v >= 0
                if sign == 1:
                    assert v-density(-1,lam,sign,mass) == (
                        2*mass*(1-lam)*(1+c)/((1+lam)*(1-2*lam*c+lam**2)))
                for k in range(-10,1):
                    u = Q(k,20)
                    assert (1-c)*v <= 8*density(u,lam,sign,mass)
                    cnt += 1
    print("Exact conditional comparisons", cnt)
    # A mean-zero Markov sign with one-step eigenvalue x.
    # On [0,w] use (s_0 +/- s_w)/sqrt(2+/-2*x**w).
    for x in (Q(1,7), Q(11,13), Q(99,100)):
        for w in (2,4,10):
            lam = x**w
            for sign in (-1,1):
                for n in range(1,8):
                    raw = sum((1 if i==0 else sign)*(1 if j==0 else sign)
                              *x**abs(n*w+j-i) for i in (0,w) for j in (0,w))
                    raw /= 2+2*sign*lam
                    assert raw == sign*(1+sign*lam)*lam**(n-1)/2
                    assert raw != sign*(1+sign*lam)*lam**n/2
    print("Endpoint stride n-1 exact. Shift to n rejected")
    for w in (1,2,4,5,11):
        for k in range(1,257):
            p = pi*k/256
            E = 2*asinh(sin(p/2))
            assert abs(sin(w*p/2)) <= sinh(w*E/2)+1e-13
    assert sin(pi/4) > sinh(asinh(sin(pi/4))/2)
    # Density 1/max|q|^2 in [-1,1]^4, normalized by 32.
    # Projecting over t gives 4/r-2 for r=max|p|.
    for r in (Q(1), Q(1,2), Q(1,8), Q(1,64)):
        joint = 64*r**2/2
        tangential = 24*(2*r**2-Q(2,3)*r**3)
        assert joint <= tangential <= 48*r**2
        assert joint == 32*r**2
    print("Aliased scalar cone holds. Half rate rejected. Power two saturated")
    # The atom and a unit collapsing sign defeat the same polynomial upper.
    for g in (1e-2,1e-4,1e-6):
        assert (1+1/g)**2*exp(-1) > 100
        t = 8*log(1/g)
        corr = lambda u: exp(-u) + g*g*exp(-g*u)
        assert corr(t+1)/corr(t) > .98
        for s in (0,1,t,1/g,5/g):
            assert (1+s)**2*corr(s) < 4
    assert (1+100)**2 > 100
    print("Static and unit collapsing modes rejected. Small slow overlap survives late")
if __name__ == "__main__":
    main()
