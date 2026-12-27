"""Exact finite controls for LI220x. Python 3 standard library only."""
from fractions import Fraction as Q
from itertools import product

def run():
    # Positive reversible transition with a large ordinary cell and two rare cells.
    p = [Q(3,8),Q(3,8),Q(1,8),Q(1,8)]
    a = [0,0,1,2]
    r = Q(7,8)
    d = range(4)
    mass = [sum(p[i] for i in d if a[i]==k) for k in range(3)]
    ell = [[1-r + r*(a[i]==a[j])/mass[a[i]] for j in d] for i in d]
    law = [[p[i]*p[j]*ell[i][j] for j in d] for i in d]
    assert all(sum(law[i])==p[i] for i in d)
    tr = sum(p[i]*p[j]*ell[i][j]**2 for i,j in product(d,repeat=2))
    assert tr == 1+2*r*r
    cells = range(3)
    q = [[sum(law[i][j] for i,j in product(d,repeat=2)
              if (a[i],a[j])==(k,l)) for l in cells] for k in cells]
    # Likelihood constant on each rectangle, hence I_kl = 0 and (4) is exact.
    assert sum(q[k][l]**2/(mass[k]*mass[l])
               for k,l in product(cells,repeat=2))==tr
    for i,j in product(d,repeat=2):
        k,l=a[i],a[j]
        assert law[i][j]/q[k][l] == p[i]*p[j]/(mass[k]*mass[l])
    tensor = sum((q[i][j]*q[k][l])**2 /
                 (mass[i]*mass[j]*mass[k]*mass[l])
                 for i,j,k,l in product(cells,repeat=4))
    assert tensor == tr**2 and tensor > tr
    # Pair deletion is not a positive operator, while masking both ends is.
    for n in (2,4,8,16):
        f = [(-1)**i for i in range(n)]
        rho = Q(1,n)
        joint = [[(1-rho)/n**2+rho*(i==j)/n for j in range(n)]
                 for i in range(n)]
        def pairing(a, diagonal=True):
            return sum(joint[i][j]*a[i]*a[j]
                       for i,j in product(range(n),repeat=2)
                       if diagonal or i!=j)
        assert pairing(f)==rho
        assert pairing(f,False)<0
        for k in range(n):
            g=[(i!=k)*f[i] for i in range(n)]
            assert pairing(g)>=rho*Q(n-1,n)
    print("LI220x conditional heat decomposition and masking tests passed.")

if __name__ == "__main__":
    run()
