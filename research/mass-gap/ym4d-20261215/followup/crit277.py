"""Exact finite controls for CW277, not an estimate of a Wilson trajectory."""
from fractions import Fraction as F

j, g, cut = 8, F(1, 200), F(1, 2)
strong, weak = F(199999, 200000), F(1, 10)
states = (0, 1)


def compose(a, b):
    return [[sum(a[x][z] * b[z][y] for z in states) for y in states]
            for x in states]


def law(t, p, b):
    # Half-step eigenratio t, stationary probabilities pi, on a j-circle.
    pi = p, 1-p
    gram = [[pi[1]/pi[0], -1], [-1, pi[0]/pi[1]]]
    z = 1 + t**(2*j)
    d = [1 + t**(2*j) * gram[x][x] for x in states]
    m = [pi[x]*d[x]/z for x in states]
    def conditional(a):
        return [[pi[y]*(1+t**a*gram[x][y])*(1+t**(2*j-a)*gram[x][y])/d[x]
                 for y in states] for x in states]
    row, opp = conditional(b), conditional(j)
    for mat in (row, opp):
        assert all(sum(r) == 1 and min(r) >= 0 for r in mat)
        assert m[0]*mat[0][1] == m[1]*mat[1][0]
    # Independently redraw conditional on the row on the two sheets.
    step = compose(row, row)
    out = compose(compose(step, opp), step)
    # h_long^2 is the original relative density of this factor.
    w = [[opp[x][y]/m[y] for y in states] for x in states]
    for x in states:
        assert sum(m[y]*w[x][y] for y in states) == 1
    return m, out, w


def test(p, v, b):
    # On a second symmetric bit retain its Perron term only.  The kernel
    # h_0 is the first bit's amplitude multiplied by 1/sqrt(1+v^(2j)).
    z2 = 1 + v**(2*j)
    z = (1 + strong**(2*j))*z2
    zprev = (1 + strong**(2*(j-b)))*(1 + v**(2*(j-b)))
    assert (z-1)/z >= g and zprev/z-1 <= g/100
    assert strong**(2*j) >= cut**2*z > v**(2*j)
    tail2 = v**(2*j)/z2
    assert tail2 <= (g/100)**2
    # Raise (3) to the jth power to avoid any floating-point root.
    assert tail2**j <= cut**(2*b) * zprev**j / z**(j-b)
    m, out, w = law(strong, p, b)
    assert max(map(max, w)) <= z2/cut**2
    original = sum(m[x]*m[y]*w[x][y]/z2 for x in states for y in states)
    kept = sum(m[x]*out[x][y]*w[x][y]/z2 for x in states for y in states)
    assert original == 1/z2 and kept >= 1 + g/5
    # The discarded clock replaces both by independent marginal draws.
    mass = F(1, 31)
    average = mass*kept + (1-mass)*original
    assert average-original >= g*mass/5
    # Perturb independence: same individual redraws for the discarded
    # clock, now anticorrelated.  The nonnegative contribution fails.
    if p == F(1, 2):
        anti = sum(m[x]*w[x][1-x]/z2 for x in states)
        assert anti < original and mass*kept+(1-mass)*anti < original


for p0 in (F(1, 2), F(1, 10**20)):
    for t2 in (0, weak):
        for lag in (1, 3, 5):
            test(p0, t2, lag)
assert (1-3*g/100)**3 * (1+g/2) >= 1+g/5
assert F(4, 3*4096) + 20 <= 22
print("CW277: 12 two-bit controls, spectral cutoff, rare and null factors, anticoupling caught")
