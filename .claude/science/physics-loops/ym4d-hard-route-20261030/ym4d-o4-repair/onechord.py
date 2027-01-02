"""Exact (fractions).  The uniform one-link density floor of row 2145, e^{-6b}/M(6b), is below
1/(81 e) at b = 7/10 already for ONE chord:  81 e^{1-6b} < M(6b)  with b = 7/10, i.e. 81 < e^{16/5} M(21/5)."""
from fractions import Fraction as F
from math import factorial as f
t = F(21, 5); a = t*t/4
M_low = sum(a**j / (f(j)*f(j+1)) for j in range(4))          # positive series, lower bound
E_low = sum(F(16, 5)**k / f(k) for k in range(8))            # positive series, lower bound on e^{16/5}
assert M_low * E_low > 81
print("M(21/5) >", float(M_low), " e^{16/5} >", float(E_low), " product", float(M_low*E_low), "> 81")
# normalisation checks: m2 = 1/4, m10 = 21/512, series coefficients
m = F(1); ms = [m]
for j in range(1, 6): m *= F(2*j-1, 2*j+2); ms.append(m)
assert ms[1] == F(1, 4) and ms[5] == F(21, 512)
assert all(ms[j]/f(2*j) == F(1, 4**j*f(j)*f(j+1)) for j in range(6))
print("moment checks 1/4, 21/512 and series coefficients: ok")
