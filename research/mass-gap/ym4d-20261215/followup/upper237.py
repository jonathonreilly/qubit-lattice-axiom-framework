"""Finite controls for thermal signed pairs. No Wilson extrapolation."""
from fractions import Fraction as F
from itertools import product
from math import log2, floor


def two_state(p, r):
    # T^(2b) = r I + (1-r)|sqrt(pi)><sqrt(pi)| on counting measure.
    a = (1-r)*p+r
    c = (1-r)*(1-p)+r
    off_sq = (1-r)**2*p*(1-p)
    v = (a/(1+r), c/(1+r))
    assert sum(v)==1 and a*c-off_sq==r
    detK = 1-off_sq/(a*c)
    # W is supported on 01,10. Its signed eigenvalue is twice its 01
    # diagonal times the mass of 01. The best positive cut picks one.
    eig = detK*v[0]*v[1]
    assert eig*(1+r)**2==r
    assert v[0] >= r/(1+r)
    for d in (1,2,4):
        mass = (v[0]*v[1])**d
        shell_cut = mass*(detK/2)**d * 2**(d-1)
        assert 2*shell_cut==eig**d
        assert shell_cut != eig**d
    return eig


def test_products():
    # Direct versus crossed likelihood, resolved into three categories
    # for each coordinate. Sum over all orderings by dynamic programming.
    r = F(1,2)
    one = {}
    for x,u,y,v in product((-1,1),repeat=4):
        direct=(1+r*x*y)*(1+r*u*v)/16
        crossed=(1+r*x*v)*(1+r*u*y)/16
        j=(x-u)*(y-v)//4
        a,b=one.get(j,(0,0))
        one[j]=(a+direct,b+crossed)
    assert sum(a for a,b in one.values()) == sum(b for a,b in one.values()) == 1
    assert sum(4*k*a for k,(a,b) in one.items()) == 2*r
    law = {0:(F(1),F(1))}
    for _ in range(64):
        fresh = {}
        for j,(a,b) in law.items():
            for k,(u,v) in one.items():
                c,d=fresh.get(j+k,(0,0))
                fresh[j+k]=(c+a*u,d+b*v)
        law = fresh
    tv = sum(abs(a-b) for a,b in law.values())/2
    assert tv > F(99,100) > r
    return float(tv)


def test_shell():
    # Exact rank-one contraction with nonuniform law, positive part >= half.
    p = [F(1,10),F(1,5),F(7,10)]
    f = [F(3),F(-1,2),F(-1,4)]
    u = sum(a*b*b for a,b in zip(p,f))
    rho = u/max(x*x for x in f)
    for d in (1,2,3,4,6):
        masses={}
        for index in product(range(len(f)),repeat=d):
            z=q=F(1)
            for i in index:
                z*=f[i]
                q*=p[i]
            if z>0 and 4*z*z>=u**d:
                j=floor(0.5*log2(z*z/u**d))
                assert F(4)**j <= z*z/u**d < F(4)**(j+1)
                a,b=masses.get(j,(0,0))
                masses[j] = (a+q*z,b+q)
        J=2+floor(-0.5*d*log2(rho))
        assert F(4)**(J-2) <= rho**(-d) < F(4)**(J-1)
        assert max(a*a/(b*u**d) for a,b in masses.values()) >= F(1,16*J)


def test_indefinite():
    # Two unlike blocks joined with kernel value one. Each block
    # splits evenly into two signs, swapped by the orientation map.
    # On block constants A=[[0,q],[p,0]], with eigenvalues +/−sqrt(pq).
    p = F(1,1025)
    q = 1-p
    rho_sq = p*q
    mass = {(i,s): w/2 for i,w in enumerate((p,q)) for s in (-1,1)}
    pairs = list(product(mass, repeat=2))

    def select(x):
        # Positive sign and product of top scores in [32,128)
        # for representatives (32,1) of the Perron eigenfunction.
        score = (32,1)
        return 32 <= score[x[0][0]]*score[x[1][0]]*x[0][1]*x[1][1] < 128

    w = {x:mass[x[0]]*mass[x[1]] for x in pairs if select(x)}
    cut = sum(wx*wy for x,wx in w.items() for y,wy in w.items()
              if all(x[i][0] != y[i][0] for i in (0,1))) / sum(w.values())
    assert cut == rho_sq/2
    # At width one only the first block is selected by this shell,
    # giving no lower by projection onto the top eigenvector.
    assert all(i[0]==0 for i in mass if (32,1)[i[0]]*i[1] >= 32)


def test_stationary():
    p = F(1,7)
    pi = (p,1-p)
    r = F(2,3)
    for ell in (1,2,5):
        j = [[pi[i]*(r**ell*(i==k)+(1-r**ell)*pi[k])
              for k in (0,1)] for i in (0,1)]
        tv = sum(abs(j[y][z]*j[h][k]-j[y][k]*j[h][z])
                 for y,h,z,k in product(range(2),repeat=4))/2
        assert tv == 2*p*(1-p)*r**ell <= r**ell
        assert sum(map(sum,j))==1


if __name__ == '__main__':
    for r in (F(1,64),F(1023,1024),F(1)):
        assert two_state(F(1,2),r)==two_state(F(1,10**90),r)
    test_shell()
    test_indefinite()
    test_stationary()
    print("signed pair, tiny vacuum, static limit, dyadic shell checks passed")
    print("gapped product unsigned TV",test_products())
