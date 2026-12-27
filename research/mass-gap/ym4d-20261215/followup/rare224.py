"""RO224. Finite checks only. All identities and inequalities use rationals."""
from itertools import product
from sympy import Matrix, Rational, diag, eye, ones, sqrt


def graph():
    # Start with the six oriented lattice directions and remove the fixed one.
    directions = [d for d in product((-1, 0, 1), repeat=3)
                  if sum(abs(t) for t in d) == 1][1:]
    graph = Matrix([[int(sum(a*b for a, b in zip(d, e)) == 0)
                     for e in directions] for d in directions])
    lap = diag(*list(graph*ones(5, 1)))-graph
    assert lap.eigenvals() == {0: 1, 3: 2, 5: 2}
    proj = eye(5) - ones(5)/5
    assert (lap - 3*proj).is_positive_semidefinite
    assert not (lap - 4*proj).is_positive_semidefinite
    # Convert the energy inequality to a retained variance and compare
    # the proposed coefficient using pi < 22/7.
    gap = min(x for x in lap.eigenvals() if x > 0)
    cost = 5*(1-Rational(2, gap)**2)
    assert cost == Rational(25, 9)
    assert cost > 3*Rational(22, 7)**2/11
    assert 4*(1-Rational(2, gap)**2) < 3*Rational(3)**2/11


def trial():
    # A nonconstant spatial factor, an anisotropic pair of finite sign links,
    # and unequal arms. The bare kernel is written in Hamming coordinates.
    rows = list(product((-1, 1), repeat=2))
    bare = Matrix([[Rational(1, 3)**int(x[0] != y[0]) *
                    Rational(1, 5)**int(x[1] != y[1]) for y in rows] for x in rows])
    half = diag(1, 2, 5, 3)
    transfer = half*bare*half
    left, right = 2, 4
    f = half*(transfer**left)[:, 0]
    g = half*(transfer**right)[:, 2]
    bilinear = lambda u, v: (u.T*bare*v)[0]
    ff, gg, fg = bilinear(f, f), bilinear(g, g), bilinear(f, g)
    assert ff == (transfer**(2*left+1))[0, 0]
    assert gg == (transfer**(2*right+1))[2, 2]
    assert fg == (transfer**(left+right+1))[0, 2]
    assert 0 < fg**2 < ff*gg
    assert fg != (transfer**(left+right))[0, 2]
    # A scale-free symmetric trial, checking pointwise domination.
    h = f/sqrt(ff)+g/sqrt(gg)
    r = fg/sqrt(ff*gg)
    assert (bilinear(h, h)-2-2*r).simplify() == 0
    for i, j in product(range(4), repeat=2):
        assert 4*h[i]*h[j]/bilinear(h, h) >= r*f[i]*g[j]/fg


def damping():
    # Keep a spectator link. Removing damping on the selected sign never
    # costs more than the number of cells for a common positive measure.
    q = [(i, j) for i, j in product((-1, 1), repeat=2)]
    kernel = Matrix([[Rational(1, 6)**int(x[1] != y[1]) for y in q] for x in q])
    damp = Matrix([[Rational(1, 17)**int(x[0] != y[0]) for y in q] for x in q])
    ratio = lambda f, g: (f.T*kernel*g)[0]/(f.T*kernel.multiply_elementwise(damp)*g)[0]
    for f in (Matrix([1, 9, 2, 3]), ones(4, 1), Matrix([8, 1, 1, 8])):
        assert 1 < ratio(f, f) <= 2
    # Positive, opposite boundary factors defeat a direct asymmetric use.
    assert ratio(Matrix([99, 99, 1, 1]), Matrix([1, 1, 99, 99])) > 2


if __name__ == "__main__":
    graph()
    trial()
    damping()
    print("RO224 finite graph, trial and damping checks passed")
