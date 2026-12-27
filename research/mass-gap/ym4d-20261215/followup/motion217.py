"""MD217. Exact controls on score cancellation, Haar-flow curvature and soft labels."""
from fractions import Fraction as F
from itertools import product


def normalize(weights):
    z = sum(weights)
    return [x/z for x in weights]


def tilted_neighbors():
    # Two rank-one raw kernels. Unequal Perron coordinates are intentional.
    rows = ((1, 2, 4), (4, 2, 1))
    phi = [a+b for a, b in zip(*rows)]
    latent = list(product(range(2), range(3)))
    raw = [[F(rows[g][x]*rows[g][y]) for g, y in latent] for x in range(3)]
    mu = normalize([F(v*v) for v in phi])
    transition = [normalize([a*phi[y] for a, (_, y) in zip(row, latent)]) for row in raw]
    assert all(sum(mu[x]*transition[x][i] for x in range(3)
                   for i, (_, y) in enumerate(latent) if y == z) == mu[z]
               for z in range(3))
    f = [F(2), F(-3), F(7)]
    m = sum(u*v*v for u, v in zip(mu, f))
    joint = {(x, i, j): mu[x]*transition[x][i]*transition[x][j]*f[z]**2/m
             for x in range(3) for i in range(6) for j, (_, z) in enumerate(latent)}
    assert sum(joint.values()) == 1
    for j in range(6):
        single = normalize([sum(joint[x, i, j] for i in range(6)) for x in range(3)])
        assert single == normalize([raw[x][j]*phi[x] for x in range(3)])
        for i in range(6):
            bridge = normalize([joint[x, i, j] for x in range(3)])
            assert bridge == normalize([raw[x][i]*raw[x][j] for x in range(3)])
    # Reusing one draw instead changes even the central conditional law.
    assert normalize([raw[x][0]**2 for x in range(3)]) != normalize(
        [raw[x][0]*phi[x] for x in range(3)])
    tilt_score, same_score = F(0), F(0)
    for x, p in enumerate(transition):
        a = [(1-2*g)*(x+1) for g, y in latent]
        u = sum(q*b for q, b in zip(p, a))
        mean = sum(q*f[y] for q, (_, y) in zip(p, latent))
        w = sum(q*(f[y]-mean)**2 for q, (_, y) in zip(p, latent))
        for i, (_, y) in enumerate(latent):
            same_score += mu[x]*p[i]*f[y]**2/m*(a[i]-u)
            for j in range(6):
                tilt_score += joint[x, i, j]*((a[i]+a[j])-(u+a[j]))
        for q in transition:
            shifted = sum(t*f[y] for t, (_, y) in zip(q, latent))
            chi = sum(t*t/r for t, r in zip(q, p))-1
            assert (shifted-mean)**2 <= w*chi
    assert tilt_score == 0 and same_score != 0


def plaquette():
    # Identity quaternion plaquette. Four commuting imaginary velocities,
    # with sign reversal on the inverses, saturate the factor four.
    speeds = [F(1, 2), F(1, 2), F(-1, 2), F(-1, 2)]
    assert sum(v*v for v in speeds) == 1
    second = -sum(v*sign for v, sign in zip(speeds, [1, 1, -1, -1]))**2
    assert second == -4 and -sum(speeds)**2 != second


def collective_sign():
    # Independent fair discrete coordinates give an exactly enumerable
    # analogue of the rank-two control, with exp(a)=2.
    for d in range(1, 6):
        sums = [sum(v) for v in product((-1, 1), repeat=d)]
        even = [F(2)**s+F(2)**(-s) for s in sums]
        odd = [F(2)**s-F(2)**(-s) for s in sums]
        z = ((F(4)+F(1, 4))/2)**d
        for i, s in enumerate(sums):
            row = [(F(2)**(s+t)+F(2)**(-s-t))/(2*len(sums)) for t in sums]
            assert sum(x*y for x, y in zip(row, even)) == (z+1)*even[i]/2
            assert sum(x*y for x, y in zip(row, odd)) == (z-1)*odd[i]/2


if __name__ == "__main__":
    tilted_neighbors()
    plaquette()
    collective_sign()
    print("MD217 exact finite controls passed")
