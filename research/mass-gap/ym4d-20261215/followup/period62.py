"""PE62 algebraic and floating-point controls. Python 3 and NumPy."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, log, log1p, sqrt
import numpy as np


def square():
    # Exact Q8 sum. At the last edge use a pin of norm one and scalar 3/5.
    group = [tuple(F(sign * (i == j)) for i in range(4))
             for j in range(4) for sign in (-1, 1)]

    def mul(p, q):
        a,b,c,d = p
        e,f,g,h = q
        return (a*e-b*f-c*g-d*h, b*e+a*f-d*g+c*h,
                c*e+d*f+a*g-b*h, d*e-c*f+b*g+a*h)

    def inner(p, q):
        return sum(x*y for x,y in zip(p, q))

    def coefficients(pin):
        # power-series division of E[Z_0 exp(t U)] / E[exp(t U)]
        last = [mul(g, pin) for g in group]
        edges = [[inner(x, y) for y in group] for x in group]
        final = [[inner(x, y) for y in group] for x in last]
        d = [F(0)]*4
        n = [F(0)]*4
        for a,b,c,k in product(range(8), repeat=4):
            z = edges[a][b]
            u = z+edges[b][c]+edges[c][k]+final[k][a]
            h = F(1, 8**4)
            for j in range(4):
                d[j] += h
                n[j] += z*h
                h *= u/(j+1)
        out = []
        for j in range(4):
            out.append((n[j]-sum(out[i]*d[j-i] for i in range(j)))/d[0])
        return out

    ident = coefficients((1,0,0,0))
    tilted = coefficients((F(3,5), F(4,5),0,0))
    assert ident[:3] == tilted[:3] == [0, F(1,4), 0]
    # Distinct square legs give the scalar holonomy times (1/4)^3.
    assert tilted[3] - ident[3] == (F(3,5)-1)/64
    print("Q8 square  linear", ident[1], "cubic change", tilted[3]-ident[3])


def composition():
    # Finite Gibbs ring. Check composition of 6 commuting noise channels
    # directly against the projected moment bounds at all orders needed.
    configs = np.array(list(product([-1,1], repeat=6)))
    p = np.exp(.34*(configs*np.roll(configs, 1, axis=1)).sum(axis=1)
               + configs @ np.linspace(-.3,.22,6))
    p = (p/p.sum()).reshape([2]*6)
    def rotate(i,x):
        return .984*x+.016*np.flip(x,i)
    def moment(k,g,f):
        return (f*(g/f)**k).sum()
    vals = [p]
    for i in range(6):
        vals.append(rotate(i,vals[-1]))
    k = 2
    for i in range(6,0,-1):
        a = moment(k,vals[i],p)
        b = moment(2*k,vals[i],vals[i-1])
        c = moment(2*k-1,vals[i-1],p)
        d = moment(2*k,rotate(i-1,p),p)
        assert a*a <= b*c+1e-12 and b <= d*(1+1e-12)
        k = 2*k-1
    print("six channels  log second moment %.9f  highest order %d" %
          (log(moment(2,vals[-1],p)),k+1))


def poisson():
    # Independent posterior signs with different probabilities at two times.
    def moments(p,q):
        m = F(0)
        s = F(0)
        for a,b,c,d in product([0,1], repeat=4):
            prob = ((p if a else 1-p)*(p if c else 1-p)
                    *(q if b else 1-q)*(q if d else 1-q))
            score = (a-b)*(c-d)
            m += prob*score
            s += prob*score**2
        assert m == (p-q)**2
        return m,s
    m1,s1 = moments(F(1,2),F(1,2))
    m2,s2 = moments(F(4,5),F(1,6))
    assert m1 == 0 and s1 > 0
    m,s = (m1+m2)/2, (s1+s2)/2
    # Two intervals of length 1, intensity 2. Sum Poisson(4) probabilities.
    prob = exp(-4)
    first = second = 0.
    for j in range(70):
        first += prob*float(1-m/2)**j
        second += prob*float(1-m+s/4)**j
        prob *= 4/(j+1)
    assert abs(first-exp(-2*m)) < 1e-13
    assert abs(second-exp(-4*m+s)) < 1e-13
    print("posterior Poisson  first %.9f  second %.9f" % (first,second))


def oscillator(z):
    t = 2*(log1p(z*z)-log1p(-z*z))
    a,b = (1+sqrt(3))/2,(1-sqrt(3))/2
    change = (-b*(1+a)*expm1(a*t)+a*(1+b)*expm1(b*t))/(a-b)
    return -log1p(-z*z), .5*log1p(change), t


def determinant(t,n):
    # Independent check using the Gaussian vector at time midpoints.
    step = t/n
    r = step*(np.arange(n)+.5)
    k = np.exp(.5*(r[:,None]+r))*(2-np.exp(-np.minimum.outer(r,r)))
    return np.log(np.diag(np.linalg.cholesky(np.eye(n)+step*k/2))).sum()


def checks():
    for z in (.08,.45,.89):
        g,f,t = oscillator(z)
        coarse = determinant(t,48)
        fine = determinant(t,96)
        assert f/6 <= g <= 8*f
        assert abs(fine-f) < abs(coarse-f)
        assert abs((4*fine-coarse)/3-f) < 2.e-6
        print("oscillator z %.2f  G %.9f  F %.9f  extrapolated %.9f" %
              (z,g,f,(4*fine-coarse)/3))
    for length in (128,1024,8192):
        tau = 5*log(length)
        z0 = exp(-np.pi*tau/length)
        zg = exp(-tau/2)
        print("L %4d  massless first mode F %.8g  g=1 zero momentum F %.8g" %
              (length, oscillator(z0)[1], oscillator(zg)[1]))
    for z in (F(1,100), F(999999,1000000)):
        p = F(1,10**20)
        pi = [1-p,p]
        kernel = [[z*int(i==j)+(1-z)*pi[j] for j in range(2)] for i in range(2)]
        m = [[kernel[i][j]*kernel[j][i] for j in range(2)] for i in range(2)]
        norm = sum(map(sum,m))
        assert norm == 1+z*z
        rare = sum(m[1])/norm
        assert rare == (p+(1-p)*z*z)/(1+z*z)
        print("hidden bit z %.6f  stationary %.2g  thermal %.10g" %
              (float(z),float(p),float(rare)))


if __name__ == "__main__":
    square()
    composition()
    poisson()
    checks()
