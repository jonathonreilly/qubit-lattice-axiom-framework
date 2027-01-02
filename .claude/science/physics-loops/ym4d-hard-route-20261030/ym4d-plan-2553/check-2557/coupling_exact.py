#!/usr/bin/env python3
"""Exact integer test of the offset transport of A section 2.1 and of the
whole-circle coupling of A section 2.2 (row 2557 check; guide and exact
finite test only, never a proof step).

Independent construction: the coupling is built explicitly as a matrix of
integer masses (units of 1/(3 n l)) and its three properties are checked:
  (i)   row sums 3l (parent marginal 1/n), column sums 3n (child 1/l);
  (ii)  support inside y <= x <= y+g (child nested in parent);
  (iii) mass >= l (i.e. 1/(3n)) on each designated pair (y,y), (y+g,y).
The rest mass is matched by rank (north-west corner rule), which is the
monotone coupling used in A.  Criterion fixed before the run: zero
violations for all 1 <= g <= l <= 3g with n = l+g <= NMAX.
Also reports the largest l/g for which the construction still works when
the hypothesis l <= 3g is dropped (a negative control: it must fail
somewhere beyond 3g).
"""
import sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 160


def build(l, g):
    n = l + g
    M = [[0] * l for _ in range(n)]
    for y in range(l):
        M[y][y] += l
        M[y + g][y] += l
    rowrem = [3 * l - sum(M[x]) for x in range(n)]
    colrem = [3 * n - sum(M[x][y] for x in range(n)) for y in range(l)]
    if min(rowrem) < 0 or min(colrem) < 0 or sum(rowrem) != sum(colrem):
        return None
    x = y = 0
    while x < n and y < l:
        t = min(rowrem[x], colrem[y])
        M[x][y] += t
        rowrem[x] -= t
        colrem[y] -= t
        if rowrem[x] == 0:
            x += 1
        elif colrem[y] == 0:
            y += 1
        # both zero handled by the first branch then the next loop turn
        while y < l and colrem[y] == 0 and (x >= n or rowrem[x] > 0):
            y += 1
    return M


def ok(l, g, M):
    n = l + g
    if M is None:
        return False
    for x in range(n):
        if sum(M[x]) != 3 * l:
            return False
    for y in range(l):
        if sum(M[x][y] for x in range(n)) != 3 * n:
            return False
    for x in range(n):
        for y in range(l):
            if M[x][y] < 0:
                return False
            if M[x][y] > 0 and not (y <= x <= y + g):
                return False
    for y in range(l):
        if M[y][y] < l or M[y + g][y] < l:
            return False
    return True


def circle(m, l):
    """Whole circle of m cells, children of length l starting half a period
    apart.  Units 1/(3 m l (3m-2l)) are avoided: we only check feasibility
    of the reservation, since every pairing is nested on the circle."""
    # rows: parent origins x (mass 3l each in units 1/(3ml)); columns: child
    # offsets y (mass 3m each).  Designated edges get l units each.
    row = [0] * m
    col = [0] * l
    for x in range(m):
        ya = (0 - x) % m
        yb = (0 - x - m // 2) % m
        if ya < l:
            row[x] += l
            col[ya] += l
        if yb < l:
            row[x] += l
            col[yb] += l
    return max(row) <= 3 * l and max(col) <= 3 * m and \
        sum(3 * l - r for r in row) == sum(3 * m - c for c in col) and \
        all(c == 2 * l for c in col)


bad = 0
cases = 0
for n in range(2, NMAX + 1):
    for g in range(1, n):
        l = n - g
        if not (g <= l <= 3 * g):
            continue
        cases += 1
        if not ok(l, g, build(l, g)):
            bad += 1
            print("VIOLATION l,g =", l, g)
print("proper splits tested:", cases, "violations:", bad)

# the actual rule l(n) = ceil(n/2)+ceil(sqrt n), n > 64
import math
bad2 = 0
cnt2 = 0
for n in range(65, 4001):
    l = (n + 1) // 2 + math.isqrt(n - 1) + 1
    g = n - l
    cnt2 += 1
    if not (0 < g <= l <= 3 * g):
        bad2 += 1
        print("rule violates 0<g<=l<=3g at n =", n)
print("rule l(n), n = 65..4000: cases", cnt2, "violations of 0<g<=l<=3g:", bad2)
bad2b = 0
for n in range(65, 700):
    l = (n + 1) // 2 + math.isqrt(n - 1) + 1
    if not ok(l, n - l, build(l, n - l)):
        bad2b += 1
print("rule l(n), n = 65..699: coupling violations:", bad2b)

# negative control: first failure beyond l = 3g
first_fail = None
for g in range(1, 30):
    for l in range(3 * g + 1, 6 * g + 1):
        if not ok(l, g, build(l, g)):
            if first_fail is None or l / g < first_fail[0]:
                first_fail = (l / g, l, g)
print("negative control, smallest l/g > 3 where the construction fails:", first_fail)

# whole circle
bad3 = 0
cnt3 = 0
for m in range(4, 400, 2):
    for l in range(m // 2 + 1, m):
        cnt3 += 1
        if not circle(m, l):
            bad3 += 1
print("whole-circle reservations tested:", cnt3, "violations:", bad3)
