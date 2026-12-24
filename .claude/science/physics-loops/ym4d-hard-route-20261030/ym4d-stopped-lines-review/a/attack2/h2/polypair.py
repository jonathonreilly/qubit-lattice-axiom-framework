# Same test case, now for the pair y(t) at ONE separation (free photons, stress P(-Box)T, P(0)=1, degree n).
# Curl two-point function of a massless theory: y(t)^2 ~ t^10 int dw e^{-2tw} int_0^w m^3 (w^2-m^2)^{5/2} P(m^2)^2 dm.
# (transverse T_0j part of the spin-two projector = |k|^2 m^2/2, two more powers of |k|^2/.. from the curl, d rho_2 = m dm)
# Moments: G_ij = Gamma(10+2N)/(2t)^{10+2N} * B(2+N,7/2)/2, N=i+j.  Minimum over P = 1/(G^-1)_00, exact fractions, 2t=1.
from fractions import Fraction as F
from math import factorial
def mom(N):
    r=F(factorial(9+2*N),factorial(9))*F(factorial(N+1))
    for k in range(N): r/=F(11,2)+k
    return r            # normalised: mom(0)=1
def minratio(n):
    A=[[mom(i+j) for j in range(n+1)] for i in range(n+1)]
    # Cholesky-type: 1/(A^-1)_00 = det A / det A[1:,1:]
    def det(M):
        M=[r[:] for r in M]; d=F(1); m=len(M)
        for i in range(m):
            d*=M[i][i]
            for r in range(i+1,m):
                f=M[r][i]/M[i][i]
                for c in range(i,m): M[r][c]-=f*M[i][c]
        return d
    return det(A)/det([r[1:] for r in A[1:]]) if n>0 else F(1)
for n in (0,1,2,3,4,6,8,12,16,24,32):
    q=float(minratio(n)); print("degree %2d: y'(t)^2/y(t)^2 = %.4f   y'/y = %.4f"%(n,q,q**0.5))
