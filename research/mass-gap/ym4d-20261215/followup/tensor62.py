"""TT62. Exact small controls. This does not simulate the four-dimensional Wilson limit."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, pi, sqrt, fsum


def mul(x):
    y = Q(1)
    for a in x:
        y *= a
    return y


def block():
    # Two blocks, two signs per plane, two longitudinal planes. A common
    # hidden bit and independent block bits prevent a factorization shortcut.
    states = list(product((-1, 1), repeat=3))
    prob = {s: mul(Q(1+i*z, 2) for i, z in zip((Q(1, 4), 0, 0), s))
            for s in states}
    B = 2
    F = {s: [(Q(2*s[0]+(-1)**i*s[i//4+1], 4)-Q(1, 8))
             for i in range(8)] for s in states}
    pre = {(): prob}
    for k in range(8):
        for x in product((-1, 1), repeat=k):
            for sign in (-1, 1):
                pre[x+(sign,)] = {s: w*(1+sign*F[s][k]/B)/2
                                   for s, w in pre[x].items()}
    mass = {x: sum(w.values()) for x, w in pre.items()}
    second = {}
    for k in range(5):
        for x in product((-1, 1), repeat=k):
            second[x] = {s: sum(pre[y+x][s]
                                for y in product((-1, 1), repeat=4))
                         for s in states}
    total = Q(0)
    for i in range(8):
        var = Q(0)
        local = Q(0)
        err = Q(0)
        attempts = Q(0)
        for x in product((-1, 1), repeat=i):
            m = mass[x]
            L = pre[x] if i < 4 else second[x[4:]]
            p = sum(pre[x][s]*F[s][i] for s in states)/m
            l = sum(L[s]*F[s][i] for s in states)/sum(L.values())
            var += m*p*p
            local += m*l*l
            err += m*(p-l)**2
            attempts += m/sum(L.values())
            # p is also the normalized prediction from the two extensions.
            assert m*p == B*(mass[x+(1,)]-mass[x+(-1,)])
        assert attempts == 2**(i % 4)
        assert err + local == var
        total += err
    info = fsum(float(mass[x])*log(float(mass[x]/mass[x[:4]] /
                                           sum(second[x[4:]].values())))
                for x in product((-1, 1), repeat=8))
    assert 0 < float(total) < 2*B**2*info
    assert local < sum(prob[s]*F[s][7]**2 for s in states)
    print(f"Block projection cost {float(total):.8f}, bound {2*B**2*info:.8f}")


def strip():
    # Check decay of the harmonic influence and the exact scalar bookkeeping
    # with L0 growing in proportion to the initial longitudinal width.
    for j in range(40):
        assert 3*exp(-4*pi*(j+1)) < 2**(-10*(j+1))
    J = 40
    r0 = 2**(J+20)
    r, h, A, L = r0, 256*r0, Q(r0, 16), Q(r0, 2048)
    single = A/2**J-L
    for j in range(J):
        rho = Q(1, 2**(10*(j+1)))
        A, L = (Q(1, 2)-rho)*A-L-1, 1+rho*L
        h -= 32*(j+1)*r
        r //= 2
        assert h >= 128*r0 and A >= Q(r, 32)
    assert single < 0 < A
    print(f"Shrinking strip final margin / width {float(A/r):.8f}, single step fails")


def matrix_times(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace_power(t, n):
    a = t
    for _ in range(n-1):
        a = matrix_times(a, t)
    return sum(row[i] for i, row in enumerate(a))


def crossings():
    # Discrete open paths with nonuniform spatial weights. Independent
    # reference measures here use counting mass. T is diagonally similar
    # to a symmetric PSD matrix. Compare both closures to cyclic traces.
    w = [[Q(4, 5), Q(1, 3)], [Q(1, 3), Q(3, 5)]]
    spatial = [Q(1), Q(2, 3)]
    t = [[w[i][j]*spatial[j] for j in range(2)] for i in range(2)]
    floor = min(map(min, w))
    for l in (2, 3, 4, 5):
        arcs = {}
        for x in product((0, 1), repeat=l):
            ws = [w[a][b] for a, b in zip(x, x[1:])]
            arcs[x] = (mul(ws)*mul(spatial[i] for i in x), ws)
        Z = sum(z[0] for z in arcs.values())**2
        para = cross = shared = bound = Q(0)
        for x, (px, wx) in arcs.items():
            for y, (py, wy) in arcs.items():
                p = px*py
                A = w[x[-1]][x[0]]*w[y[-1]][y[0]]
                C = w[x[-1]][y[0]]*w[y[-1]][x[0]]
                no = mul(1-floor**2/(a*b) for a, b in zip(wx, wy))
                para += p*A
                cross += p*C
                shared += p*((1-no)*A+no*C)
                bound += p*no
        assert para == trace_power(t, l)**2
        assert shared == cross == trace_power(t, 2*l) < para
        assert 0 < (para-cross)/Z <= bound/Z <= (1-floor**2)**(l-1)
        # Copying both coins unconditionally would predict a ratio one.
        print(f"Rows {l} purity {float(cross/para):.9f} no shared mark {float(bound/Z):.9f}")
    # Harmonic first hit, checked by summing the actual geometric distribution.
    for raw in (para/Z, cross/Z):
        p = float(raw)
        H = a = b = c = 0.0
        for i in range(1, 1500):
            wt = p*(1-p)**(i-1)
            a += H*wt
            b += H**2*wt
            H += 1/i
            c += (1-p)**i/i**2
        assert abs(a+log(p)) < 1.e-13 and abs(b-a*a-c) < 1.e-13
        assert c < 2
    assert fsum(2**(r*r-2*r)*exp(-4*2**r) for r in range(16)) < 1


def controls():
    g = log(2)
    for t in (Q(1, 2), Q(63, 64)):
        power = t
        total = 0.0
        for j in range(8):
            purity = (1+power**2)/(1+power)**2
            total -= 2**(-j-1)*log(float(purity))
            power *= power
        assert abs(total+2**-8*log(1+float(power))-log(1+float(t))) < 1.e-14
    # Ratio of norms after arbitrary wait. Tiny weight on a light level.
    e = 1/10000
    def ratio(t):
        return sqrt((exp(-2*(1+t))+e*exp(-2*e*(1+t))) /
                    (exp(-2*t)+e*exp(-2*e*t)))
    assert ratio(0) < 0.38 and ratio(2*log(1/e)) > 0.999
    print(f"Hidden level early and late ratios {ratio(0):.8f}, {ratio(2*log(1/e)):.8f}")
    for S in (10**6, 10**9):
        T = 10*log(S)
        n = int(S/(12*T))
        assert 2*pi*sqrt(3)*n*T/S < 1
        lower = n**3*(-log(1-exp(-1)))
        # sqrt(g^2+|p|^2) >= (g+|p|_1/sqrt(3))/sqrt(2).
        q = exp(-2*pi*T/(sqrt(6)*S))
        a = exp(-T*g/sqrt(2))
        upper = a/(1-a)*((1+q)/(1-q))**3
        assert upper < 1 < lower
        print(f"S {S} Bose massless lower {lower:.6g}, massive upper {upper:.6g}")


if __name__ == '__main__':
    block()
    strip()
    crossings()
    controls()
