"""Finite controls for RI151i (3), (5) to (7) and (11). No lattice simulation."""
from collections import defaultdict
from fractions import Fraction as Fr
from math import prod
import os
import resource
import sys

assert os.getpriority(os.PRIO_PROCESS, 0) > 0
assert all(os.getenv(k) == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
import numpy as np


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak *= 1 if sys.platform == "darwin" else 1024
    assert peak < 1_500_000_000
    return peak


# Rows x or y use components of x-1 or y-1. Crossing letters use q-1.
# A term is h**b times row and crossing factors, then the ordered test word.
# The one-link potential is V(x) = 2(1-x_0). All coefficients are dyadic.
def unit(i, j):
    if not i or not j:
        return 1, i + j
    if i == j:
        return -1, 0
    return (1 if (j-i) % 3 == 1 else -1), 6-i-j


def add(letters, *tail):
    return tuple(sorted(letters + tail))


def degree(key):
    b, row, q, word = key
    return 2*b + len(row) + len(q) + len(word)


def diff(key, i, left):
    """Differentiate at fixed other endpoint, recording h as b + 1."""
    b, row, q, word = key
    for slot, letters in enumerate((row, q)):
        for k, j in enumerate(letters):
            for t in range(4):
                sign, out = unit(t, i) if slot and not left else unit(i, t)
                if out != j:
                    continue
                if slot and not left:
                    sign = -sign
                rest = letters[:k] + letters[k+1:]
                for part in ((rest, (0,)+rest) if t == 0 else (add(rest, t),)):
                    r, v = (row, part) if slot else (part, q)
                    yield sign, (b+1, r, v, word)


def kernel(terms, left, wrong_order=False):
    """(B T)/T on the left or (T B)/T on the right, via Haar transpose."""
    ans = defaultdict(int)
    for (b, row, q, word), c in terms.items():
        poly = {(b, () if left else row, q, ()): c}
        for i in (word[::-1] if left or wrong_order else word):
            nxt = defaultdict(int)
            for key, v in poly.items():
                l, a, z, _ = key
                sign = 1 if left else -1
                nxt[l, add(a, i), z, ()] -= 2*sign*v
                nxt[l, a, add(z, i), ()] -= v
                for scale, term in diff(key, i, left):
                    nxt[term] += sign*scale*v
            poly = nxt
        for (l, a, z, _), v in poly.items():
            ans[l, add(a, *row) if left else a, z, ()] += v
    return {k: v for k, v in ans.items() if v}


def change_row(poly):
    """Expand x-1 = (y-1) + (q-1) + (q-1)(y-1)."""
    result = defaultdict(int)
    for (b, row, q, word), value in poly.items():
        terms = {((), q): value}
        for i in row:
            nxt = defaultdict(int)
            for (r, z), c in terms.items():
                nxt[add(r, i), z] += c
                nxt[r, add(z, i)] += c
                for a in range(4):
                    for j in range(4):
                        sign, ind = unit(a, j)
                        if ind == i:
                            nxt[add(r, j), add(z, a)] += sign*c
            terms = nxt
        for (r, z), c in terms.items():
            result[b, r, z, word] += c
    return result


def move(lhs, cut, bad_sign=False):
    pending = change_row(lhs)
    kept, stopped = defaultdict(int), defaultdict(int)
    while pending:
        nxt = defaultdict(int)
        for key, c in pending.items():
            if not c:
                continue
            b, row, q, word = key
            if degree(key) >= cut:
                stopped[key] += c
            elif not q:
                kept[key] += c
            elif q[-1]:
                i, z = q[-1], q[:-1]
                for scale, term in diff((b, row, z, word), i, False):
                    nxt[term] -= scale*c
                nxt[b, add(row, i), z, word] += (-2 if bad_sign else 2)*c
                nxt[b, row, z, (i,)+word] -= c
            else:
                for j in range(4):
                    nxt[b, row, add(q[:-1], j, j), word] -= Fr(c, 2)
        pending = nxt
    assert all(degree(key) >= cut for key in stopped)
    assert all(2 <= degree(key) < cut for key in kept)
    rem = kernel(stopped, False)
    assert all(degree(key) >= cut for key in rem)
    return {k: v for k, v in kept.items() if v}, rem


def rational_points():
    # Stereographic points, both antipodes and coincident endpoints.
    pts = []
    for u in ((0, 0, 0), (1, 2, -2), (2, -1, 3), (-1, 1, 1)):
        d = 1 + sum(x*x for x in u)
        pts.append((Fr(2-d, d),) + tuple(Fr(2*x, d) for x in u))
    for i, x in enumerate(pts):
        for y in (x, tuple(-u for u in x), pts[(i+1) % len(pts)]):
            # Independent dot and cross product formula for x conjugate(y).
            a, b, c, d = x
            e, f, g, k = y
            q = (a*e+b*f+c*g+d*k, b*e-a*f-c*k+d*g,
                 c*e-a*g-d*f+b*k, d*e-a*k-b*g+c*f)
            yield (a-1, b, c, d), (e-1, f, g, k), (q[0]-1,)+q[1:], Fr(2, 7+i)


def evaluate(terms, v, z, h):
    return sum(c*h**b*prod(v[i] for i in r)*prod(z[i] for i in q)
               for (b, r, q, _), c in terms.items())


def crossing():
    count = wrong_sign = wrong_order = 0
    # The mixed word forces noncommuting derivative indices.
    marks = [{(0, (j, j), (), ()): Fr(1, 2) for j in range(4)},
             {(0, (1, 2), (), ()): 1, (0, (), (), (1, 3)): 1}]
    for cut in (3, 4, 5):
        for terms in marks:
            for step in range(3):
                lhs = kernel(terms, True)
                terms, rem = move(lhs, cut)
                rhs = kernel(terms, False)
                wrong, wrong_rem = move(lhs, cut, True)
                wrong = kernel(wrong, False)
                reversed_rhs = kernel(terms, False, True)
                for x, y, z, h in rational_points():
                    target = evaluate(lhs, x, z, h)
                    err = evaluate(rem, y, z, h)
                    assert target == evaluate(rhs, y, z, h) + err
                    wrong_sign += target != (evaluate(wrong, y, z, h)
                                             + evaluate(wrong_rem, y, z, h))
                    wrong_order += target != evaluate(reversed_rhs, y, z, h) + err
                    count += 1
                memory()
    assert wrong_sign and wrong_order
    print("exact kernel identities", count, "rejected sign/order", wrong_sign, wrong_order)


def projected():
    # A two-element gauge orbit in each of four fibers.
    rng = np.random.default_rng(151)
    even = np.kron(np.eye(4), np.array([[1.], [1.]])/np.sqrt(2))
    odd = np.kron(np.eye(4), np.array([[1.], [-1.]])/np.sqrt(2))
    proj = even @ even.T
    flip = 2*proj - np.eye(8)
    errors, mutants, lost, discrepancy = [], [], [], []
    for _ in range(8):
        base = rng.uniform(.1, 1., (8, 8))
        base = base @ base.T + 3*np.eye(8)
        t0 = (base + flip @ base @ flip)/2
        lam, eig = np.linalg.eigh(even.T @ t0 @ even)
        other, basis = np.linalg.eigh(odd.T @ t0 @ odd)
        other_vec = odd @ basis
        vec = even @ eig
        ratio = lam[:, None]/lam[None, :]
        words = [rng.normal(size=(8, 8)) for _ in range(5)]
        rem = [a @ t0 - t0 @ b for a, b in zip(words, words[1:])]
        start = vec.T @ words[0] @ vec
        good = bad = vec.T @ words[-1] @ vec
        for r in rem[::-1]:
            good = ratio*good + (vec.T @ r @ vec)/lam[None, :]
            bad = ratio*bad + (vec.T @ r @ vec)/lam[:, None]
        errors.append(np.max(abs(start-good)))
        mutants.append(np.max(abs(start-bad)))
        for period in (3, 4, 7, 12):
            z = sum(lam**period)
            for r in rem:
                mat = r.T @ r @ np.linalg.matrix_power(t0, period-2)
                direct = sum(lam**period*np.sum((r @ vec/lam)**2, axis=0))/z
                errors.append(abs(np.trace(mat @ proj)/z-direct)/(1+direct))
                # The missing projection adds precisely the odd-sector trace.
                expected = sum(other**(period-2)*np.sum((r @ other_vec)**2, axis=0))/z
                change = np.trace(mat)/z-direct
                discrepancy.append(abs(change-expected)/(1+direct))
                lost.append(change/(1+direct))
    # Moderate spectra and four iterations in binary64.
    print("projected comparisons", len(errors), "max error", max(errors),
          "min wrong divisor change", min(mutants))
    print("odd-sector comparisons", len(lost), "min change", min(lost),
          "max error", max(discrepancy))
    assert min(lost) > 0 and max(discrepancy) < 5e-13
    assert max(errors) < 2e-9 and min(mutants) > 1e-6


if __name__ == "__main__":
    crossing()
    projected()
    print("PASS RI151i finite controls, peak bytes", memory())
