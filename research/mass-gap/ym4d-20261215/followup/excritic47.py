"""XC47. Finite structural controls, using only the standard library."""
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import cos, exp, fsum, log, pi, prod, sin


def log_interval(x):
    # Rational enclosure via log x = 2 atanh((x-1)/(x+1)).
    z = (x-1)/(x+1)
    assert abs(z) < F(1, 2)
    n = 16
    y = sum(2*z**(2*k+1)/(2*k+1) for k in range(n))
    tail = 2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z))
    return y-tail, y+tail


def sign_circle():
    # Enumerate four actual transitions, without the affinity or sign formulas.
    r = F(1, 5)
    law = {w: prod((1+r*w[k-1]*w[k])/2 for k in range(4))
           for w in product([-1, 1], repeat=4)}
    H = sum(law.values())
    assert H == 1+r**4
    def marg(indices):
        out = defaultdict(F)
        for w, t in law.items():
            out[tuple(w[i] for i in indices)] += t/H
        return lambda w: out[tuple(w[i] for i in indices)]
    x, xz, xy = marg([0]), marg([0, 1, 3]), marg([0, 2])
    def info(w):
        return log_interval(law[w]/H*x(w)/(xz(w)*xy(w)))
    lower, upper = [sum(law[w]/H*info(w)[i] for w in law) for i in (0, 1)]
    d0, d1 = log_interval((1+r*r)/H)
    assert d1*F(1004, 1000) < lower <= upper < d0*F(1005, 1000)
    print("four-step sign ratio in (1.004, 1.005), rational enclosure")


def classes(p):
    f = F(1, p)-F(1, p*p)+F(1, p**3)
    t = F(1, p**4)
    c = (1-F(1, p))/(1-f+p*t)
    dist = [t, f-t, 1-f]
    k = [1+c*(f-i+p*(o-t)) for i, o in [(1,1), (1,0), (0,0)]]
    assert sum(x*y for x, y in zip(dist, k)) == 1
    assert min(k) == F(1,p)
    return dist, k, c/p**2


def convolution():
    p = 3
    dist, k, lam = classes(p)
    vectors = list(product(range(p), repeat=4))
    def part(x):
        a,b,c,d = x
        return 0 if not any(x) else 1 if (a*b+c*c-2*d*d)%p == 0 else 2
    K = {x:k[part(x)] for x in vectors}
    assert [F(sum(part(x)==i for x in K), len(K)) for i in range(3)] == dist
    for x in K:
        conv = sum(K[y]*K[tuple((a-b)%p for a,b in zip(x,y))] for y in K)/len(K)
        assert conv == 1+lam*(K[x]-1)
        assert conv != 1+lam*p*(K[x]-1)  # wrong normalization
    print("quadric p=3 full exact convolution, altered eigenvalue rejected")


def heat_ratio(p):
    dist, k, lam = classes(p)
    def power(t):
        return [1+lam**(t-1)*(x-1) for x in k]
    H2, H4 = power(2)[0], power(4)[0]
    with localcontext() as ctx:
        ctx.prec = 55
        def dec(x):
            return D(x.numerator)/D(x.denominator)
        def a(t):
            terms = [(w*x*y/H4, y) for w,x,y in zip(dist, power(t), power(4-t))]
            assert sum(w for w,_ in terms)==1
            return sum(dec(w)*dec(y).ln() for w,y in terms)
        B = 2*a(3)-3*a(2)+dec(H4).ln()
        # Tensor with an independent slow sign. The homogeneous circle has
        # uniform marginal, hence I=2 a_s-h_j. Compute its B from both arcs.
        u = 1-F(1, p**3)
        Hs = 1+u**4
        def moment(t):
            return sum(dec((1+e*u**t)*(1+e*u**(4-t))/(2*Hs))*
                       dec(1+e*u**(4-t)).ln() for e in [-1,1])
        Btot = B+2*moment(3)-3*moment(2)+dec(Hs).ln()
        I = 2*(a(2)+moment(2))-dec(H4*Hs).ln()
        b = Btot/(Btot+I)
        saving = 1-dec(H4*Hs).ln()/dec(H2*(1+u**2)).ln()
        assert saving >= b/(2-b)
        return B/dec(H2/H4).ln(), saving/b


def late():
    for m in [8, 16, 32, 64]:
        s = 2*m*(m.bit_length()-1)
        x, y = F(1, 2)**(2*s), (1-F(1,m**3))**(2*s)
        w = F(1, 2)**(2*m)
        c = (x+w*y)/(1+F(1,2)**m)**2
        step = (x/4+w*y*(1-F(1,m**3))**2)/(x+w*y)
        assert c < 2*w and 1-3*F(1,m**3)<step<1
        assert x/4/x == F(1,4)
        print(f"m={m} squared return {float(c):.6g} next ratio {float(step):.9f}")


def rotation():
    # Conditional antipodal fields e^(+-beta x_0) at a rotated link.
    beta, d = 8, 14
    # At x_0=0 the signed difference along the orbit is sinh(beta sin(t/beta)).
    # Differentiate its Taylor series using f'=cos(t/beta)g, g'=cos(t/beta)f.
    from math import factorial
    c = [F((-1)**(i//2), factorial(i)*beta**i) if i%2==0 else F(0)
         for i in range(d)]
    f, g = [F(0)], [F(1)]
    for i in range(d):
        f.append(sum(c[j]*g[i-j] for j in range(i+1))/(i+1))
        g.append(sum(c[j]*f[i-j] for j in range(i+1))/(i+1))
    def val(coef, x):
        return fsum(float(z)*x**i for i,z in enumerate(coef))
    df = [i*z for i,z in enumerate(f) if i]
    from math import sinh, cosh
    for t in [-1., -.5, 0., .25, 1.]:
        assert abs(val(f,t)-sinh(beta*sin(t/beta))) < 1e-10
        assert abs(val(df,t)-cosh(beta*sin(t/beta))*cos(t/beta)) < 1e-9
    angles = [pi*i/(d+1) for i in range(2*d+2)]
    left = fsum((sin(t)*val(df,cos(t)))**2 for t in angles)
    right = fsum(val(f,cos(t))**2 for t in angles)
    assert 0 < left < d*d*right
    # A highest harmonic attains the degree factor exactly.
    assert abs(fsum((d*sin(d*t))**2 for t in angles)/fsum(cos(d*t)**2
               for t in angles)-d*d)<1e-9
    print("rotation Taylor value and derivative, Parseval degree factor")


if __name__ == "__main__":
    sign_circle()
    convolution()
    for p in [3, 11, 101, 1009, 1000003]:
        ratio, cost = heat_ratio(p)
        assert 0 < ratio < 2
        print(f"p={p} quadric ratio {ratio:.9f} product saving/b {cost:.9f}")
    assert ratio > D("1.999") and cost < D(".501")
    late()
    rotation()
