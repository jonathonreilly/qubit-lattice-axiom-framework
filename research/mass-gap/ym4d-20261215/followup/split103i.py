"""Exhaustive signed intersections for SP103i on three abstract disjoint walls."""

import itertools as it
import os
import resource
import sys

import numpy as np


B, K, H = 6, 4, 2
cycle = (1, 3, 2, 6, 4, 5)
catalogue = tuple(set(cycle)-{5 if t % 2 else 6} for t in range(B))
lists = {(t, p): {p, cycle[(cycle.index(p)+1) % 6]} & catalogue[t]
         for t in range(B) for p in cycle}


def direct(w):
    run = any(all(w[t % B] in catalogue[t % B] for t in range(i, i+K))
              and all(w[t % B] in lists[t % B, w[(t-1) % B]]
                      for t in range(i+1, i+K)) for i in range(B))
    misses, last = 0, w[0]
    accept = last in catalogue[0]
    if accept:
        for t in range(1, B):
            if w[t] in lists[t, last]:
                last = w[t]
            else:
                misses += 1
    return run, accept and misses <= H


def controls():
    assert max(sum(q in lists[t, p] for p in cycle)
               for t in range(B) for q in cycle) <= 2
    words = np.array(list(it.product(range(1, 8), repeat=B)), dtype=np.int16)
    actual = np.array([direct(w) for w in words.tolist()])
    # Exact-match columns by deletion from maximum masks.
    fits = {p: ((words & p) == words).astype(np.int16) for p in range(1, 8)}
    exact = {p: sum((-1)**(p.bit_count()-q.bit_count())*fits[q]
                    for q in range(1, 8) if q & p == q) for p in cycle}
    assert all(np.array_equal(exact[p], words == p) for p in cycle)
    x = np.stack([sum(exact[p][:, t-1]*exact[q][:, t]
                      for p in catalogue[t-1] for q in lists[t, p]) for t in range(B)])
    run = x.prod(axis=0)
    for i in range(B):
        run += (1-x[i-1])*np.prod([x[t % B] for t in range(i, i+K-1)], axis=0)
    # Array of signed coefficients by last accepted letter and miss count.
    saved = {(p, 0): exact[p][:, 0] for p in catalogue[0]}
    for t in range(1, B):
        new = {}
        for (p, j), a in saved.items():
            loss = a.copy()
            for q in lists[t, p]:
                b = a*exact[q][:, t]
                new[q, j] = new.get((q, j), 0)+b
                loss -= b
            if j < H:
                new[p, j+1] = new.get((p, j+1), 0)+loss
        saved = new
    greedy = sum(saved.values())
    assert np.array_equal(run, actual[:, 0]) and np.array_equal(greedy, actual[:, 1])
    # Two spatial windows on three ordered sites. Union of stationary majorities
    # and paths with at most two changes. Each test is on the original letter.
    stationary = (fits[3].sum(axis=1) > B//2) | (fits[6].sum(axis=1) > B//2)
    moving = np.zeros(len(words), dtype=bool)
    for path in it.product((3, 6), repeat=B):
        if sum(a != b for a, b in zip(path, path[1:])) <= 2:
            moving |= np.logical_and.reduce([fits[p][:, t] for t, p in enumerate(path)])
    keep = ~(stationary | moving)
    both = run*greedy
    event = keep*(run+greedy-both)
    assert np.array_equal(event, keep & actual.any(axis=1))
    counts = [int(np.sum(keep*r)) for r in (run, greedy, both, event)]
    print("Supports, run-only test, exception test, intersection, union outside boxes",
          len(words), *counts)
    assert 0 < counts[2] < min(counts[:2])
    # Independent transpose check: signed weights -> cumulative sums on maxima.
    # Invert the actual event to a linear combination of those cumulative sums.
    weights = (np.arange(len(words), dtype=np.int64)**2 % 43)-21
    zeta = np.array([[int(x & y == y) for y in range(1, 8)]
                     for x in range(1, 8)], dtype=np.int64)
    inv = np.array([[int(x & y == y)*(-1)**((x ^ y).bit_count()) for y in range(1, 8)]
                    for x in range(1, 8)], dtype=np.int64)
    assert np.array_equal(zeta@inv, np.eye(7))
    table, poly = weights, event
    for _ in range(B):
        table = table.reshape(7, -1).T@zeta.T
        poly = poly.reshape(7, -1).T@inv
    assert weights@event == table.ravel()@poly.ravel()
    print("Synthetic signed total from supports and from maxima",
          weights@event, table.ravel()@poly.ravel())


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    controls()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss*(1 if sys.platform == "darwin" else 1024) < 1_500_000_000
