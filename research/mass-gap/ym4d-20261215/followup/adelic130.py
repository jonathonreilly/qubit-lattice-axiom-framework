"""Finite diagnostics for SD130. Python standard library, no Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import isclose, log, sqrt

bits = (0, 1)
words = tuple(product(bits, repeat=2))
pairs = tuple(product(words, repeat=2))


def close(a, b):
    assert isclose(a, b, rel_tol=1e-10, abs_tol=1e-11), (a, b)


def channel(a, b):
    return Q(15 if a == b else 1, 16)


def prefix(P, u, v):
    return sum(q for (x, y), q in P.items()
               if x[:len(u)] == u and y[:len(v)] == v)


def table(P, u, v):
    h = prefix(P, u, v)
    return {(a, b): prefix(P, u + (a,), v + (b,)) / h
            for a, b in product(bits, repeat=2)}


def moments(t):
    x, y = t[1, 0] + t[1, 1], t[0, 1] + t[1, 1]
    return x, y, t[1, 1] - x*y


def bern(p, a):
    return p if a else 1-p


def marginal(P, u, v, first):
    w = (u + (1,), v) if first else (u, v + (1,))
    return prefix(P, *w) / prefix(P, u, v)


def sync(P):
    out = {((), ()): Q(1)}
    for j in range(2):
        nxt = {}
        for (u, v), h in out.items():
            x = marginal(P, u, (), True)
            y = marginal(P, (), v, False)
            # Common uniform at first step, reflected uniform at second.
            z = min(x, y) if j == 0 else max(Q(0), x+y-1)
            vals = {(0, 0): 1-x-y+z, (0, 1): y-z,
                    (1, 0): x-z, (1, 1): z}
            for (a, b), q in vals.items():
                if q:
                    nxt[u+(a,), v+(b,)] = h*q
        out = nxt
    assert sum(out.values()) == 1
    return out


def grid(F, T):
    direct = expansion = conditional = selected_cross = 0.0
    off = diag = diag_choice = 0.0
    U = V = info = 0.0
    for (x, y), t in T.items():
        if not t:
            continue
        d = prefix(F, x, ()) * prefix(F, (), y)
        direct += t*log(F[x, y]/d)
        U += t*log(t/d)
        V += t*log(t/F[x, y])
        info += t*log(t/(prefix(T, x, ()) * prefix(T, (), y)))
        for j, i in product(range(2), repeat=2):
            u, v = x[:j], y[:i]
            tab = table(F, u, v)
            p, q, _ = moments(tab)
            r, s, c = moments(table(T, u, v))
            px = marginal(F, u, (), True)
            py = marginal(F, (), v, False)
            l = {(a, b): log(h/(bern(p, a)*bern(q, b)))
                 for (a, b), h in tab.items()}
            J = l[0, 0]+l[1, 1]-l[0, 1]-l[1, 0]

            def avg(xx, yy):
                return sum(bern(xx, a)*bern(yy, b)*h
                           for (a, b), h in l.items())

            e, f = x[j]-px, y[i]-py
            expansion += t*(avg(px, py)+e*(l[1, y[i]]-l[0, y[i]])
                            + f*(l[x[j], 1]-l[x[j], 0])-J*e*f)
            conditional += t*(avg(r, s) + J*c)
            selected_cross += t*J*c
            if i == j:
                diag += t*J*e*f
                diag_choice += t*J*c
            else:
                off += t*J*e*f
    close(U-V, direct)
    close(expansion, direct)
    close(conditional, direct)
    assert info <= U+1e-10
    return off, diag, diag_choice, selected_cross


def noisy_grid():
    # Separately enumerate a positive symmetric transfer and both private channels.
    R = [[Q(1+i+j+int(i == j)*(8+i)) for j in range(4)] for i in range(4)]
    z = sum(v*v for row in R for v in row)
    F = {}
    for x, y in pairs:
        F[x, y] = sum(R[i][j]**2 * channel(x[0], a[0]) * channel(x[1], a[1])
                      * channel(y[0], b[0]) * channel(y[1], b[1])
                      for i, a in enumerate(words) for j, b in enumerate(words))/z
    assert sum(F.values()) == 1
    D = {(x, y): prefix(F, x, ())*prefix(F, (), y) for x, y in pairs}
    T = sync(F)
    for x in words:
        assert prefix(T, x, ()) == prefix(F, x, ())
        assert prefix(T, (), x) == prefix(F, (), x)
    off, diag, expected, _ = grid(F, T)
    close(off, 0)
    close(diag, expected)
    assert abs(diag) > 1e-6  # dropping the synchronized correction fails
    rev = lambda P: {(x, y[::-1]): p for (x, y), p in P.items()}
    assert abs(grid(rev(F), rev(T))[0]) > 1e-6
    S = {k: h for k, h in D.items() if k[0][0] == k[1][0]}
    S = {k: h/sum(S.values()) for k, h in S.items()}
    assert abs(grid(F, S)[3]) > 1e-6  # replacing paired draws by products fails
    close(grid(F, D)[3], 0)


def sign_update():
    # Every pair of private prefixes of lengths 0 through 3.
    histories = [w for k in range(4) for w in product(bits, repeat=k)]

    def weight(a, u):
        w = Q(1)
        for v in u:
            w *= channel(a, v)
        return w

    for u, v in product(histories, repeat=2):
        a = (weight(1, u)-weight(0, u))/(weight(1, u)+weight(0, u))
        b = (weight(1, v)-weight(0, v))/(weight(1, v)+weight(0, v))
        for r in (Q(0), Q(1, 8), Q(1, 2)):
            w = {(i, j): (1+r*(2*i-1)*(2*j-1))*weight(i, u)*weight(j, v)
                 for i, j in product(bits, repeat=2)}
            p, _, c = moments({k: h/sum(w.values()) for k, h in w.items()})
            assert 2*p-1 == (a+r*b)/(1+r*a*b)
            assert 4*c == r*(1-a*a)*(1-b*b)/(1+r*a*b)**2


def blocks():
    # Diagonalize only the individual two-state chains analytically, then
    # compare explicit traces and probabilities with the block specifications.
    def channel_pair(r):
        t = r/(1+sqrt(1-r*r))
        a, b = (1+sqrt(t))/2, (1-sqrt(t))/2
        diagonal, off = a*a+b*b, 2*a*b
        heat = 2*(diagonal**2+off**2)
        close(heat, 1+t*t)
        close(2*(diagonal**2-off**2)/heat, r)
        return heat

    n = 4
    weighted = []
    for k in range(17):
        r = k/32
        q = .5 if r < .25 else 0
        H = (channel_pair(r)*channel_pair(q))**n
        alpha = (n**(-4*r*r)/H)**.25
        weighted.append(alpha**4 * H)
        assert H > 1
    close(weighted[-1]/weighted[0], 1/n)


if __name__ == "__main__":
    assert __debug__
    noisy_grid()
    sign_update()
    blocks()
    print("SD130: log tables, synchronized and reversed orders, joint selection, "
          "675 sign updates and 17 block weights passed.")
