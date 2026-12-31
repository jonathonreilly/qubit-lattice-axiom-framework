"""ST307. Run with python3 stopping307.py. Exact adaptive channel and gate controls."""
from fractions import Fraction as Q
from itertools import product


def total(rows, weight):
    return sum((weight(x, y) for x, y in rows), Q(0))


def channel():
    # Six source bits in fixed order. The three target bits change timing and order.
    X, Y = range(64), range(8)
    A, Bad = {0, 31, 47}, {17, 18, 51}
    theta = Q(1, 5)
    p = Q(len(A), len(X))

    def g(block):
        return Q(len(A & block), len(block))

    def fill(block, alive, mass):
        # Allocate capacities recursively under the fixed source filtration.
        alive = alive and g(block) < theta
        cap = len(block - Bad)
        floor = len(block & A)/(2*theta) if alive else Q(0)
        assert floor <= mass <= cap
        if len(block) == 1:
            return {min(block): mass}
        sub = [set(sorted(block)[i:i+len(block)//2])
               for i in (0, len(block)//2)]
        floors = [len(s & A)/(2*theta) if alive and g(s) < theta else Q(0)
                  for s in sub]
        spare = [len(s - Bad) - f for s, f in zip(sub, floors)]
        ratio = (mass - sum(floors))/sum(spare) if sum(spare) else Q(0)
        assert 0 <= ratio <= 1
        out = {}
        for s, f, b in zip(sub, floors, spare):
            out.update(fill(s, alive, f + b*ratio))
        assert sum(out.values()) == mass
        return out

    density = fill(set(X), True, len(A)/(2*theta))
    assert all(density[x] == 0 for x in Bad)
    assert sum(density.values())/len(X) == p/(2*theta)
    assert any(density[x] > 0 for x in set(X)-A)

    def weight(x, y):
        # Nearly fair target given any source value, nontrivial on all three bits.
        return Q(1, 512) * (1 + Q(7 if y == ((5*x+1) % 8) else -1, 40))

    def posterior(rows):
        return total(rows, lambda x, y: weight(x, y)*(x in A))/total(rows, weight)

    root = list(product(X, Y))
    assert total(root, weight) == 1
    gains = [Q(0), Q(0)]
    transform = {}
    seen = set()

    def visit(rows, remaining_x, bits, prior_ok, current, hits):
        src = {x for x, y in rows}
        targets = {y for x, y in rows}
        assert len(rows) == len(src)*len(targets)
        old = posterior(rows)
        pre = prior_ok and g(src) < theta
        if pre:
            assert sum(density[x] for x in src) >= len(src & A)/(2*theta)
            for a in (Q(1, 16), Q(1, 8), Q(1, 4)):
                if old >= a and a not in hits:
                    hits = hits | {a}
                    seen.add(a)
        if not bits and not remaining_x:
            transform[rows[0]] = current
            return
        target = bool(bits) and (not remaining_x or
                  remaining_x <= 2*len(bits) - int(len(bits) == 2 and min(targets) & 1))
        shift = (bits[-1] if min(src) % 4 else bits[0]) if target else remaining_x-1
        for val in range(2):
            child = [(x, y) for x, y in rows if ((y if target else x) >> shift) & 1 == val]
            diff = posterior(child)-old
            gains[int(target)] += total(child, weight)*diff**2
            visit(child, remaining_x-int(not target),
                  tuple(j for j in bits if not target or j != shift),
                  pre, current + diff*target, hits)

    visit(root, 6, (0, 1, 2), True, Q(0), set())
    assert sum(gains) == p*(1-p)
    assert 0 < gains[1] < gains[0]
    assert gains[1] == total(root, lambda x, y: weight(x, y)*transform[x,y]**2)
    assert gains[1] == total(root, lambda x, y: weight(x, y)*transform[x,y]*(x in A))
    assert seen
    print("Target gain and total posterior variance", float(gains[1]), float(sum(gains)))


def gate():
    p = Q(1, 10**15)
    for h in (Q(1, 2), Q(9999, 10000), Q(1)):
        joint = [(z, x, y, (p if z else 1-p)*Q(1 + h*z*x*y, 4))
                 for z, x, y in product((0, 1), (-1, 1), (-1, 1))]
        val = Q(0)
        for a, b in product((0, 1), (-1, 1)):
            rows = [(x, w) for z, x, y, w in joint if z == a and y == b]
            val += sum(a*x*w for x, w in rows)**2/sum(w for x, w in rows)
        assert val/p == h*h and val < h*h/10**12
    print("An exceptional gate retains its exact squared ratio after normalization.")


if __name__ == "__main__":
    channel()
    gate()
