"""Finite checks of the round 117i identities. No lattice extrapolation."""
from collections import defaultdict
from itertools import product
from math import exp, log, isclose
import os
import resource
import sys


def check_memory():
    scale = 1 if sys.platform == "darwin" else 1024
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * scale
    assert peak < 1_800_000_000
    return peak


def entropy(masses):
    return -sum(x * log(x) for x in masses if x)


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=1e-11), (x, y)


def cells():
    # Translate the chosen site of the last line to zero.
    r, m, shift, width, chosen = 2, 9, 3, 12, 6
    counts = [0, 0, 0]
    for x, y, z in product(range(-6, 4), range(-20, 21), range(-22, 23)):
        strip = x // (r + 1) if x % (r + 1) == 0 else x // (r + 1) + 1
        b = y + (x - strip * (r + 1)) * shift
        line = (b + m) // (m + 1)
        block = (z + chosen - 1) // width
        pos = (strip, line, block)
        strict = pos < (0, 0, 0)
        prior = strict or (pos == (0, 0, 0) and (b, z) < (0, 0))
        if strict:
            assert (x, y, z) < (0, 0, 0) and min(x, y, z) < -r
            counts[0] += 1
        if prior:
            assert (strip, b, z) < (0, 0, 0)
            counts[1] += 1
        if pos == (0, 0, 0):
            counts[2] += 1
    assert counts[2] == (r + 1) * (m + 1) * width
    print("staggered box: remote, prefix, cell sizes", *counts)


def hidden():
    # Binary chain with two hidden replacements. Enumerate both posterior
    # histories. Compare the projected relative entropy to the full trial.
    eps, k = .08, 1.15
    t = exp(-k)
    norm = 2 * (1 + t)**3
    kappa = log(2 / (1 + t))

    def mass(s, y, delete=False):
        a, u, v, d, f, g = s
        m = (eps/2 if f else (1-eps)*(u == y[0]))
        m *= (eps/2 if g else (1-eps)*(v == y[1]))
        return m * t**((not delete)*(a != u) + (u != v) + (v != d)) / norm

    def swap(x, z):
        reach = z[5] or x[5]
        cut = int(reach and (x[4] or z[4]))
        use = [False, cut, reach, True, cut, reach]
        def moved(a, b):
            return tuple(b[i] if flip else a[i] for i, flip in enumerate(use))
        return moved(x, z), moved(z, x), cut

    def table(y):
        states = [s for s in product(range(2), repeat=6) if mass(s, y)]
        py = sum(mass(s, y) for s in states)
        p = {s: mass(s, y)/py for s in states}
        return states, py, p

    risk = 0.
    for y in product(range(2), repeat=2):
        states, py, p = table(y)
        risk += py*sum(p[x]*p[z]*swap(x, z)[2] for x, z in product(states, repeat=2))
    stats = [0., 0., 0., 0.]
    trial_mass = 0.
    count = 0
    for y in product(range(2), repeat=2):
        states, py, p = table(y)
        joint, a, d = defaultdict(float), defaultdict(float), defaultdict(float)
        for s in states:
            joint[s[0], s[3]] += p[s]
            a[s[0]] += p[s]
            d[s[3]] += p[s]
        info = entropy(a.values()) + entropy(d.values()) - entropy(joint.values())
        pairs = list(product(states, repeat=2))
        # Use the unconditional risk in every fiber.
        q = {s: (1-risk)*mass(s, y) + risk*exp(-kappa)*mass(s, y, True)
             for s in states}
        qy = sum(q.values())
        trial_mass += qy
        projected = defaultdict(float)
        divergence = 0.
        for x, z in pairs:
            u, v, cut = swap(x, z)
            assert swap(u, v) == (x, z, cut)
            assert mass(u, y, cut)*mass(v, y, cut) + 1e-18 >= mass(x, y)*mass(z, y)
            prob = p[x]*p[z]
            divergence += prob * log(prob*qy*qy/(q[u]*q[v]))
            projected[u[0], u[3], v[0], v[3]] += prob
            count += 1
        cross = 2*(entropy(a.values())+entropy(d.values()))-entropy(projected.values())
        close(cross, 2*info)
        trial = 2*(entropy([risk, 1-risk])+risk*kappa+log(qy/py))
        assert cross <= divergence + 1e-11
        for i, n in enumerate([info, cross, divergence, trial]):
            stats[i] += py*n
    close(trial_mass, 1)
    assert stats[2] <= stats[3]+1e-11
    assert stats[3] <= 2*(entropy([risk, 1-risk])+risk*kappa)+1e-11
    print("binary chain: pairs, I, crossed, trial divergence, bound", count,
          *(f"{x:.9f}" for x in stats))


def path():
    # A deliberately asymmetric positive four-variable law. Check the
    # internal edge from adjacent donors by summing their conditional tables.
    m = {s: 1 + (5*s[0]+7*s[1]+11*s[2]+13*s[3]+9*s[0]*s[3]) % 17
         for s in product(range(2), repeat=4)}
    z = sum(m.values())
    def marginal(*inds):
        out = defaultdict(float)
        for s, v in m.items():
            out[tuple(s[i] for i in inds)] += v/z
        return out
    bc, b, c = marginal(1, 2), marginal(1), marginal(2)
    ab, cd = marginal(0, 1), marginal(2, 3)
    dest = defaultdict(float)
    for (a, x, y, d), (e, u, v, f) in product(m, repeat=2):
        dest[a, x, v, f] += bc[x, v]*(m[a,x,y,d]/z/b[x,])*(m[e,u,v,f]/z/c[v,])
    for (a, x, v, f), val in dest.items():
        close(val, bc[x,v]*ab[a,x]*cd[v,f]/(b[x,]*c[v,]))
    gain = entropy(dest.values())-entropy(marginal(0,1,2,3).values())
    def h(*inds):
        return entropy(marginal(*inds).values())
    close(gain, h(0,1)+h(2,3)+h(1,2)-h(1)-h(2)-h(0,1,2,3))
    print("alternating path: internal entropy gain", f"{gain:.9f}")


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def frames():
    # Exhaust a noncommutative quaternion group. Tree edges 1->0, 2->1.
    # The third edge 0->2 closes a loop based at the fixed anchor.
    q = [tuple(sign*(i == j) for j in range(4)) for i in range(4) for sign in (1,-1)]
    b, bp = (q[2], q[4]), (q[6], q[3])
    seen = set()
    for a, c, d in product(q, repeat=3):
        y = mul(mul(bp[0], inv(b[0])), a)
        g = mul(y, inv(a))
        z = mul(mul(bp[1], inv(b[1])), c)
        h = mul(mul(z, g), inv(c))
        f = mul(d, inv(h))
        assert y == mul(g, a) and z == mul(mul(h, c), inv(g))
        assert mul(mul(f, z), y) == mul(mul(d, c), a)
        assert mul(inv(bp[0]), y) == mul(inv(b[0]), a)
        assert mul(inv(bp[1]), z) == mul(inv(b[1]), c)
        seen.add((y, z, f))
    assert len(seen) == 8**3
    print("quaternion forest: images and preserved loop products", len(seen))


if __name__ == "__main__":
    check_memory()
    cells()
    hidden()
    path()
    frames()
    print("resource nice", os.getpriority(os.PRIO_PROCESS, 0), "peak bytes", check_memory())
