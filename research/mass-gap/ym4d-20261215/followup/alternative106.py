"""Finite self-tests of AP106. Python standard library, no stochastic inputs."""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, pi, sqrt


def margins():
    # All listed decimals represent rationals. The root bounds follow by squaring.
    a0, a1 = Q(".6495"), Q(".6496")
    assert a0**2 < Q(3, 4)**3 < a1**2
    assert (1 - (1 + Q(".042")) * a0 / 3) ** 2 < Q(3, 5)
    assert a0 * Q("1.25")**2 > 1
    v, vmax, n = Q(".042"), Q("2.25"), Q(".205")
    B, C = Q(".04"), Q(".25")
    assert n*n > v and vmax*n < Q(".465") and vmax*vmax + v < Q("5.11")
    assert Q(3, 8) * Q(3, 4)**3 / 4 < B
    assert v*(1+2*C**2) < Q(".064")
    assert v*B**2 < Q(".000068") and Q(".465")*n*B**2 < Q(".000153")
    assert v**2 + C**2 * vmax**2*v < Q(".124")**2
    for a, sup, cut, coef, goal in ((".205", "2.25", ".046", ".027", ".0015"),
                                    (".465", "5.11", ".105", ".060", ".0024")):
        a, sup, cut, coef, goal = map(Q, (a, sup, cut, coef, goal))
        assert a*a*v + B*B*sup*a*vmax*n < cut**2
        assert (a*Q(".124")*2/(1-C)) * (n*cut/(1-B)) < coef*coef
        assert a*Q(".465")*B**2 + 2*coef*B*(B+C) + 2*(v*B**2)**2 < goal
    z, x = Q("1.02"), Q("1.17")
    # exp(1/2) <= sum through degree 3 plus fourth term times 10/9.
    assert 1 + Q(1,2) + Q(1,8) + Q(1,48) + Q(10,9*384) < Q("1.65")
    y = z*Q("1.65")*x
    bound = 1 + Q(".0644")*y + Q(".0045")*y**2 + Q(".0024")*y**3
    assert bound < x
    assert z*(x*x-1) < 1-1/Q("1.625")  # exp(1/2) > 1+1/2+1/8
    print("Rational margins verified, exploration upper %.9f, log input %.9f" %
          (float(bound), float(z*(x*x-1))))


def fourier():
    # Finite torus geometry, tested on the actual curl multiplier (zero mode removed).
    err = 0.0
    for n in (12, 16, 24):
        d = [complex(cos(2*pi*j/n), cos(pi/2-2*pi*j/n)) - 1 for j in range(n)]
        d[0] = 0j
        P, T = [], []
        for x in d:
            pairs = [(abs(y)**2 + abs(z)**2, z) for y,z in product(d, repeat=2)]
            P.append(sum(u/(u+abs(x)**2) for u,_ in pairs if u or x))
            T.append(sum(-x*z.conjugate()/(u+abs(x)**2) for u,z in pairs if u or x))
        def mode(a, i):
            return sum(v * (d[k]+1).conjugate()**i for k,v in enumerate(a))/n**3
        err = max(err, abs(mode(P,0) - 2*(1-1/n**3)/3))
        for i in range(1,n//2):
            err = max(err, abs(mode(T,i)-(mode(P,i-1)-mode(P,i))/4))
    assert err < 1e-12
    print("Finite curl multipliers at 12, 16, 24 agree within 1e-12")


def zeta(a, sign):
    b = a[:]
    bit = 1
    while bit < len(a):
        for mask in range(len(a)):
            if mask & bit:
                b[mask] += sign * b[mask^bit]
        bit *= 2
    return b


def projections():
    # A cyclic doubled word, two slots per crossing, four crossings.
    a = [((m*1729) ^ (m>>4))%97-48 for m in range(1<<16)]
    f = zeta(a, 1)
    direct = zeta([f[m+256*m] for m in range(256)], -1)
    folded = [0]*256
    for m,w in enumerate(a):
        folded[(m&255) | (m>>8)] += w
    assert direct == folded
    assert direct[255] != a[-1]
    print("65536 lifted supports, 256 exact masks, direct inversion agrees with folding")


def mul(A,B):
    return [[sum(i*j for i,j in zip(row,col)) for col in zip(*B)] for row in A]


def trace(A):
    return sum(row[i] for i,row in enumerate(A))


def synthetic():
    # Three signs p,q1,q2 on independent rows. Mean feature (1,0),
    # random feature (1+x/8,x/8). Global scalar factors cancel in the defect.
    states = list(product((-1,1), repeat=3))
    def K(x,y):
        return (8+x)*(8+y)+x*y
    def ratio(coupled, word):
        def w(x):
            p,q,h = x
            return 32 + 3*q*h + coupled*(p*q+2*p*h+p*q*h)
        matrices = {}
        for i,a,b in product((1,2),(0,1),(0,1)):
            matrices[i,a,b]=[[w(x)*K(x[0],y[0])**a*K(x[i],y[i])**b
                              for y in states] for x in states]
        result = Q(1)
        for m in range(256):
            T = [matrices[i,(m>>(2*t))&1,(m>>(2*t+1))&1] for t,i in enumerate(word)]
            M = mul(mul(T[0],T[1]),mul(T[2],T[3]))
            d = Q(trace(M)**2,trace(mul(M,M)))
            if m==85:
                assert d > 1  # The repeatedly charged surviving base.
            if any((m>>(2*t))&3 == 0 for t in range(4)):
                assert d == 1  # A missing crossing cuts the cycle.
            result *= d if m.bit_count()%2==0 else 1/d
        return result
    nonzero = 0
    for word in product((1,2),repeat=4):
        assert ratio(0,word)==1
        nonzero += ratio(1,word)!=1
    assert nonzero==16
    print("Exact trace ratios, 8192 word/mask cases. Positive base, independent sums zero, 16/16 coupled sums nonzero")


def controls():
    # An independent hidden bit changes log heat by at most log 2.
    # For L=2^j and tau=j, the integer massless cube lower bound is (L//(12*j))^3.
    for j in (16,24,32):
        L = 2**j
        assert 1 < 1+exp(-j/(L*L)) <= 2
        assert (L//(12*j))**3 > 4*L
    print("Hidden bit factor at most 2, massless mode counts exceed 4L on three control sizes")


if __name__ == "__main__":
    margins()
    fourier()
    projections()
    synthetic()
    controls()
