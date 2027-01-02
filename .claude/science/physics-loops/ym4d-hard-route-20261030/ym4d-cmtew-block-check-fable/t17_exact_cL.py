"""Control 16: exact recomputation of the two raw spin contractions (L829-L832)
from my own stencils rounded at the submission's scales 405000 (D_0) and
1250 (K'), and of the rational conversions of the six totals (L854-L862).
Criterion (before the run): exact integer equality with
 sum |405000 D_0|^2 = 1301474140704 and
 -sum_{i,j,z} H_ij(z) H_ji(-z) = 85528850243413063680, H = (1250 K')(405000 D_0);
and the stated rationals N, E_F, E_I, E_A, T."""
import numpy as np
from fractions import Fraction as Q
from scipy import sparse as sp
import sys2, blk
n = 324
Sy = sys2.System('full', 'c')
mid = np.array([sys2.link_pos(r, mu) for (r, mu) in blk.ALL_TYPES])
def real_int(I, J, ud, vals, den):
    z = np.rint(ud - (mid[J] - mid[I])).astype(np.int64)
    acc = {}
    for i, j, zz, v in zip(I, J, map(tuple, z), vals):
        acc[(zz, int(i), int(j))] = acc.get((zz, int(i), int(j)), 0.0) + v
    return acc
K = Sy.K; V = Sy.V
kacc = real_int(K.uI, K.uJ, K.ud, Sy.Kv, 1250)
dacc = real_int(V.uI, V.uJ, V.ud, -1j*Sy.Vt(1), 405000)
for key, v in real_int(K.uI, K.uJ, K.ud, -Sy.Kv*K.ud[:, 0]*K.ud[:, 1], 405000).items():
    dacc[key] = dacc.get(key, 0.0) + v
def integerize(acc, den):
    out = {}; worst = 0.0
    for key, v in acc.items():
        assert abs(v.imag) < 1e-12
        x = v.real*den; xi = round(x); worst = max(worst, abs(x - xi))
        if xi: out[key] = xi
    assert worst < 1e-6, worst
    return out, worst
Ki, wk = integerize(kacc, 1250); Di, wd = integerize(dacc, 405000)
print('max distance to integers: K', wk, ' D_0', wd, ' entries', len(Ki), len(Di))
d2 = sum(v*v for v in Di.values())
print('sum |405000 D_0|^2 =', d2, ' match:', d2 == 1301474140704)
# H = K * D (Laurent product), H[z][i,j] = sum_{x+y=z} sum_l K[x][i,l] D[y][l,j]
Krow = {}
for (z, i, l), v in Ki.items(): Krow.setdefault(l, []).append((z, i, v))
H = {}
for (y, l, j), d in Di.items():
    for (x, i, kv) in Krow.get(l, []):
        key = (tuple(a+b for a, b in zip(x, y)), i, j)
        H[key] = H.get(key, 0) + kv*d
tr = -sum(v*H.get((tuple(-a for a in z), j, i), 0) for (z, i, j), v in H.items())
print('-sum H_ij(z) H_ji(-z) =', tr, ' match:', tr == 85528850243413063680)
lam = Q(3, 128)
cL = lam**2*Q(tr, (1250*405000)**2) - 2*lam*Q(d2, 405000**2)
print('c_L =', cL, ' match:', cL == Q(-318290781191359, 1687500000000000))
D = 2**24; LF = 9*625*D; LI = 625*D; LA = 31640625*625*D; ad = 5062500000000
tot = [409335077716706, 9685468335266927882, 566000668651166044, 256796938659885393399050645776, -51142926819832632136, -61108956282276]
N = Q(tot[0], D*D); EF = Q(tot[1], LF*LF); EI = Q(tot[2], LI*LI); EA = Q(tot[3], LA*LA); T = Q(tot[4], D*ad) + Q(tot[5], D*LI)
print('N match', N == Q(204667538858353, 140737488355328), ' E_F match', EF == Q(4842734167633463941, 4453022092492800000000),
      ' E_I match', EI == Q(141500167162791511, 27487790694400000000),
      ' E_A match', EA == Q(16049808666242837087440665361, 6879707136000000000000000000000000),
      ' T match', T == Q(-838409094408605067181849, 1391569403904000000000000))
