"""MC319 finite controls. Exact two-state marked path enumeration."""
from fractions import Fraction as F
from itertools import product
from labels319 import mat, mul, trace, root

I=range(2)


def trial(rho):
    v=(F(3,5),F(4,5))
    def R(k):
        return mat(2,lambda i,j: rho**k*F(i==j)+(1-rho**k)*v[i]*v[j])
    Q,A,H,S=R(2),R(4),R(2),R(6)
    # Take one pin of each type with exact summation weights.
    B=[mat(2,lambda i,j:Q[i][a]*Q[a][j]) for a in I]
    Fmark=mat(2,lambda i,j:H[i][j]*(1 if i==0 else -1))
    D=mul(Q,mul(Fmark,Q))
    Z=trace(R(12))
    total=0
    wrong=False
    for i,j in product(I,repeat=2):
        mass=mark=0
        for x,y,z,w in product(I,repeat=4):
            p=A[x][y]*H[y][z]*A[z][w]*H[w][x]/Z
            coins=(B[i][x][y]/A[x][y])*(B[j][z][w]/A[z][w])
            mass+=p*coins
            mark+=p*coins*(1 if y==0 else -1)
        total+=mass
        assert Z*mass==S[i][j]**2
        assert Z*mark/S[i][j]==D[i][j]
        wrong |= Z*mark!=D[i][j]  # drop the second connector divisor
    assert total==1 and wrong
    assert sum(v[i]*D[i][j]*v[j] for i,j in product(I,repeat=2))==v[0]**2-v[1]**2
    for k in (1,3,8):
        assert mul(Q,mul(R(6*k),Q))==R(4+6*k)
    for t,u in ((2,3),(5,7),(10,16)):
        assert mul(R(t),R(u))==R(t+u)


if __name__=="__main__":
    for value in (F(0),F(3,5),F(99999,100000)):
        trial(value)
    print("marked frequencies, normalization defect, lagged Grams and hidden rates passed")
