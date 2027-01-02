"""Items 6-9: exact-fraction evaluation of the walk prices, the rational certificate at
|beta| = 789687/10^6, the optimum bracket, and the 4/5 exponential moment.
All arithmetic in fractions.Fraction; floats only for display."""
from fractions import Fraction as Fr

rho = Fr(2, 3) * Fr(77, 75)
assert rho == Fr(154, 225)
kappa = 2 + Fr(7, 10) * (1 + rho)
print('rho', rho, 'kappa', kappa, kappa == Fr(7153, 2250))
# y/r <= 1 + beta^2/24 at beta=4/5
print('1+(4/5)^2/24 =', 1 + Fr(16, 25) / 24)
alpha = 1 - 3 * (1 - rho) / 625

def R(i):
    if i == 2: return Fr(4)
    if i == 3: return Fr(170)
    if i == 4: return Fr(1428)
    if i == 5: return Fr(51971)
    return 4 + Fr(25 ** i + 1, 1296) + 2 * 5 ** i + Fr(2, 125) * (19 ** i + 5 ** i)

def Rt(i):
    return Fr(168) if i == 3 else R(i)

tw = Fr(4, 25) ** 26
def W(n):
    return 240 * Fr(8) ** n * tw if n >= 26 else Fr(0)

def Dref(l):
    return 6 * Fr(5) ** l + 16 * sum((l - i) * Fr(5) ** (l - i - 1) * R(i) for i in range(2, l))

def Dwind(l):
    return 1200 * Fr(8) ** (2 * l) * tw

D8 = 6585990
l = 29

def prices(x, verbose=False):
    w = 25 * x * x
    t3 = alpha * w ** 3
    assert t3 < 1
    T = (1 + w + w * w) / (1 - t3)
    ET = (2 * w + 4 * w * w + 6 * t3 * T) / (1 - t3)
    fin_ref = sum(2 * Rt(i) * x ** (2 * i) for i in range(2, l))
    fin_w = sum(2 * W(2 * i) * x ** (2 * i) for i in range(2, l))
    tail_ref = 2 * Dref(l) * x ** (2 * l) * T
    tail_w = 2 * Dwind(l) * x ** (2 * l) * T
    S = fin_ref + fin_w + tail_ref + tail_w
    ES = sum(2 * (Rt(i) + W(2 * i)) * 2 * i * x ** (2 * i) for i in range(2, l)) + \
        2 * (Dref(l) + Dwind(l)) * x ** (2 * l) * (2 * l * T + ET)
    Zt = [48 * x ** 6, 8 * x ** 8, 720 * x ** 10, 10228 * x ** 12, 220000 * x ** 14, 2 * D8 * x ** 16 * T]
    Z = sum(Zt)
    EZ = 6 * Zt[0] + 8 * Zt[1] + 10 * Zt[2] + 12 * Zt[3] + 14 * Zt[4] + 2 * D8 * x ** 16 * (16 * T + ET)
    Ht = [4 * x ** 4, 712 * x ** 8, 2 * R(5) / 5 * x ** 10, R(6) / 3 * x ** 12, 3219896 * x ** 14, 4 * D8 * x ** 16 * T]
    H = sum(Ht)
    EH = 4 * Ht[0] + 8 * Ht[1] + 10 * Ht[2] + 12 * Ht[3] + 14 * Ht[4] + 4 * D8 * x ** 16 * (16 * T + ET)
    U = S - 48 * x ** 6
    EU = ES - 6 * 48 * x ** 6
    assert 2 * U < 1
    P = Z + U * H / (1 - 2 * U)
    EP = EZ + EU * H / (1 - 2 * U) ** 2 + U * EH / (1 - 2 * U)
    d = dict(T=T, S=S, Z=Z, H=H, U=U, P=P, EP=EP, EZ=EZ, pieces_S=[fin_ref, fin_w, tail_ref, tail_w],
             Zt=Zt, Ht=Ht, t3=t3, w=w)
    return d

def exp_lower(y, deg):  # odd degree truncation of e^{-y} is a lower bound for 0<y<1
    from math import factorial
    return sum(Fr((-1) ** k) * y ** k / factorial(k) for k in range(deg + 1))

def A(n, t, terms):
    from math import factorial
    s = Fr(0); term = Fr(1)  # j=0 term n!/(0! n!) = 1
    for j in range(terms):
        s += term
        term = term * t / ((j + 1) * (n + j + 1))
    return s, term  # partial sum, next term

def r_bounds(beta, terms=40):
    t = beta * beta / 4
    A1, n1 = A(1, t, terms); A2, n2 = A(2, t, terms)
    # tail after `terms` terms: next * 1/(1-q), q = t/((terms+1)(n+terms+1)) bounds later ratios
    q1 = t / ((terms + 1) * (1 + terms + 1)); q2 = t / ((terms + 1) * (2 + terms + 1))
    A1u = A1 + n1 / (1 - q1); A2u = A2 + n2 / (1 - q2)
    lo = beta / 4 * A2 / A1u
    hi = beta / 4 * A2u / A1
    return lo, hi

def ceil9(v, unit=10 ** 9):
    n = v * unit
    return -((-n.numerator) // n.denominator)

# ---- item 8: rational certificate
x = Fr(39363, 200000)
P0 = Fr(699885, 10 ** 8)
d = prices(x)
b = x ** 14
print('\n== certificate at x=39363/200000 ==')
print('T =', float(d['T']), ' T<31.183:', d['T'] < Fr(31183, 1000), ' alpha w^3 =', float(d['t3']))
print('S pieces (ceil 1e-9):', [ceil9(p) for p in d['pieces_S']], ' note: 87573488,180,19178804,41289')
print('Z pieces (ceil 1e-9):', [ceil9(p) for p in d['Zt']], ' note: 2789912,18012,62794,34554,28790,2082031')
print('H pieces (ceil 1e-9):', [ceil9(p) for p in d['Ht']], ' note: 6001956,1603045,1813022,1095266,421364,4164061')
print('48x^6 > 2789911e-9:', 48 * x ** 6 > Fr(2789911, 10 ** 9))
print('U =', float(d['U']), ' U < 2080077/2e7:', d['U'] < Fr(2080077, 20000000), ' 2U<1:', 2 * d['U'] < 1)
print('P =', float(d['P']), ' P < 6998846e-9:', d['P'] < Fr(6998846, 10 ** 9))
print('b = x^14 =', float(b), ' P + b < P0:', d['P'] + b < P0, ' margin P0-P-b =', float(P0 - d['P'] - b))
lowx = x * exp_lower(kappa * P0, 5)
print('x*e^{-kappa c} >= (deg5)', float(lowx), ' > 192484e-6:', lowx > Fr(192484, 10 ** 6))
beta1 = Fr(789687, 10 ** 6)
lo, hi = r_bounds(beta1)
print('r(0.789687) in', float(lo), float(hi), ' hi < 192483987e-9:', hi < Fr(192483987, 10 ** 9), ' hi < x e^{-kappa c}:', hi < lowx,
      ' margin', float(lowx - hi))
# the note's tail recipe: through order five, tail by sixth term /(1-(beta^2/4)/[7(n+7)])
lo5, hi5 = r_bounds(beta1, terms=6)
print('r(0.789687) via 6 terms + tail:', float(hi5), ' < 192483987e-9:', hi5 < Fr(192483987, 10 ** 9))

# ---- optimum bracket
print('\n== optimum bracket ==')
xa = Fr(1968154555, 10 ** 10); xb = Fr(1968154556, 10 ** 10)
da, db = prices(xa), prices(xb)
ka, kb = kappa * da['EP'], kappa * db['EP']
print('kappa x P\' at xa:', float(ka), ' in (999999977,999999980)e-9:', Fr(999999977, 10**9) < ka < Fr(999999980, 10**9))
print('kappa x P\' at xb:', float(kb), ' in (1000000042,1000000045)e-9:', Fr(1000000042, 10**9) < kb < Fr(1000000045, 10**9))
# max of x e^{-kappa P(x)} over x lies at x* in (xa, xb); enclosure
up = xb * (1 - kappa * da['P'] + (kappa * da['P']) ** 2 / 2 - (kappa * da['P']) ** 3 / 6 + (kappa * da['P']) ** 4 / 24
            - (kappa * da['P']) ** 5 / 120 + (kappa * da['P']) ** 6 / 720)
lowv = xa * exp_lower(kappa * db['P'], 5)
print('optimal fugacity in', float(lowv), float(up), ' within (192484206,192484207)e-9:',
      Fr(192484206, 10**9) < lowv and up < Fr(192484207, 10**9))
lo2, hi2 = r_bounds(Fr(789688, 10 ** 6))
print('r(0.789688) >=', float(lo2), ' > 192484218e-9:', lo2 > Fr(192484218, 10 ** 9), ' > max fugacity upper:', lo2 > up)
print('r(0.789687) <=', float(hi), ' < min fugacity lower:', hi < lowv)
# also check the ordering: kappa*EP increasing and that pole 2U=1 not reached before xb
# ---- item 9: 4/5 exponential moment
print('\n== 4/5 moment ==')
x9 = Fr(1977, 10000); P09 = Fr(9, 1000); c9 = Fr(1, 2000)
d9 = prices(x9)
for k, note in (('S', 12802007), ('Z', 608989), ('H', 1741779), ('U', 12515404), ('P', 899763)):
    print(' %s = %.10f ceil(1e-8)=%d note %d ok=%s' % (k, float(d9[k]), ceil9(d9[k], 10 ** 8), note, d9[k] <= Fr(note, 10 ** 8)))
print(' P < P0:', d9['P'] < P09, ' alpha w^3 =', float(d9['t3']), ' 2U =', float(2 * d9['U']))
L9 = Fr(17, 10) * c9 + (1 + 7 * rho / 10) * P09
print(' L =', L9, L9 == Fr(7081, 500000), ' x(1-L) =', x9 * (1 - L9), x9 * (1 - L9) == Fr(974500863, 5000000000))
lo45, hi45 = r_bounds(Fr(4, 5))
print(' r(4/5) in', float(lo45), float(hi45), ' hi < 194872e-6:', hi45 < Fr(194872, 10 ** 6), ' hi < x(1-L):', hi45 < x9 * (1 - L9))
print(' r(4/5) >= 15/77:', lo45 >= Fr(15, 77))
# ---- K3 section at 4/5 (lower priority)
print('\n== zero-mark obstruction ==')
for xx in (Fr(1976, 10000), Fr(1977, 10000)):
    dd = prices(xx)
    print(' x=%s kappa*EZ=%.6f Z=%.8f' % (xx, float(kappa * dd['EZ']), float(dd['Z'])))
dd = prices(Fr(1976, 10000))
print(' kappa EZ(0.1976)<0.954:', kappa * dd['EZ'] < Fr(954, 1000), ' Z(0.1976)>0.00593:', dd['Z'] > Fr(593, 100000))
print(' kappa EZ(0.1977)>1.032:', kappa * prices(Fr(1977, 10000))['EZ'] > Fr(1032, 1000))
print(' 0.1977/(1+kappa*0.00593) < 15/77:', Fr(1977, 10000) / (1 + kappa * Fr(593, 100000)) < Fr(15, 77))
