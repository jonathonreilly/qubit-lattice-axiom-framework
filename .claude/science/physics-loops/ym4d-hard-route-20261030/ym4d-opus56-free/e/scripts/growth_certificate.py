# Forward check, with decimal arithmetic (40 digits) and upward inflation, of the one-box criterion in Section 4.4.
# Input: a start pair (a,b), a cap y0 for S(a d; (b d)^3), and a route of pairs.  Every enlargement is certified by exhibiting x with
#     b log(1+x) - a log(1+x^(b/a)) >= h log(1+y),   x < 1,   and   h log(1+y) < (b-a) log 2 .
# Output: the caps, the worst rate  min over stages of  -log(cap)/a, and the infinite tail by doubling.
from decimal import Decimal as D, getcontext
getcontext().prec = 40
INFL = D(1) + D(10) ** -25

def ln1p(x):
    return (D(1) + x).ln()

def enlarge(y, a, b, h):
    if h == b:
        return y
    t = D(h) * ln1p(y) * INFL
    if not t < D(b - a) * D(2).ln():
        return None
    e = D(b) / D(a)
    f = lambda x: D(b) * ln1p(x) - D(a) * ln1p((x.ln() * e).exp())
    lo, hi = y / 2, D(1) - D(10) ** -30
    for _ in range(110):
        m = (lo + hi) / 2
        if f(m) < t:
            lo = m
        else:
            hi = m
    assert f(hi) >= t
    return hi * INFL

def run(y0, pairs, show=False):
    y = D(y0)
    a, b = pairs[0]
    rate = -y.ln() / a
    rows = [((a, b), y)]
    for (t, h) in pairs[1:]:
        assert t >= a and h >= b and b > a
        for _ in range(3):
            y = enlarge(y, a, b, h)
            if y is None:
                return None
        y = (y.ln() * D(t) / D(a)).exp() * INFL
        a, b = t, h
        rate = min(rate, -y.ln() / a)
        rows.append(((a, b), y))
    # infinite tail: (a,b) -> (2a,2b), each of the three sides multiplies the cap by at most lam, checked for all smaller y by the inequality
    #   log(1+x) - (a/b) log(1+x^(b/a)) >= x (1 - x/2 - x^(b/a-1)),  increasing condition as x decreases
    lam = D('2.1')
    x = lam ** 3 * y
    ok = lam * (1 - x / 2 - (x.ln() * (D(b) / D(a) - 1)).exp()) > 2
    tail_rate = -y.ln() / a - 2 * (lam ** 3).ln() / a      # sum over the doublings of log(lam^3)/(a 2^k), k >= 0
    # the map y -> (lam^3 y)^2 must not increase y
    ok = ok and (lam ** 3 * y) ** 2 < y
    return y, ok, min(rate, tail_rate), rows

A = [(2, 3), (2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (8, 13), (10, 16), (13, 20), (16, 26), (20, 32), (26, 40), (32, 52), (40, 64), (52, 80)]
if __name__ == '__main__':
    import sys
    tests = [
        ('0.0081', [(2, 3), (2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (8, 12), (10, 16), (13, 20), (17, 25), (21, 31), (25, 37), (30, 43), (35, 50), (41, 57), (48, 65), (56, 74), (64, 84), (76, 98), (90, 114)]),
        ('0.0086', [(2, 3), (2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (7, 13), (8, 13), (9, 17), (10, 17), (11, 17), (12, 22), (13, 22), (14, 22), (15, 29), (16, 29), (17, 29), (18, 29), (19, 37), (20, 37), (21, 37), (22, 37), (23, 37), (24, 46), (25, 46), (26, 46), (27, 46), (28, 46), (29, 46), (30, 58), (31, 58), (32, 58), (33, 58), (34, 58), (35, 58), (36, 58), (37, 58), (38, 58), (39, 58), (40, 58)]),
        ('0.024', [(1, 2), (2, 3), (2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (7, 13), (8, 13), (9, 17), (10, 17), (11, 17), (12, 22), (13, 22), (14, 22), (15, 29), (16, 29), (17, 29), (18, 29), (19, 37), (20, 37), (21, 37), (22, 37), (23, 37), (24, 46), (25, 46), (26, 46), (27, 46), (28, 46), (29, 46), (30, 58), (31, 58), (32, 58), (33, 58), (34, 58), (35, 58), (36, 58), (37, 58), (38, 58), (39, 58)]),
        ('0.0275', [(2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (7, 13), (8, 13), (9, 17), (10, 17), (11, 17), (12, 22), (13, 22), (14, 22), (15, 29), (16, 29), (17, 29), (18, 29), (19, 37), (20, 37), (21, 37), (22, 37), (23, 37), (24, 46), (25, 46), (26, 46), (27, 46), (28, 46), (29, 46), (30, 58), (31, 58), (32, 58), (33, 58), (34, 58), (35, 58), (36, 58), (37, 58), (38, 58), (39, 58), (40, 58)]),
        ('0.092', [(1, 3), (2, 3), (2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (7, 13), (8, 13), (9, 17), (10, 17), (11, 17), (12, 22), (13, 22), (14, 22), (15, 29), (16, 29), (17, 29), (18, 29), (19, 37), (20, 37), (21, 37), (22, 37), (23, 37), (24, 46), (25, 46), (26, 46), (27, 46), (28, 46), (29, 46), (30, 58), (31, 58), (32, 58), (33, 58), (34, 58), (35, 58), (36, 58), (37, 58), (38, 58), (39, 58)]),
        ('0.165', [(1, 4), (2, 4), (3, 5), (4, 6), (5, 8), (6, 10), (7, 13), (8, 13), (9, 17), (10, 17), (11, 17), (12, 22), (13, 22), (14, 22), (15, 29), (16, 29), (17, 29), (18, 29), (19, 37), (20, 37), (21, 37), (22, 37), (23, 37), (24, 46), (25, 46), (26, 46), (27, 46), (28, 46), (29, 46), (30, 58), (31, 58), (32, 58), (33, 58), (34, 58), (35, 58), (36, 58), (37, 58), (38, 58), (39, 58), (40, 58)]),
    ]
    for y0, r in tests:
        # append doublings until the tail test holds
        rr = list(r)
        for k in range(12):
            res = run(y0, rr)
            if res is None:
                print(y0, r[0], 'FAILS'); break
            y, ok, rate, rows = res
            if ok:
                print('start', r[0], y0, ': tail reached at', rr[-1], 'cap %.3E' % y, ' rate at least %.4f per d, i.e. 1/(%.2f d)' % (rate, 1 / rate)); break
            rr.append((2 * rr[-1][0], 2 * rr[-1][1]))
        else:
            print(y0, r[0], 'tail not reached')
        if '-v' in sys.argv:
            for p, v in rows:
                print('   ', p, '%.4E' % v)
