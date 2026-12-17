"""Finite diagnostics for HD54. Python 3 and NumPy. No simulation."""
from fractions import Fraction as F
from itertools import product
from math import erf, exp, log, log1p, sqrt
import numpy as np


def constants():
    lo = 1024
    t = F(596, 10000)
    assert t**4 > F(1, 43**3)
    a = 1 + F(1, 86) + 4 * F(44, 43) * t / (1 - F(4, lo))
    assert a < F(1257, 1000)
    b = 3 * F(1257, 1000) * F(lo + 1, lo)
    assert b < F(3775, 1000)
    assert 1 / (1 - F(3771, 1000*lo)) < F(44, 43)

    def lower_log(x):
        y = (x - 1) / (x + 1)
        return 2 * sum(y**(2*j+1) / (2*j+1) for j in range(5))

    lb = 5*lower_log(F(2)) + lower_log(F(11, 8))
    assert lb > F(3775, 1000)
    print("rational bounds on A, B, log(44) (display rounded)", *(f"{float(v):.7f}" for v in (a,b,lb)))
    # Direct iteration of the upper map, using the rounded second time.
    for m in [1024, 1025, 1026, 1027, 20261, 100003]:
        u = (7*m+3)//4
        for x in [1/44, 1/400, 1e-10]:
            y = x
            for _ in range(3):
                g = (1+1/m) * log1p(y) + log1p(y**(u/m))/(2*m-u)
                y = np.expm1(g)
            assert (m+1)*log(y/x) < 3.775
    print("rounded one-step upper map within bound")


def crossing():
    # Two-dimensional classical Ising cylinder with periodic spatial ring.
    # T_b^a and T_a^b count the identical torus after rotating its spins.
    worst = -1e9
    missing = -1e9
    total = 0
    for J in (0.24, 0.42, 0.61):
        g, w = {}, {}
        for b in range(3, 9):
            X = np.array(list(product((-1,1), repeat=b)), dtype=float)
            E = np.sum(X*np.roll(X, 1, axis=1), axis=1)
            T = np.exp(J*(X @ X.T + (E[:,None]+E[None,:])/2))
            v = np.linalg.eigvalsh(T)
            assert min(v) > -1e-11*v[-1]
            for a in range(3, 9):
                g[a,b] = log1p(sum((v[:-1]/v[-1])**a))
                w[a,b] = g[a,b]+a*log(v[-1])
        assert max(abs(w[a,b]-w[b,a]) for a,b in w) < 1e-10
        for t,u,b,h in product(range(3,9), repeat=4):
            if not u < b < h:
                continue
            total += 1
            old = (h/b)*g[t,b]
            correction = t*(h-b)/(b*(b-u))*(g[u,b]-g[b,u])
            crossed = g[h,t] - h/b*g[b,t]
            res = g[t,h]-(old+correction+crossed)
            worst = max(worst, res)
            missing = max(missing, res+correction)
    assert worst < 1e-10 and missing > 1e-4
    print(f"Ising signed increments {total}, max residual <1e-10, deleting convex term fails by >1e-4")


def P(x, z=F(2,5)):
    return ((x-z)/(F(1,2)-z))**2


def heat(x, k):
    return 5000*x**k


def exact_mixture(x, p):
    # Kernel with respect to stationary probability, one nontrivial eigenvalue.
    pi = (1-p,p)
    expected = x**8 * P(x)**2
    normalizer = 36 + sum(abs(c)*(1+x**(2*l)) for c,l in ((16,4),(-80,5),(100,6)))
    mass = mean = F(0)
    for i,j in product(range(2), repeat=2):
        def K(l):
            return 1+x**l*(int(i==j)/pi[j]-1)
        c = 16*K(4)-80*K(5)+100*K(6)-36
        d = 16*K(4)**2+80*K(5)**2+100*K(6)**2+36
        prob = pi[i]*pi[j]*d/normalizer
        value = normalizer*c**2/d
        assert 0 <= value <= 232*normalizer
        mass += prob
        mean += prob*value
    assert mass == 1 and mean == expected
    return expected


def edge():
    x = F(2,5)
    for y in (x,F(39,100),F(41,100)):
        assert heat(y,8) <= 5 and heat(y,8)*P(y)**2 < F(1,256)
        assert heat(y,12) > F(1,44) and heat(y,16) < F(1,44)
    assert F(5,256) < F(1,44)
    print("5000 equal levels x=2/5; S8 S12 S16", *(f"{float(heat(x,k)):.7f}" for k in (8,12,16)))
    for p in (F(1,2),F(1,10),F(1,10**12)):
        assert exact_mixture(x,p)==0
        assert exact_mixture(F(1,2),p)==F(1,256)
        for n in [4,32,1024]:
            assert exact_mixture(1-F(1,n),p)>F(1,256)
    print("exact mixture, rare probability through 1e-12, edge equality and collapsing levels detected")
    # Test saturation, and adding a direction orthogonal to the visible probes.
    hidden = F(1,2)
    spectrum = [x, hidden, x*hidden]
    assert sum(z**8*P(z)**2 for z in spectrum) >= F(1,256)
    assert P(F(1))**2 == 1296
    print("omitting hidden bit reverses decision, omitting vacuum subtraction adds 1296")
    eps = .25
    upper = (eps*exp(1-eps))**16
    repeated = erf(sqrt(eps/2))
    assert upper < 1e-4 and repeated > .3
    print(f"32 independent Gaussian lower-tail upper bound {upper:.8f}, one shared {repeated:.6f}")


if __name__ == "__main__":
    # Independent exact Bernstein certificate on x in [2/5,1].
    from math import comb
    def bernstein(lo,hi):
        # Polynomial 2+(10x-4)^4-750x^8 on a local unit interval.
        a = [F(2)*(j==0) + (comb(4,j)*(10*lo-4)**(4-j)*(10*(hi-lo))**j if j<=4 else 0)
             - 750*comb(8,j)*lo**(8-j)*(hi-lo)**j for j in range(9)]
        return [sum(a[j]*F(comb(i,j),comb(8,j)) for j in range(i+1)) for i in range(9)]
    floor = min(min(bernstein(F(k,100),F(k+1,100))) for k in range(40,100))
    assert floor > 0 and 750*F(2,5)**8<2
    assert 2+(10*F(1,2)-4)**4 < 800*F(1,2)**8
    assert F(17,750) < F(1,44)
    print("minimum Bernstein coefficient", floor, "coefficient 800 fails at 1/2")
    constants()
    crossing()
    edge()
