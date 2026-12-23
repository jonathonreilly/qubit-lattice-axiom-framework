"""Exact cost checks and adverse profiles for RW, MP, RE and SV."""
from fractions import Fraction as F
from math import exp, expm1, log


def log_interval(x):
    z = (x-1)/(x+1)
    assert 0 < z < 1
    s = 2*sum(z**i/i for i in range(1, 31, 2))
    return s, s+2*z**31/(31*(1-z*z))


# Given SH's bracket, enclose the turn by comparing logarithms.
al, ah = F("0.7848701287"), F("0.7848701288")
gl, gh = F("1.31260702"), F("1.31260704")
assert log_interval(gl)[1] < al*log_interval(F(2))[0]/2
assert log_interval(gh)[0] > ah*log_interval(F(2))[1]/2
cl, ch = 2/ah, 2/al
ql, qh = (1+cl)/(2*(gh**2-1)), (1+ch)/(2*(gl**2-1))
sl, sh = 3*(1+cl)/4-qh/2, 3*(1+ch)/4-ql/2
vl, vh = (2*cl+4*ql)/gh-4*qh, (2*ch+4*qh)/gl-4*ql
ratio = gl*(4*ql+sl)/(2*ch+4*qh)
assert F("1.4341") < sl < sh < F("1.4342")
assert F("1.5448") < vl < vh < F("1.5449")
assert F("1.5481") < cl-1 < ch-1 < F("1.5482")
assert (cl-1-vh)/3 > F("0.001")
assert 3*gh/4 < F("0.98446") < F("0.99025") < ratio
print("certified lower endpoints for ratio and entropy split",
      int(10**7*ratio)/10**7, int(10**7*(cl-1-vh)/3)/10**7)

# Two diagonal blocks. Exact leading exponents, then finite counts.
x, y = F(3, 2), F(2)
assert sh < x < vl and x < cl-1 < ch-1 < y
for c in (cl, ch):
    v, u = (1+c-x)/2, c-y
    assert x+v < y+u == c and x+2*v == 1+c > y+2*u
    assert c-1-(4*c-(x+4*v))/3 == (c-1-x)/3
c0 = float(cl)
size = 200
a, b = int(exp(size*float(x))), int(exp(size*float(y)))
v, u = exp(size*(1+c0-float(x))/2), exp(size*(c0-float(y)))
assert a*v/(a*v+b*u) < .009
assert (b/a)*(u/v)**2 < 1e-35
print("first-block trace fraction, second-block squared ratio",
      a*v/(a*v+b*u), (b/a)*(u/v)**2)

# Power counts independently keeping the raw singular mass in each tile.
first, fourth = F(1,3), F(2,3)
rank_cost = first/4
low_mass = first/2+fourth/2+F(1,2)+rank_cost
high_mass = (first/2+fourth/2+rank_cost)*F(4,5)+F(1,5)
assert (rank_cost/(2-low_mass), (F(1,2)-rank_cost)*F(4,5)/(2-high_mass)) == (
    F(1,11), F(1,4))
assert F(1,2)-rank_cost == F(5,12)
assert 40*F(1,10)-2 > 1
print("lower and upper exponential tail slopes", F(1,11), F(1,4))

# SV. Test the full shifted continuous part and the atom positions together.
# A pure exponential on log time is an eigenfunction. Compare direct
# integration of SH's size kernel with the mixture's Laplace transform.
a0, aspect = float((al+ah)/2), .45818586
p, C = 1-a0, 2/(1+aspect)
d = C*aspect
shifts = [(-log(d), (6*C-d)*d**(-p)/(12*C), 2*d**a0/(12*C*a0))]
for j in range(1, 101):
    f = C*2**(-j)
    shifts.append((-log(f), f**a0/(12*C), 2*f**a0/(12*C*a0)))
# The midpoint pair does not have mass exactly one.
mass = sum(h+k for _, h, k in shifts)
assert abs(mass-1) < 1e-9
print("midpoint mass error", mass-1)
mean = sum(t*(h+k)+k/a0 for t, h, k in shifts)
assert mean > 0
for s in [.01, p, .75, 2.]:
    laplace = sum(exp(-s*t)*(h+k*a0/(a0+s)) for t, h, k in shifts)
    b0 = a0+s
    direct = ((6*C-d)*d**(b0-1)+2*d**b0/b0
              +(1+2/b0)*C**b0/expm1(log(2)*b0))/(12*C)
    assert abs(laplace-direct) < 1e-12
    average = sum((-expm1(-s*t)*(h+k)+k*exp(-s*t)*s/(a0+s))/(s*mean)
                  for t, h, k in shifts)
    assert abs(mean*s*average-(mass-laplace)) < 1e-12
print("mean log lag and massless normalized dyadic ratio", mean, 2**(p-3))
