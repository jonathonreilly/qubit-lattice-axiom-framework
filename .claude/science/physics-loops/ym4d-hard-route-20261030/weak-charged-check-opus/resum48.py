"""Re-add the 48-point checkpoint and redo the endpoint arithmetic of row 1883."""
from fractions import Fraction as F
import math
import sys

path = sys.argv[1]
lines = open(path).read().splitlines()
assert lines[0] == "# row1883 midpoint N=48 signed endpoint units 1e-8"
count = 24**4
tot = [0]*4
first = 0
for ln in lines[1:]:
    a, b, cl, cu, nl, nu = map(int, ln.split())
    assert a == first and b == min(a+128, count) and cl <= cu and nl <= nu
    tot = [t+v for t, v in zip(tot, (cl, cu, nl, nu))]
    first = b
assert first == count
d = 10**8 * count
print("rows", len(lines)-1, "sums", *tot, "divisor", d)
cl, cu, nl, nu = (F(t, d) for t in tot)
d48 = 33177600000000
print("d48 matches", d == d48)
print("charged", float(cl), float(cu), "neutral", float(nl), float(nu))
full_l, full_h = cl+nl, cu+nu
print("full grid", full_l, full_h, float(full_l), float(full_h))
print("full numerators", full_l*d48, full_h*d48)
L, H = full_l - F(1, 625), full_h + F(1, 625)
print("L", L, float(L), "H", H, float(H))
print("L == 8319783554671/11059200000000:", L == F(8319783554671, 11059200000000))
print("H == 1057253786213/1327104000000:", H == F(1057253786213, 1327104000000))
print("L > 0.752295:", L > F(752295, 10**6), " H < 0.796663:", H < F(796663, 10**6))
print("2*charged low numerator > d48:", 2*cl*d48 > d48)
c = 11*math.log(3)/(3*math.pi**2)
print("float c", c, "c+1/16", c+1/16, "c+100/243", c+100/243,
      "window", c+100/243-1/16, c+100/243+1/16)
