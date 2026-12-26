# Test case: free photons with the stress T' = P(-Box/v^2) T, P(0)=1, degree n.
# T' is local, conserved, symmetric and has the same Poincare charges.
# For a massless theory d rho_2 = const * m dm, so D'(v)/D(v) = min_P 2 * int_0^1 s P(s)^2 ds  (s = m^2/v^2).
from fractions import Fraction as F
def solve(A,b):
    n=len(b); M=[r[:]+[b[i]] for i,r in enumerate(A)]
    for i in range(n):
        p=next(r for r in range(i,n) if M[r][i]!=0); M[i],M[p]=M[p],M[i]
        d=M[i][i]; M[i]=[x/d for x in M[i]]
        for r in range(n):
            if r!=i and M[r][i]!=0:
                f=M[r][i]; M[r]=[x-f*y for x,y in zip(M[r],M[i])]
    return [M[i][n] for i in range(n)]
for n in range(0,9):
    # minimise a^T G a with a_0 = 1, G_ij = 1/(i+j+2); minimum = 1/(G^-1)_00
    G=[[F(1,i+j+2) for j in range(n+1)] for i in range(n+1)]
    x=solve(G,[F(int(i==0)) for i in range(n+1)])
    lam=1/x[0]; a=[c*lam for c in x]
    val=2*lam
    # growth of D' at 2v and 4v relative to D: 2*int_0^{q} s P^2 ds / q^2, q=4,16
    def D(q):
        t=F(0)
        for i in range(n+1):
            for j in range(n+1): t+=a[i]*a[j]*F(q)**(i+j+2)/(i+j+2)
        return 2*t/F(q)**2
    print(n, "D'(v)/D =",val, "closed form 4/((n+1)^2(n+2)^2):", val==F(4,(n+1)**2*(n+2)**2),
          " at 2v: %.3g  at 4v: %.3g  at v/2: %.3g  at v/8: %.3g"%tuple(float(D(q)) for q in (F(4),F(16),F(1,4),F(1,64))))
