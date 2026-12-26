"""SP198. Exact binary-circle paths and sign prefixes, logarithms in float."""
from fractions import Fraction as F
from itertools import product
from math import fsum, log


def run(predicate):
    H, r, t = 6, 1, 2
    values = (-1, 1)
    def trans(x, y):
        return F(3 if x == y else 1, 4)
    # First law is on (X,U,Y,S1,S2). Both signs use the same row U.
    rows = {}
    for path in product(values, repeat=H):
        x, u, y = path[0], path[r], path[r+t]
        w = F(1)
        for i in range(H):
            w *= trans(path[i-1], path[i])
        rows[x, u, y] = rows.get((x, u, y), 0) + w
    norm = sum(rows.values())
    law = {(x, u, y, a, b): w/norm * (1 + F(a*u, 2))/2 * (1 + F(3*b*u, 4))/2
           for (x, u, y), w in rows.items() for a, b in product(values, repeat=2)}
    assert sum(law.values()) == 1
    def good(z):
        return predicate(z[0], z[1])
    sel = {z: w for z, w in law.items() if good(z)}
    p = sum(sel.values())
    assert 0 < p < 1

    def total(d, test):
        return sum(w for z, w in d.items() if test(z))
    def pred(d, z, i):
        def same(h):
            return h[0] == z[0] and h[3:i] == z[3:i]
        return sum(h[i]*w for h, w in d.items() if same(h))/total(d, same)
    def opposite(d, z, with_u):
        def same(h):
            return h[0] == z[0] and (not with_u or h[1] == z[1])
        return total(d, lambda h: same(h) and h[2] == z[2])/total(d, same)
    info = fsum(float(w)*log(opposite(sel, z, True)/opposite(sel, z, False))
                for z, w in sel.items())
    switch = F(0)
    score, wrong = F(0), F(0)
    for i in (3, 4):
        p0 = {z: pred(law, z, i) for z in sel}
        pg = {z: pred(sel, z, i) for z in sel}
        switch += sum(w*(pg[z]-p0[z])**2 for z, w in sel.items())
        for x, y in product(values, repeat=2):
            def pin(z):
                return z[0] == x and z[2] == y
            def contribution(base):
                drift = sum(w*(z[i]-base[z]) for z, w in sel.items() if pin(z))
                return drift**2/total(law, pin)
            score += contribution(pg)
            wrong += contribution(p0)
    entropy = -float(p)*log(p)-float(1-p)*log(1-p)
    assert 0 < switch <= 2*entropy
    assert score <= 2*info + 1e-14
    return score, wrong, info


if __name__ == "__main__":
    selected, prior, cost = run(lambda x, u: u == 1)
    assert cost == selected == 0 < prior
    selected, prior, cost = run(lambda x, u: x == 1 or u == 1)
    assert selected > 0 and selected != prior and cost > 0
    print("SP198 selected prediction and erased-information controls passed")
