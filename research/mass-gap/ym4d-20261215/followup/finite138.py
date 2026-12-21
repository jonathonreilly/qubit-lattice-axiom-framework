"""Finite algebra diagnostics for FR138. No thermal estimate or Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def require(value, msg):
    if not value:
        raise AssertionError(msg)


def channel():
    # The eight signed coordinate poles integrate quadratics on S^3.
    for u in [(Q(1), 0, 0, 0), (Q(1, 2),) * 4, (Q(3, 5), Q(4, 5), 0, 0)]:
        b = [((1 + sign * Q(x)) / 2) ** 2 for x in u for sign in (-1, 1)]
        require(sum(b) / 8 == Q(5, 16), "varying quadratic normalizer")
        require(sum(2 * x / 5 for x in b) == 1, "channel mass")
    # The same nodes do not integrate fourth moments.
    fourth = [sum(((1 + sign * Q(x)) / 2) ** 4 for x in u for sign in (-1, 1))
              for u in [(1, 0, 0, 0), (Q(1, 2),) * 4]]
    require(fourth[0] != fourth[1], "wrong degree must change denominator")


def folding():
    # Integrate a hidden spin shared by asymmetric local factors.
    states = list(product((0, 1), repeat=4))

    def z(s):
        return sum((1 + 2 * h) * prod(
            1 + (2 + i) * (1 + h) * x + (1 - x) * (1 - h)
            for i, x in enumerate(s)) for h in (0, 1))

    def anchored(s, i, r, on):
        return z([x if (k < i and i - k <= r) or (on and k == i)
                  else 0 for k, x in enumerate(s)])

    def factors(s):
        out = {}
        for i in range(4):
            prev = Q(1)
            for r in range(i + 1):
                ratio = Q(anchored(s, i, r, True), anchored(s, i, r, False))
                out[i, r] = ratio / prev
                prev = ratio
        require(prod(out.values()) == Q(z(s), z((0,) * 4)), "telescoping")
        return out

    single = {s: factors(s) for s in states}
    pair = {s: {k: v * single[tuple(1 - x for x in s)][k]
                for k, v in single[s].items()} for s in states}
    keys = [k for k in pair[states[0]] if k[1] > 0]
    minima = {k: min(pair[s][k] for s in states) for k in keys}
    total = {s: Q(0) for s in states}
    crossed = Q(0)
    decorrelated = {s: Q(0) for s in states}
    for mask in product((0, 1), repeat=len(keys)):
        active = [k for k, v in zip(keys, mask) if v]
        cluster = {0}
        for _ in range(4):
            for i, r in active:
                support = set(range(i - r, i + 1))
                if cluster & support:
                    cluster.update(support)
        weight = {}
        for s in states:
            w = prod(v for (i, r), v in pair[s].items() if r == 0)
            w *= prod(pair[s][k] - minima[k] if selected else minima[k]
                      for k, selected in zip(keys, mask))
            require(w >= 0, "negative splitting weight")
            total[s] += w
            weight[s] = w
            if 3 in cluster:
                crossed += w
            else:
                decorrelated[s] += w
        for s in states:
            changed = tuple(1 - x if i in cluster else x for i, x in enumerate(s))
            require(weight[s] == weight[changed], "asymmetric component reversal")
    for s in states:
        require(total[s] == prod(pair[s].values()), "expansion lost mass")
    require(0 < crossed < sum(total.values()), "trivial connection test")
    # Endpoint distribution versus the first endpoint taken from the other copy.
    for law, upper in [(decorrelated, 0), (total, crossed)]:
        difference = sum(abs(sum(w * ((s[0] == x) - (s[0] != x))
                                 for s, w in law.items() if s[3] == y))
                         for x, y in product((0, 1), repeat=2))
        require(difference <= 2 * upper, "failed TV comparison")
    require(difference > 0, "off-connection cancellation should be needed")


def margins():
    require((1 - Q(324, 100) / 32 - Q(1, 1000)) ** 2 > Q(4, 5),
            "insufficient clipping margin")
    true_pair = [Q(1, 2), 0, 0, Q(1, 2)]
    independent = [Q(1, 4)] * 4
    require(sum(abs(x - y) for x, y in zip(true_pair, independent)) / 2 == Q(1, 2),
            "hidden shared bit dropped")


if __name__ == "__main__":
    channel()
    folding()
    margins()
    print("FR138: finite channel, shell factors, swap orbits and TV controls passed.")
