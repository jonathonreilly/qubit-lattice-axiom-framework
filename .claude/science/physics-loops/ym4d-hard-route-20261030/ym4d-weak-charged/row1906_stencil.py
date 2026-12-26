"""Tighten the published 48-grid radii using only integer stencil tests.

Use the shared numeric lease and guard.py. No inverse proposals are regenerated.
"""
import hashlib
import os
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import resource
import sys

from stencil import build, DEN

GRID = Path(__file__).with_name('row1883-midpoint48.tsv')
GRID_SHA = 'f7cd4b9ffef8d619fa7db47f06af6e4e078d7d4b83e0b0b52feaceea8911be64'
SCALE = 10**8
COUNT = 24**4


def limits():
    if sys.platform != 'darwin' or os.getpriority(os.PRIO_PROCESS, 0) < 10:
        raise SystemExit('Run under the macOS guard at nice 10 or higher.')
    if os.getloadavg()[0] > 8 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 1_900_000_000:
        raise SystemExit('Stopped at the load or memory limit.')


def sqrt_up(x, denominator=100000):
    a = isqrt(x.numerator * denominator**2 // x.denominator)
    return F(a + (a*a*x.denominator < x.numerator*denominator**2), denominator)


def outward(x, denominator, lower):
    scaled = x * denominator
    if lower:
        return F(scaled.numerator // scaled.denominator, denominator)
    return F(-((-scaled.numerator) // scaled.denominator), denominator)


def abs_sums(n, terms, strip=False):
    rows = [0]*n
    cols = [0]*n
    for shift, i, j, value in terms:
        a = abs(value)
        if strip:
            a *= 4**max(map(abs, shift))
        rows[i] += a
        cols[j] += a
    return max(max(rows), max(cols))


def gram_bound(n, terms, square=False):
    """Bound sup_k ||M(k)||^2 via |coefficients of M* M| and a positive vector."""
    rows = [[] for _ in range(n)]
    for t, i, j, a in terms:
        rows[i].append((j, t, a))
    coeff = [defaultdict(int) for _ in range(n)]
    for row in rows:
        limits()
        for j, t, a in row:
            for h, u, b in row:
                delta = tuple(q-p for p, q in zip(t, u))
                coeff[j][h, delta] += a*b
    weights = []
    # To tighten the leading factor, square the *signed Laurent Gram*
    # before summing absolute values. Discard each expanded output row
    # as soon as its absolute coefficient sums have been formed.
    initial = coeff
    displacement_sum = {}
    for row in initial:
        if square:
            limits()
            expanded = defaultdict(int)
            for (h, t), a in row.items():
                if not a:
                    continue
                for (j, u), b in initial[h].items():
                    if not b:
                        continue
                    key = (t, u)
                    v = displacement_sum.get(key)
                    if v is None:
                        v = tuple(x+y for x, y in zip(t, u))
                        displacement_sum[key] = v
                    expanded[j, v] += a*b
            row = expanded
        entries = defaultdict(int)
        for (j, _), a in row.items():
            entries[j] += abs(a)
        weights.append([(j, a) for j, a in entries.items() if a])
    # The majorant is symmetric. Rows that vanish also have zero column.
    w = [1]*n
    best = None
    for _ in range(17):
        limits()
        v = [sum(a*w[j] for j, a in row) for row in weights]
        bound = max((F(b, a) for a, b in zip(w, v) if b), default=F(0))
        best = bound if best is None else min(best, bound)
        w = [max(1, a) for a in v]
    return best


def factor_ratios():
    n, stencil, _ = build()
    ratios = {}
    strip = {}
    round_ratio = sqrt_up(F(1, 2))
    for col, (name, divisor) in enumerate(zip('SADECN', (1, 3, 9, 54, 81, 81))):
        if name == 'S':
            continue
        limits()
        terms = [(t, i, j, v[col]) for (t, i, j), v in stencil.items() if v[col]]
        old = abs_sums(n, terms)
        strip[name] = F(abs_sums(n, terms, strip=True), DEN*divisor)
        if name in 'ADE':
            star = [(tuple(-x for x in t), j, i, v) for t, i, j, v in terms]
            squared = min(gram_bound(n, terms), gram_bound(n, star))
            ratio = sqrt_up(squared / old**2)
            if name == 'A':
                fourth = gram_bound(n, terms, square=True)
                ratio = min(ratio, sqrt_up(sqrt_up(fourth/old**4, 10**12)))
        else:
            entries = defaultdict(int)
            for _, i, j, a in terms:
                entries[i, j] += abs(a)
            squared = sum(a*a for a in entries.values())
            ratio = sqrt_up(F(squared, ((isqrt(n)+1)*old)**2))
        ratios[name] = min(F(1), max(round_ratio, ratio))
        print(name, 'norm ratio <=', ratio, 'factor radius ratio <=', ratios[name],
              'strip norm <=', strip[name], flush=True)
    return ratios, strip


def archived_grid():
    raw = GRID.read_bytes()
    if hashlib.sha256(raw).hexdigest() != GRID_SHA:
        raise ValueError('unexpected row 1883 grid')
    lines = raw.splitlines()
    if lines[0] != b'# row1883 midpoint N=48 signed endpoint units 1e-8':
        raise ValueError('unexpected grid header')
    start = 0
    totals = [0]*4
    for line in lines[1:]:
        first, last, cl, cu, nl, nu = map(int, line.split())
        if first != start or last != min(first+128, COUNT) or not first < last or cl > cu or nl > nu:
            raise ValueError('incomplete or invalid grid')
        totals = [a+b for a, b in zip(totals, (cl, cu, nl, nu))]
        start = last
    if start != COUNT:
        raise ValueError('missing nodes')
    return [F(a, COUNT*SCALE) for a in totals]


def bulk_tail(strip):
    a, d, e, c, n = (strip[key] for key in 'ADECN')
    mx = 7_800_000
    norm = 248*(mx**2*((17*a+d)**2+2*a*e)+mx*(c+n/2))+F(4, 9)
    return 8*norm/(4**48-1)


def c_interval():
    def atan(q):
        lo = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(8))
        return lo, lo+F(1, 17*q**17)
    a, b = atan(5)
    d, e = atan(239)
    pi_lo, pi_hi = 16*a-4*e, 16*b-4*d
    log_lo = sum(F(1, 4**j*(2*j+1)) for j in range(12))
    log_hi = log_lo + F(4, 3*25*4**12)
    return 11*log_lo/(3*pi_hi**2), 11*log_hi/(3*pi_lo**2)


def main():
    limits()
    ratios, strip = factor_ratios()
    cl, cu, nl, nu = archived_grid()
    rch = max(ratios[m] for m in 'ADEC')
    rn = ratios['N']
    # Each endpoint was rounded by less than one unit. The midpoint of
    # an archived interval differs from the old centre by at most half a unit.
    centre = (cl+cu+nl+nu)/2
    radius = (rch*(cu-cl)+rn*(nu-nl))/2 + F(1, SCALE)
    tail = bulk_tail(strip)
    lo, hi = centre-radius-tail, centre+radius+tail
    c_lo, c_hi = c_interval()
    pass_low = lo-(c_hi+F(100, 243)-F(1, 16))
    pass_high = c_lo+F(100, 243)+F(1, 16)-hi
    print('48-grid sums', *(int(x*COUNT*SCALE) for x in (cl, cu, nl, nu)))
    print('charged ratio', rch, 'neutral ratio', rn)
    print('full bulk tail <=', outward(tail, 10**10, False))
    print('b0 outward in millionths', *(int(outward(x, 10**6, low)*10**6)
                                            for x, low in ((lo, True), (hi, False))))
    print('lower bounds on entry margins', outward(pass_low, 10**8, True),
          outward(pass_high, 10**8, True))
    print('entry included', pass_low > 0 and pass_high > 0)
    limits()


if __name__ == '__main__':
    main()
