"""Load-bearing tests at the row-2186 witness (own price code)."""
from fractions import Fraction as Fr
import sys
sys.path.insert(0, '.')
import price86 as P86
beta = Fr(816009490, 10**9); x = Fr(20065024, 10**8); c = Fr(45458565, 10**10)
base = P86.price(beta, x, c, verbose=False)
print('base c-P-b', float(base['slackP']))
# (a) no wide pending: use the narrow 10-step regime for all j (prob index 3, Q 1023/1000)
saved = P86.prob[:]
P86.prob[4] = P86.prob[3]; P86.prob[5] = P86.prob[3]
r = P86.price(beta, x, c, verbose=False, Qw=Fr(1023, 1000))
print('(a) wide horizons replaced by ten-step ones: c-P-b', float(r['slackP']), ' q(x)', float(r['qx']))
P86.prob[:] = saved
# (b) no singleton refund only / no pair refund only
r = P86.price(beta, x, c, verbose=False)
print('(b) without pair refund', float(base['slackP'] - base['pair']), ' without singleton+2240 refund', float(base['slackP'] - base['known']))
print('    without 2240 x^12 only', float(base['slackP'] - 2240*x**12))
# (c) old ordinary coefficients (no new tables) in U: replace fnew by old f(o) up to 28 and old collision at 29
oldU = 2*(sum(P86.f(P86.o, i)*x**(2*i) for i in range(2, 29)) + P86.d(P86.o, 29)*x**58*base['middle']) - 48*x**6
print('(c) U new', float(base['U']), 'U with row-2178 ordinary at depth 29 and the new middle', float(oldU))
