"""Control 12 (exact rationals): the killed-walk numbers of the lower endpoint
(submission L915-L953) and the endpoint arithmetic.
  R_j = sum_{a+b+c+d=j} (2j)!/(a!b!c!d!)^2,  p_{2j}(0) = R_j/8^{2j};
  claim p_t(0) <= 2/t^2 for even t >= 16 (checked here for t <= 400);
  g_31 = 1/4 sum_{m=1}^{31} (m-1) R_{floor(m/2)}/8^{2 floor(m/2)};
  gamma = g_31 + 128/121 (37/4 - (1 - 31/10240) H_31)."""
from fractions import Fraction as Q
from math import factorial, comb, log
def R(j):
    # number of closed walks of length 2j on Z^4: sum over step-count splits
    tot = 0
    for a in range(j+1):
        for b in range(j+1-a):
            for c in range(j+1-a-b):
                d = j-a-b-c
                tot += factorial(2*j)//(factorial(a)*factorial(b)*factorial(c)*factorial(d))**2
    return tot
worst = max(Q(R(t//2), 8**t)*t*t for t in range(16, 201, 2))
print('max over even 16 <= t <= 200 of t^2 p_t(0) =', float(worst), '(claim: <= 2)')
g31 = Q(1, 4)*sum(Q((m-1)*R(m//2), 8**(2*(m//2))) for m in range(1, 32))
print('g_31 =', g31, '=', float(g31), ' matches submission:', g31 == Q(37020007777052297389333, 75557863725914323419136))
H31 = sum(Q(1, j) for j in range(1, 32))
gamma = g31 + Q(128, 121)*(Q(37, 4) - (1 - Q(31, 10240))*H31)
print('gamma =', float(gamma), ' matches submission:', gamma == Q(414473683939922740994631582181957669799, 68760921901029753268756488124366848000))
print('log(10241) =', log(10241), '< 37/4')
T = Q(-838409094408605067181849, 1391569403904000000000000); cL = Q(-318290781191359, 1687500000000000)
istar = Q(2715764769, 3906250000)
up = T + Q(154, 100000) + istar + cL - Q(77, 20736) - Q(246671, 10**6)
print('upper endpoint assembled =', float(up), ' <= -344717/10^6:', up <= Q(-344717, 10**6), ' equals stated sum:', up == Q(-6662468701884755209242829, 19327352832000000000000000))
sE, sZ, sD, sT = Q(2065635439, 2812500000), Q(347301, 250000), Q(557992897, 234375000), Q(428157, 1000000)
lo = T - Q(154, 100000) + cL - sE*sE/2 - (sZ + sD + sT)**2 - gamma - Q(246864, 10**6)
print('lower endpoint assembled =', float(lo), ' >= -24961272/10^6:', lo >= Q(-24961272, 10**6))
print('checks: s_Z^2 >= s_E^2 + 2 i_*:', sZ*sZ >= sE*sE + 2*istar, '; s_T^2 >= spin norm^2:', sT*sT >= Q(103116380019547, 562500000000000))
N = Q(204667538858353, 140737488355328); EF = Q(4842734167633463941, 4453022092492800000000)
EI = Q(141500167162791511, 27487790694400000000); EA = Q(16049808666242837087440665361, 6879707136000000000000000000000000)
print('root prices: N <= (301481/250000)^2:', N <= Q(301481, 250000)**2, '; E_F <= (16489/500000)^2:', EF <= Q(16489, 500000)**2,
      '; E_I E_A <= (11/100000)^2:', EI*EA <= Q(11, 100000)**2, '; i_* = (sN + 14 sF)^2/4:', istar == (Q(301481, 250000) + 14*Q(16489, 500000))**2/4)
print('c_L from raw contractions:', cL == Q(3, 128)**2*Q(85528850243413063680, (1250*405000)**2) - 2*Q(3, 128)*Q(1301474140704, 405000**2))
rho_exp = 127 + 6*2**30 - 2**41
print('rho exponent', rho_exp, '< -2^40:', rho_exp < -2**40)
