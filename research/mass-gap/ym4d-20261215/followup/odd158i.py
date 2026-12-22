"""Exact contraction check for OB158i. Python standard library only."""
from collections import Counter
from itertools import combinations, product
from math import prod
import os
import resource
import sys

if (not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) < 10 or
        any(os.environ.get(k) != "1" for k in
            ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"))):
    raise RuntimeError("run nice, single threaded, with assertions")


def walk(word):
    site = [0] * 4
    result = []
    for step in word:
        axis = abs(step) - 1
        site[axis] -= int(step < 0)
        result.append((axis, tuple(site), 1 if step > 0 else -1))
        site[axis] += int(step > 0)
    assert not any(site)
    return result


def pl(i, j):
    return [i, j, -i, -j]


def contraction(x, y):
    i, u, sign = x
    j, v, other = y
    if i != j:
        return "0", 0
    key = tuple(sorted(abs(a-b) for a, b in zip(u, v) if a != b))
    letters = {(): "g", (1,): "a", (1, 1): "b", (1, 1, 1): "c",
               (2,): "d", (1, 2): "e"}
    # Constant Green term cancels against each closed linear argument.
    if not key:
        return "0", 0
    return letters[key], -sign * other


def quadratic(words, y, z):
    # Returns the coefficient divided by the six color permutations.
    out = Counter()
    for w in words:
        for (a, b), (u, v) in product(combinations(w, 2), product(y, z)):
            for s, c, d in ((1, u, v), (-1, v, u)):
                i, p = contraction(a, c)
                j, q = contraction(b, d)
                out["".join(sorted(i+j))] += s*p*q
    return {k: v for k, v in sorted(out.items()) if v}


def raw_wick(words):
    # Independently sum the color-resolved contractions of the fourth moment.
    # Each ordered quadratic product contributes one oriented color cross.
    def pair(x, y):
        if x[0] != y[0]:
            return 0
        a, b = x[1], y[1]
        if a[0] != b[0]:
            return 0
        dist = sum((s-t)**2 for s, t in zip(a[1], b[1]))
        return a[2]*b[2]*green[dist]

    def oriented():
        for i in range(3):
            yield i, (i+1) % 3, (i+2) % 3, 1
            yield i, (i+2) % 3, (i+1) % 3, -1

    def coefficients(i):
        return [tuple(p for w in group for p in
                      (combinations(w, 2) if j == i else combinations(w, 1)))
                for j, group in enumerate(words)]

    for g, a, b, c in ((11, 7, 3, 2), (29, 2, 5, 9), (1, 1, 1, 1)):
        green = {0: g, 1: g-a, 2: g-b, 3: g-c,
                 4: g-(8*a-6*b), 5: g-(4*b-a-2*c)}
        total = 0
        for slot in range(3):
            coord = list(product(*coefficients(slot)))
            for i, j, k, sign in oriented():
                for o, u, v, s in oriented():
                    if o != (i, j, k)[slot]:
                        continue
                    for terms in coord:
                        colors = [(i,), (j,), (k,)]
                        colors[slot] = (u, v)
                        x, y, z, w = [q for cols, paths in zip(colors, terms)
                                      for q in zip(cols, paths)]
                        total += sign*s*(pair(x, y)*pair(z, w)
                                         + pair(x, z)*pair(y, w)
                                         + pair(x, w)*pair(y, z))
        target = 6*(7*a*a-5*a*b-6*a*c-3*b*b+7*b*c-c*c)
        print("color-resolved formal values", (g, a, b, c), total, target)
        assert total == target


def main():
    x = [walk(pl(j, 1)) for j in (2, 3, 4, -2, -3, -4)]
    y = [walk(pl(2, 3))]
    z = [walk([3] + pl(1, 2) + [-3])]
    assert all((i, p) != (0, (0,)*4) for i, p, _ in y[0]+z[0])
    groups = (x, y, z)
    result = Counter()
    for i in range(3):
        value = quadratic(groups[i], sum(groups[(i+1) % 3], []),
                          sum(groups[(i+2) % 3], []))
        print("quadratic slot", i, value)
        result.update(value)
    bases = {"a": (1, 0, 0), "b": (0, 1, 0), "c": (0, 0, 1),
             "d": (8, -6, 0), "e": (-1, 4, -2)}
    coeffs = Counter()
    for (i, j), val in result.items():
        for (a, b), (c, d) in product(zip("abc", bases[i]), zip("abc", bases[j])):
            coeffs["".join(sorted(a+c))] += val*prod((b, d))
    print("after harmonicity", dict(sorted(coeffs.items())))
    assert dict(coeffs) == {"aa": 7, "ab": -5, "ac": -6,
                            "bb": -3, "bc": 7, "cc": -1}
    raw_wick(groups)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = rss if sys.platform == "darwin" else 1024*rss
    print("nice", os.getpriority(os.PRIO_PROCESS, 0), "peak bytes", size)
    assert size < 2_000_000_000


if __name__ == "__main__":
    main()
