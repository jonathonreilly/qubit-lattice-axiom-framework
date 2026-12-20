"""SL113. Rational checks of the recurring row, endpoints and grids."""
from fractions import Fraction as Q
from itertools import product


def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]


def power(a, n):
    z=[[int(i==j) for j in range(2)] for i in range(2)]
    for _ in range(n):
        z=matmul(z,a)
    return z


def tr(a):
    return a[0][0]+a[1][1]


R=[[Q(4,5),Q(1,5)],[Q(1,5),Q(4,5)]]
F=[[1,2],[-1,3]]
r,L=3,8
Z=tr(power(R,r*L))
gap=power(R,L//4)
half=power(R,L//8)
step=power(R,L)
A=power(R,L//4)
worst=Q(0)
for I in product(range(2), repeat=r):
    for J in product(range(2), repeat=r):
        v=[[F[i][x]*F[j][x] for x in range(2)] for i,j in zip(I,J)]
        # Sum directly over the shared row at the centers of all cells.
        raw=0
        for seq in product(range(2),repeat=r):
            term=1
            for h,x in enumerate(seq):
                term*=v[h][x]*step[x][seq[(h+1)%r]]
            raw+=term
        M=power(R,0)
        for h,pair in enumerate(v):
            K=matmul(matmul(A,[[pair[0],0],[0,pair[1]]]),A)
            M=matmul(M,matmul(half,matmul(K,half)))
            if h+1<r:
                M=matmul(M,gap)
        assert tr(matmul(M,gap))==raw
        worst=max(worst,abs(raw-tr(M))/Z)
assert worst>0
print('Shared row: all 64 Gram entries exact. Largest omission error',worst)
for k in range(4,40):
    for b,j in product(range(1,12),repeat=2):
        x=Q(min(b,j),max(b,j))
        coeff=sum(c*x**(k-3+i) for i,c in enumerate([1,-4,6,-4,1]))
        assert coeff==x**(k-3)*(1-x)**4
        assert coeff<=Q(4,k+1)**4
print('Fourth differences: endpoint identity and decay checked.')
w=Q(37,44)
assert w==Q(25+12,4*11)
assert 1-Q(59,99)==Q(40,99)
for a,g,w in [(Q(1,16),Q(1,16),w),(Q(1,10),Q(1,4),Q(59,99)),
              (Q(1,8),Q(3,4),Q(0))]:
    k=(g+1-a-w)/2
    eps=(1-k-a)/2
    assert 1-k-a>w and k>g
    assert 3-k-3*(a+eps)>0
    print('a, gamma, w:',a,g,w,'grid exponents:',3-k-3*(a+eps),3-k)
# A large bounded gamma can make a crude absolute-error argument fail.
assert 1-k-a<k
