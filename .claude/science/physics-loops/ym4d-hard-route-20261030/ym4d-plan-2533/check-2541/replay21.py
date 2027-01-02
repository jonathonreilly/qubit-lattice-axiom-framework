# replay21.py -- guide: INPUT's table (orbit sums) and weights (21) pushed through MY integrator.
from fractions import Fraction as Fr
import twoloop_int as TI
S = TI.S
def jet(v, l): return S(0, [Fr(v), Fr(l)])
def tot(t): return t[0] + t[1]
rows = [('A',   jet(12, -30),              (0, 1, 1, 1, 1)),
        ('A^2', jet(-8, 20),               (-1, 1, 1, 1, 1)),
        ('AH',  jet(22, -53),              (0, 1, 1, 0, 1)),
        ('A^2H',jet(-22, 89),              (-1, 1, 1, 0, 1)),
        ('E',   jet(Fr(-31, 2), Fr(101, 4)), (1, 1, 1, 1, 0)),
        ('E^2', jet(-19, Fr(69, 2)),       (1, 1, 1, 1, -1)),
        ('E^3', jet(-4, 8),                (1, 1, 1, 1, -2))]
total = TI.ZERO_S
cls = {}
for name, c, idx in rows:
    f = tot(TI.F(*idx))
    v = c * f
    print('%-5s F%s = %s   contribution %s' % (name, idx, f.show(-2, -1), v.show(-2, -1)))
    total = total + v
    k = 'central' if name.startswith('E') else ('single' if name in ('A', 'A^2') else 'opposite')
    cls[k] = cls.get(k, TI.ZERO_S) + v
# self-energy as INPUT writes it: 4 Pi t0 (I0 - 2 I1 + I2), Pi=(3D-2)/(2(D-1)), t0=(64-56D+12D^2)/32
D = TI.DSER
Pi = (D * 3 + S.const(-2)) * ((D + S.const(-1)) * 2).inv()
t0 = (S.const(64) + D * (-56) + D * D * 12) * Fr(1, 32)
I0 = tot(TI.F(0, 1, 1, 1, 1)); I1 = tot(TI.F(0, 1, 1, 0, 1)); I2 = tot(TI.F(-1, 1, 1, 0, 1))
se = Pi * t0 * 4 * (I0 - I1 * 2 + I2)
cls['self-energy'] = se
total = total + se
for k in ('central', 'single', 'opposite', 'self-energy'):
    print('%-12s %s' % (k, cls[k].show(-2, -1)))
print('sum          %s' % total.show(-2, -1))
# my own self-energy class directly from the Wick engine is printed by diag2.py
