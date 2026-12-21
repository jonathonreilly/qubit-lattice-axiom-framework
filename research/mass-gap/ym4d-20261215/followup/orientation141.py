"""Two orientations. Exact finite identities, endpoint budgets and adverse tests."""
from fractions import Fraction as F
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError('enable assertions')

# Electric bits and magnetic bits use complementary pairs.
def chi(a, b):
    return (-1)**((a & b).bit_count())

def transform(W):
    return [[sum(chi(q, e)*W[b][e] for e in range(8))/8
             for q in range(8)] for b in range(8)]

def star(A, i):
    return sum(A[b][q] for b,q in product(range(8),repeat=2)
               if (b|q) & (1<<i) == 0)

def check(W):
    T=transform(W)
    for b,q in product(range(8),repeat=2):
        assert T[b][q] >= 0
        assert T[b][0] >= T[b][q]
    for i in (1,2,4):
        for b in range(8):
            for bit in (0,i):
                mass=lambda a: sum(T[a][q] for q in range(8) if q&i == bit)
                assert mass(b) <= mass(b&i)
    O=W[0][0]
    D=sum(T[b][b] for b in range(8))
    assert D == sum(chi(b,e)*W[b][e] for b,e in product(range(8),repeat=2))/8
    return O,D,T

# All 3 singletons occur twice, each pair once. The triple is absent.
assert [sum((b&(1<<i))==0 for i in range(3)) for b in range(8)]==[3,2,2,1,2,1,1,0]
j,k=F(1,7), F(99,100)
for a in [j,k]:
    W=[[F(1) if chi(e,b)==1 else a for e in range(8)] for b in range(8)]
    O,D,T=check(W)
    assert O==1 and D==1+7*(1-a)/2
    # One-length data pass with C=1, yet squaring the listed magnetic
    # powers cannot produce the neutral value one on the symmetric cube.
    for i in range(3):
        assert star(T,i)==4
        assert star([[x*x for x in row] for row in T],i)<4
    W=[[a]*8 for _ in range(8)]
    W[0][0]=8-7*a
    O,D,T=check(W)
    assert D==1 and O==8-7*a
    assert all(star(T,i)==4 for i in range(3))
    # The charged-leader limiting list is consistent at both lengths.
W=[[F(0)]*8 for _ in range(8)]
W[0][0]=F(8)
O,D,T=check(W)
assert O==8 and D==1 and all(star(T,i)==4 for i in range(3))

# Product copies include an independent neutral heat bit. Each copy at
# the second length is squared on the spectrum, not entrywise on W.
for W0 in [W, [[F(1)]*8 for _ in range(8)]]:
    O,D,T=check(W0)
    for h in [F(1,800), F(99,100), F(1,10**15)]:
        A=1+h*h
        B=C=1+h
        r=B*C/A-1
        assert r==h+(1+h)*(h-h*h)/(1+h*h)
        assert r>=h+(h-h*h)
        assert star(T,1)*((1+h)-(1+h*h)) == 4*(C-A)
        if r<=F(1,316):
            assert min(O,D)*(1+h)-1 <= 7*r/(1-8*r)
        p=B/(B+C)
        S=A/B**2
        for d in (F(1,550),F(1,316)):
            assert p*p*(1+d)*S-p*(1-p)==p*p*S*(d-r)
            if r>d:
                assert (1+d)*p>0    # repeated copy fakes a pass

# Endpoint checks in the two regimes. Every inequality is monotone
# on the interval stated in the note, except the split checked below.
r=F(1,316)
assert (1+29*r)/2 < F(55,100)
assert F(55,100)*(1-F(55,100))>4*r
assert 6/(1-20*r)<7/(1-8*r)<8
for z,cap in [(F(1,316),F(1,44)),(F(1,358),F(1,50)),(F(1,4383),F(1,625))]:
    assert 7*z/(1-8*z)<=cap
for m in [F(0),F(3,4),F(1)]:
    assert min(7*m/3,3-5*m/3)<=F(7,4)
for X,Y,Z in product(range(8),repeat=3):
    if max(Y,Z)>X:
        continue
    assert 3*(3*X+3*Y+Z)<=7*(2*X+Y)
    assert 3*(X+2*Y+Z)<=4*(2*X+Y)

# The parity level alone fails the stricter test but not the relaxed one.
def hi_exp(x,n=32):
    return sum(x**i/factorial(i) for i in range(n))+x**n/factorial(n)/(1-x/(n+1))
assert hi_exp(F(44,7)) < 550
assert sum(F(6)**i/factorial(i) for i in range(14)) > 316
for j,n in [(316,44),(4383,625)]:
    assert 8+7*n == j
    for m in (n,n*2,n**3):
        s=F(1,8+7*m)
        assert 7*s/(1-8*s)==F(1,m)
print('Two orientations: spectra, all-odd charge, counting, budgets and adverse controls passed')
