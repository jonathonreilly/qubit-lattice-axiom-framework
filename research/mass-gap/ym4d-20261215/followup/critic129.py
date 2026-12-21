"""Exact small controls for the finite bridge comparison, independent of limit estimates."""

from fractions import Fraction as F
from itertools import product


def matching_test():
    # Finite completion of the tree on words of length at most four.
    d, q = 4, 3
    letters = range(d)
    words = [()]
    for length in range(1, 5):
        words.extend([w for w in product(letters, repeat=length)
                      if all(a != b for a, b in zip(w, w[1:]))])
    if len(words) % 2:
        words.append(None)
    index = {word: i for i, word in enumerate(words)}
    matchings = []
    for i in letters:
        matching = {}
        for u, word in enumerate(words):
            if word is not None and len(word) < 4 and (not word or word[-1] != i):
                v = index[word+(i,)]
                matching[u], matching[v] = v, u
        rest = iter(v for v in range(len(words)) if v not in matching)
        for u, v in zip(rest, rest):
            matching[u], matching[v] = v, u
        assert all(v != matching[v] and matching[matching[v]] == v
                   for v in range(len(words)))
        matchings.append(matching)

    def walk(start, indices):
        v, x = 0, start
        for i in indices:
            v = matchings[i][v]
            if i < q:
                x = (i-x) % q
        return v, x

    # At the selected root the visible vertex data identify the word.
    recovered, stripped = {}, {}
    bad = errors = 0
    for w in product(letters, repeat=4):
        good = all(a != b for a, b in zip(w, w[1:]))
        end = walk(0, w)[0]
        if good:
            assert words[end] == w
            recovered[end] = w
        else:
            bad += 1
        for x in range(q):
            middle = walk(x, w[:2])[1]
            last = walk(x, w)[1]
            if good:
                stripped.setdefault((x, last), set()).add(middle)
            estimate = walk(x, words[end][:2])[1] if good else x
            errors += (middle == 0) != (estimate == 0)
    assert len(recovered) == d*(d-1)**3
    assert all(len(z) == 4 for z in recovered.values())
    assert any(len(values) > 1 for values in stripped.values())
    assert 0 < errors <= 2*bad
    print("Reduced words, failures, errors over all labels", len(recovered), bad, errors)


def label_test(m, q):
    # Form the compressed transition by direct summation over both refreshed gates.
    labels = range(q)
    lam = F(m, m+1)

    def step(i, j, t=1):
        return (i == j)*lam**t+(1-lam**t)/q

    def gate(i, j, pin):
        return step(i, j)*step(j, pin, m)/step(i, pin, m+1)

    def bridge(j, y, k):
        return step(j, y)*step(y, k)/step(j, k, 2)

    hold = lam**4*F(m, m+1)**2
    leave = (1-lam)*lam**m*lam*F(m, m+1)*lam/(1+lam)
    total = fixed = F(0)
    for l, r in product(labels, repeat=2):
        T = [[sum(gate(i, j, l)*gate(i, k, r)*bridge(j, y, k)
                  for j, k in product(labels, repeat=2)) for y in labels]
             for i in labels]
        assert all(sum(row) == 1 and row[i] >= hold for i, row in enumerate(T))
        u = [F(int(i == 0)) for i in labels]
        for _ in range(m):
            u = [sum(a*b for a, b in zip(row, u)) for row in T]
        if l != 0 and r != 0:
            assert 1-T[0][0] >= leave
            assert 1-u[0] >= m*leave*hold**(m-1)
        mass = step(0, l, m+1)*step(0, r, m+1)
        total += mass*(1-u[0])
        fixed += mass*(1-T[0][0])
    assert 1 > total > fixed > 0
    print("Label count, stride denominator, refreshed exceeds frozen", q, m, total > fixed)


if __name__ == "__main__":
    matching_test()
    for q in (2, 3, 4):
        for m in (2, 5):
            label_test(m, q)
