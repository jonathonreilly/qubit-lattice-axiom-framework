"""Final exact certificates. usage: certify_all.py MARKEDFILE R HVECFILE beta_num beta_den x_num x_den P0_num P0_den [rho_num rho_den]"""
import sys
from fractions import Fraction as Q
import price
a = sys.argv
d = price.load(a[1], a[3]); R = int(a[2]); co = price.coefficients(d, R)
beta = Q(int(a[4]), int(a[5])); x = Q(int(a[6]), int(a[7])); P0 = Q(int(a[8]), int(a[9]))
rho = Q(int(a[10]), int(a[11])) if len(a) > 11 else None
ok, pr = price.certify(beta, x, co, d, R, rho=rho, P0=P0)
print("  2U =", float(2*pr['U']), "< 1;  P + x^14 < P0:", pr['P'] + x**14 < P0, " P0 =", P0, " a = P0 - x^14, b = x^14")
print("  r_lower(beta) =", float(price.r_lower(beta)))
assert ok
