from fractions import Fraction as Fr
import math, sys
sys.path.insert(0, '.')
from price import o, d, f, W
rho = Fr(687, 1000); A = Fr(617, 1000); B = Fr(964, 1000)
g = (12/13)**2
def bias(z): return (1 + z**6)/((1 + z**2)*(1 + z**4))
def pb(p, b): return (1 + (2*p - 1)**b)/2
def checks(z):
    z = Fr(z); p = bias(z)
    zf = float(z); pf = float(p); rf = float(rho)
    # direct check of combined parity*visit factor for all (a,b) up to 12 against A^a B^b
    worst = 0
    for a in range(0, 13):
        for bb in range(0, 13):
            if a == 0 and bb == 0: continue
            par = 0.5**g if a > 0 else pb(pf, bb)**g
            vis = rf**(max(3*a + 2*bb - 4, 0)/2)
            worst = max(worst, par*vis/(float(A)**a*float(B)**bb))
    Q = (2*B*(z + z**3) + 2*A*z**2 + 2*z**4)/(1 - z**4)
    btw = 1 + 4*z/(1 - z)
    Jp = 1 + 2*z/(1 - z)
    C = Jp + 2*Jp**2*Q/(1 - Q*btw)
    return dict(p=float(p), worst=worst, Q=float(Q), Qbtw=float(Q*btw), C=float(C))
print('z=421/2000', checks(Fr(421, 2000)))
print('z_f=2101/10^4', checks(Fr(2101, 10000)))
print('2^-gamma', 0.5**g)
# direct enumeration of run sums for a square (4-cycle): verify the parity fractions
def run_sums(z, N=200):
    adj_same = adj_other = opp0 = opp1 = ret = 0.0
    # positions 0..3, start 0, adjacent exit = 1, opposite = 2. Plaquette marks m0..m3 symbolic: parity rel. to base route
    for direction in (+1, -1):
        for n in range(1, N):
            pos = (direction*n) % 4
            laps_marks = None
            # mark in units: count of each plaquette traversed mod 2 -> express relative to base
            cnt = [0]*4
            x = 0
            for s in range(n):
                e = x if direction == 1 else (x - 1) % 4
                cnt[e] ^= 1
                x = (x + direction) % 4
            w = z**n
            if pos == 1:
                base = [1, 0, 0, 0]
                if cnt == base: adj_same += w
                elif cnt == [0, 1, 1, 1]: adj_other += w
                else: raise SystemExit('bad')
            elif pos == 2:
                if cnt == [1, 1, 0, 0]: opp0 += w
                elif cnt == [0, 0, 1, 1]: opp1 += w
                else: raise SystemExit('bad2')
            elif pos == 0:
                ret += w
    return adj_same, adj_other, opp0, opp1, ret
z = 421/2000
a1, a2, o0, o1, rt = run_sums(z)
print('enum adj', a1 + a2, (z + z**3)/(1 - z**4), 'frac', max(a1, a2)/(a1 + a2), float(bias(Fr(421, 2000))))
print('enum opp', o0, o1, 'ret', rt, 2*z**4/(1 - z**4))
