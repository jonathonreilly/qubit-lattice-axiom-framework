"""FZ132 finite checks. No sampling or inference from finite sizes."""
from cmath import atanh, rect, tanh
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, log1p, pi, prod, sin


def shortest(s):
    # Enumerate closed simple, unoriented non-backtracking paths through length 4.
    cycles = set()
    def visit(path):
        if len(path) > 4:
            return
        x = path[-1]
        for i, sign in product(range(3), (-1, 1)):
            y = list(x)
            y[i] = (y[i]+sign) % s
            y = tuple(y)
            if y == path[0] and len(path) >= 3:
                cycles.add(frozenset(tuple(sorted(pair)) for pair in
                                     zip(path, path[1:]+[y])))
            elif y not in path:
                visit(path+[y])
    for x in product(range(s), repeat=3):
        visit([x])
    return cycles


def su2_projection():
    for s in (6, 8):
        cycles = shortest(s)
        assert {len(c) for c in cycles} == {4}
        assert len(cycles) == 3*s**3
        # Direct leading convolution: E[x_i x_j] on S^3 is delta_ij/4.
        one = Q(1, 4)
        projected = sum((one**len(c))**4 for c in cycles)
        assert projected/Q(4*s**3) == Q(3, 4*4**16)
        # Removing the vertex projection leaves four matrix elements per edge.
        assert 4*3*s**3*one**4 > 0 and projected != 4*3*s**3*one**4
    assert any(len(c) == 3 for c in shortest(3))


def roots(t, c):
    return [rect(c**(-.25), (2*k+1)*pi/(4*t)) for k in range(4*t)]


def angular():
    for t in (4, 6, 8):
        c = .64
        nodes = roots(t, c)
        z = .94+.02j
        exact = 1+(c*z**4)**t
        calc = prod(1-z/u for u in nodes)
        assert abs(calc-exact) < 1e-12
        assert abs(prod(1-z/u for u in nodes[:-1])-exact) > .01
        for k in range(1, 4*t):
            assert abs(sum(u**(-k) for u in nodes)) < 1e-12
        a = -sum(u**(-4*t) for u in nodes)/(4*t*t)
        assert abs(a-c**t/t) < 1e-12
        # At a moderate radius the image correction is resolvable.
        outer = 1.37
        field = fsum(log(abs(1-z/u))-log(abs(1-z*u.conjugate()/outer**2))
                     for u in nodes)/t
        correction = log(abs(1+(c**(-1)*(z/outer**2)**4)**t))/t
        assert abs(field+correction-log(abs(exact))/t) < 1e-12
        assert abs(field-log(abs(exact))/t) > 1e-10
        edge = rect(outer, .27)
        assert abs(log(abs(1-z/edge))-log(abs(1-z*edge.conjugate()/outer**2))) < 1e-12
        # Constant angular mode cancels only with the time-normalized measures.
        far = roots(2*t, c)
        assert Q(len(nodes),t) == Q(len(far),2*t)
        assert Q(len(nodes),t) != Q(len(far),t)
        distance = min(abs(far[0]-u) for u in nodes)
        assert abs(distance-2*c**(-.25)*sin(pi/(16*t))) < 1e-12
        pressure = log1p(c**t)
        diff = pressure/t-log1p(c**(2*t))/(2*t)
        assert pressure/(2*t) < diff < pressure/t
        assert abs(log(abs(1+c**t))-log(abs(1+c**(2*t)))/2-t*diff) < 1e-13


def signs(s):
    def edge(x, axis):
        return (-1)**sum(x[:axis])
    def step(x, axis):
        return tuple((v+(axis == i)) % s for i, v in enumerate(x))
    for x in product(range(s), repeat=4):
        for i in range(4):
            for j in range(i):
                yield (edge(x,i)*edge(step(x,i),j)
                       *edge(step(x,j),i)*edge(x,j))


def strip():
    assert set(signs(6)) == {-1}
    assert set(signs(5)) == {-1, 1}
    beta, d = 3., 1.7
    q = tanh(beta/d).real
    outer = (1+q)/2
    assert abs(d*atanh(q)-beta) < 1e-13
    for k in range(80):
        x = rect(outer,k*pi/40)
        z = d*atanh(x)
        assert abs(z.imag) < pi*d/4
        assert abs(z.real) <= d*atanh(outer).real+1e-13
        assert abs(tanh(z/d)-x) < 1e-13
    assert abs(d*atanh(outer)-beta) > .1


def soft():
    for n in (128, 256, 512):
        point = rect(exp(.25/n),pi/(8*n))
        # Test vanishes identically on the n rays, with support in the hole.
        assert 2/n < 1/(36*3**.5)
        val = min(abs(point)*sin(pi/(8*n)),2/n-abs(point-1))
        assert val > .3/n
        assert abs(point-1) < 1/n
        # One hidden factor: retained return, vanishing weight per site.
        side = n*n
        assert exp(-n/side) > .99 and log1p(exp(-n/side))/side**3 < 1e-10


if __name__ == "__main__":
    su2_projection()
    angular()
    strip()
    soft()
    print("FZ132: invariant supports, root products, image term, weights, signs, strip and soft levels")
