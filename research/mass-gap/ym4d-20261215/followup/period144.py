"""Finite controls for PW144. Run with python3 -B -W error period144.py."""
from fractions import Fraction as F
from math import atanh, cos, exp, fsum, log, pi, sin, sqrt


def close(a, b, eps=3e-11):
    assert abs(a-b) <= eps * (1+abs(a)+abs(b)), (a, b)


def constants():
    assert 19*48*36 < 182**2
    assert F(182, 10**5) < F(2, 1000)
    assert (3/2)**2*exp(-5) < .02
    assert 500*exp(-12) < .5
    assert 2*500**4*exp(-48) < 2e-10
    assert exp(2e-10)-1 < 1e-9
    assert 1-.50175-.002-2e-9 > .49
    assert -log(.50175+.002)/2-1e-9 > .34
    assert F(48*27, 19) < 69
    assert 3+12/16 <= 4 and (1+4/16)**2 <= 2
    for k in (2,3,8):
        p = [F(2,5),F(3,5)]
        q = [F(1,7),F(6,7)]
        z = [F(4,9),F(5,9)]
        def moment(i, first, second):
            return sum(y*(x/y)**i for x,y in zip(first,second))
        assert moment(k,p,z)**2 <= moment(2*k,p,q)*moment(2*k-1,q,z)
        def aff(first, second):
            return sum(sqrt(x*y) for x,y in zip(first,second))
        assert aff(p,z) <= aff(q,z)**(1-1/k)*float(moment(k,p,q))**(1/(2*k))
    for denom, k in [(44,32),(4,16)]:
        x = denom**(-1/k)
        assert (1+x*x)/(1+x)**2 < .50175
        print("threshold", denom, k, (1+x*x)/(1+x)**2)
    assert 1/(1+21*exp(-2*pi/32)) < .06
    for r in [F(1,2), F(99,100), F(9999,10000)]:
        one = (1+r*r)/(1+r)**2
        assert one-F(1,2) == (1-r)**2/(2*(1+r)**2)
        assert float(one)**1000 < 1e-240


def sphere():
    # An independent check on one spherical link. X is a fair sign.
    # The density given X is 1 + X*a*z where z is a real coordinate.
    # Heat changes a to a*exp(-3s). Quadrature uses the S^3 Haar law.
    q = 4096
    grid = [(cos((i+.5)*pi/q), 2*sin((i+.5)*pi/q)**2/q) for i in range(q)]
    def avg(f):
        return fsum(w*f(z) for z, w in grid)
    close(avg(lambda z: z*z), .25)
    for a in [.04,.35,.7,.97]:
        c = avg(lambda z: sqrt(1-(a*z)**2))
        h = (1+c*c)/2
        info = avg(lambda z: (1+a*z)*log(1+a*z))
        force = a*a*avg(lambda z: (1-z*z)/(1-(a*z)**2))
        close(force, 3*a*avg(lambda z: z*atanh(a*z)))
        # H' from smoothing both copies and its affinity-weighted square.
        derivative = 3*a*a*c*avg(lambda z: z*z/sqrt(1-(a*z)**2))
        close(derivative, a*a*c*avg(lambda z: (1-z*z)/(1-(a*z)**2)**1.5))
        assert h >= exp(-2*info)
    for r in [.01,1,8,80]:
        norm = avg(lambda z: exp(r*(z-1)))
        def tilted(f):
            return avg(lambda z: f(z)*exp(r*(z-1)))/norm
        def ell(z):
            return r*r*(1-z*z)-3*r*z
        close(tilted(ell),0)
        assert tilted(lambda z: ell(z)**2) <= 48*r*r
        close(r*tilted(lambda z:1-z*z),3*tilted(lambda z:z))


def replication():
    prior = [F(i,10) for i in (1,2,3,4)]
    coll = sum(p*p for p in prior)
    weight = [p*p/coll for p in prior]
    assert coll >= F(1,4) and sum(weight) == 1
    assert sum(w*log(p) for p,w in zip(prior,weight)) >= -log(4)
    # The two settings have different conditional means.
    values = [F(i,9) for i in range(4)]
    assert sum(p*z for p,z in zip(prior,values)) != sum(w*z for w,z in zip(weight,values))
    # Independent conditional draws estimate a square without a diagonal term.
    vals = ((F(2,5),3), (F(3,5),-1))
    assert sum(p*q*u*v for p,u in vals for q,v in vals) == sum(p*u for p,u in vals)**2
    assert sum(p*u*u for p,u in vals) > sum(p*u for p,u in vals)**2
    for j in (1,7,100):
        # K=P+r(I-P), P rank one, arbitrarily skew stationary mass
        # via the unit vector ((1-m^2)/(1+m^2),2m/(1+m^2)) in absolute value.
        m = 2*j
        v = [F(m*m-1,m*m+1), F(2*m,m*m+1)]
        r = F(7,10)
        k = [[(1-r)*x*y+r*(i==l) for l,y in enumerate(v)] for i,x in enumerate(v)]
        z = sum(x*x for row in k for x in row)
        a = sum(k[i][j]*k[l][h]*k[i][h]*k[l][j] for i in range(2) for j in range(2)
                for l in range(2) for h in range(2))
        assert z==1+r**2 and a/z**2==(1+r**4)/(1+r**2)**2


def gauge_check():
    # Character calculation on a four-edge cycle with binary vertex gauges.
    for mask in range(16):
        chars = []
        for vertex in range(16):
            parity = sum(((vertex >> e) ^ (vertex >> ((e+1)%4))) & 1
                         for e in range(4) if mask & (1<<e))
            chars.append((-1)**parity)
        assert sum(chars) == (16 if mask in (0,15) else 0)


if __name__ == "__main__":
    constants()
    sphere()
    replication()
    gauge_check()
    print("PW144 finite controls passed")

# The charge on the longer-deletion interval, using log(8)<2.08.
from fractions import Fraction as Rational
from math import factorial
x = Rational(208,100)
assert sum(x**i/factorial(i) for i in range(13)) > 8
assert Rational(558,10**7)*63**3 - x > Rational(1187,100)
