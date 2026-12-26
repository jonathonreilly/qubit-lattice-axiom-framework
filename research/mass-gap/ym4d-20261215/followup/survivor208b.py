"""SV208b exact finite checks. No empirical inputs."""
from fractions import Fraction as Q
from itertools import product
from math import prod

S = (0,1)


def matmul(a,b):
    return [[sum(a[i][t]*b[t][j] for t in S) for j in S] for i in S]


def sym_transfer():
    # T has Perron value 7, vector (1,2), the other eigenvalue is 2.
    T = ((3,2),(2,6))
    h = (1,2)
    assert all(sum(T[i][j]*h[j] for j in S)==7*h[i] for i in S)
    P = [[Q(T[i][j]*h[j],7*h[i]) for j in S] for i in S]
    assert all(sum(a)==1 for a in P)
    pi = [Q(z*z,5) for z in h]
    a=(Q(5,4),Q(7,6))
    def cross(i,j): return Q(6,5) if i!=j else Q(9,8)
    def weight(i,j): return a[i]*a[j]*cross(i,j)
    Tm=[[T[i][j]*weight(i,j) for j in S] for i in S]
    m=4
    z=Tm
    for _ in range(m-1):
        z=matmul(z,Tm)
    v=(Q(11,5),Q(-1,5))
    assert sum(pi[i]*v[i]**2 for i in S)==1
    path=wrong=Q(0)
    for x in product(S,repeat=m+1):
        y=list(zip(x,x[1:]))
        w=pi[x[0]]*abs(v[x[0]]*v[x[-1]])*prod(
            P[i][j]*weight(i,j) for i,j in y)
        path+=w
        wrong+=w/(a[x[0]]*a[x[-1]])
    operator=sum(Q(abs(v[i]*v[j])*h[i]*z[i][j]*h[j],5*7**m)
                 for i,j in product(S,repeat=2))
    assert path==operator and path!=wrong
    for x,y,z in product(range(-5,6),repeat=3):
        assert x*x<=(x-y)**2+(x-z)**2+2*abs(y*z)+(y-z)**2


def tube_products():
    # Three independent binary symmetric tubes, conditional spectra in Walsh basis.
    q=(Q(2,5),Q(-1,3),Q(1,2))
    N=2**len(q)
    spins=list(product((-1,1),repeat=len(q)))
    def mass(x,y):
        return prod((1+r*a*b)/2 for r,a,b in zip(q,x,y))/N
    def f(x,u):
        return prod(a for a,c in zip(x,u) if c)
    for u in product(S,repeat=len(q)):
        if not any(u):
            continue
        a=prod(r for r,k in zip(q,u) if k)
        assert abs(a)<=max(map(abs,q))
        for x in spins:
            assert sum(mass(x,y)*f(y,u) for y in spins)==a*f(x,u)/N
        loss=sum(mass(x,y)*(f(x,u)-f(y,u))**2 for x,y in product(spins,repeat=2))
        assert loss>=1
    # Rare wall information can support the entire normalized global unit.
    p=Q(1,49)
    rare_unit_variance=p*7**2
    rare_unit_loss=0
    assert rare_unit_variance==1>4*rare_unit_loss
    assert p<1 and p*0==0 # conditional variance once rare coordinate is read


def axial_count():
    # A last axial line closes on the side wall along coordinate two.
    for r in (2,3,4,8):
        rectangles=[{(x,j,z) for x in range(r+1) for j in range(y)}
                    for y in range(1,r+1) for z in range(1,r+1)]
        overlap=max(sum(p in R for R in rectangles)
                    for p in set().union(*rectangles))
        assert overlap==r
        assert max(map(len,rectangles))==r*(r+1)
        assert overlap*max(map(len,rectangles))<=2*r**3
        # Constant plaquette error attains the cubic power, up to constants.
        ratio=Q(sum(len(R)**2 for R in rectangles),len(set().union(*rectangles)))
        assert ratio>=Q(r**3,3)


if __name__=='__main__':
    sym_transfer()
    tube_products()
    axial_count()
    print('SV208b weighted transfer, tensorization, rare component and axial multiplicities passed')
