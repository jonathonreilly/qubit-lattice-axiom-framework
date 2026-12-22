"""G2. The joint code of row 2551, section 5.1, inside experiment E (guide, 60 digits; the limits are proved by hand).
N = P^2 spins, flip rate eps = P^-4, the mark multiplies one step by U_a(y,Fy')/U_a(y,y') with F the flip of all spins.
Then K_X(s) = 1 at every separation (F commutes with the transfer, F^2 = 1), so rho = 1 and A_m = 1,
while S(T) = s_1^N with s_1 from (S16), T = physical distance of the near cut.
Fixed before the run: the code would refute (10) as stated in 5.4 only if a bounded F with K_{X-F}(u) <= eps0^2 exists with sup|F|
bounded in P. (6) forces sup|F| >= (1-eps0)/sqrt(S). Direction: that lower bound must DIVERGE in P if (6) and the premise explain the code."""
from mpmath import mp, mpf, exp, sqrt, log
mp.dps=60
print('   P   T    S(T)            forced sup|F| for eps0=1/2')
for P in (10,20,40,80,160):
    N=P*P; eps=mpf(P)**-4
    for T in (1,3):
        l=mpf(P)/2; a=exp(-2*eps*(l-T)); b=exp(-2*eps*(l+T))
        s1=1-4*b*(a-b)/((1-b*b)*(1+a*b))
        S=s1**N
        print('%4d  %d  %s   %s'%(P,T,mp.nstr(S,8),mp.nstr(mpf(1)/2/sqrt(S),8)))
