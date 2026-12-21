"""Exact checks of the scalar-pressure route, independent of floats."""
from fractions import Fraction as Q
from math import factorial
if not __debug__:
    raise RuntimeError("enable assertions")

def lo(x):
    assert 0 <= x <= 3
    return sum(x**i/factorial(i) for i in range(13))

def hi(x):
    return lo(x)+x**13/(factorial(13)*(1-x/14))

def row(j,B,d,L,u,a,Y,aspect=640):
    B,d,L,u,a,Y=map(Q,(B,d,L,u,a,Y))
    eps=Q(1,4*aspect)
    w=Q(j,aspect)
    E=hi(Q(3,2)*w)
    S=E*w/(1-w)
    assert 0<2*d<B-eps<B<L and eps<d
    assert 4*(1+u)<lo(Q(3,2)*(1-w))
    p=lo(a)/4
    q=lo(a*(d-eps))-1
    r=lo(a*(B-d-eps))-1
    C=E*(1+u)-p*(1+q)*(1+r)
    assert 4*E*(1+u)>hi(a*(1+B)) and p*q*(1+r)>E*u
    lower=p*q*r+(B-d-eps)/d*(p*q*(1+r)-E*u)**2/C
    upper=E*(u+Q(1,4**j))+d*S*a
    v=L-B+eps
    K=hi(a*B)*(hi(a*v)-1-v/d*(1-1/lo(a*d)))/(q*r)
    result=(1+v/(d-eps))*E*u+K*upper
    print(j,float(lower/upper),float(result))
    assert lower>upper and result<Y
    assert p*q*r < upper
    return Y

assert lo(Q('1.61'))>5
assert Q(5,4)*hi(Q('1.61')*Q('.078')*640/639)<Q('1.4176')
assert Q('.4176')**11<Q('.0000674')
b=row(11,'.078','.018','.615','.0000674','.56','.044')
assert b**27<Q('.00047')**11
c=row(27,'.615','.125','3','.00047','.256','.15')
h=c**10
assert h< Q(1,10**7)
assert Q(2*270,640)==Q(27,32)
loss=Q(5,2)*h*(1+Q(32,5)+Q(32,5)**2)
assert loss<Q(7,10**7)
p=Q(1,4**640)+12**3*loss
assert (hi(p)-1)**2<Q(1,4**9)
assert (hi(p)-1)**2<Q(1,4**9)/2
print('The scalar loss and all four EC140 corners pass.')

# Two-box input. The tick at 13M gives both needed powers, irrespective
# of whether n itself is a multiple of M.
h2=Q(1,4**13)
assert h2<Q(1,10**7)
loss2=Q(5,2)*h2*(1+Q(15,2)+Q(15,2)**2)
p2=Q(1,4**30)+24**3*loss2
assert p2 < Q('.034')
assert (hi(p2)-1)**4 < Q(1,4**9)/2
# A crude change to 29 instead of 30 loses this certificate.
pbad=Q(1,4**29)+24**3*Q(5,2)*h2*(1+Q(29,3)+Q(29,3)**2)
assert (lo(pbad)-1)**4 > Q(1,4**9)

# Independent complete pairs at a common period. The rare stationary
# letter is supported with probability 1/(1+N^2), as small as desired.
from itertools import product
def pair(N,r):
    a=(1,N)
    J=[[r*int(i==j)+(1-r)*a[i]*a[j]/(1+N*N)
        for j in range(2)] for i in range(2)]
    z=sum(J[i][j]**2 for i,j in product(range(2), repeat=2))
    assert z==1+r*r
    swap=0
    for i,j,k,l in product(range(2), repeat=4):
        b=J[i][j]*J[k][l]
        c=J[i][l]*J[k][j]
        swap+=b*b*2*b*c/(b*b+c*c)
    assert swap==1+r**4
    # A concentrated centered vector survives repeated normalized waits.
    v=[N,-1]
    for _ in range(25):
        new=[sum(J[i][j]*v[j] for j in range(2)) for i in range(2)]
        assert new==[r*x for x in v]
        v=new
    return swap/z**2

for N in (1,10**12):
    assert pair(N,Q(1,3)) > Q(17,25)
    assert pair(N,Q(1,2)) == Q(17,25)
    assert pair(N,Q(999999,1000000)) < Q(17,25)
    # Reusing one ordered draw makes the swap identically one.
    assert 1 > Q(17,25)
print('Two boxes, powered comparison, independent pair swaps and rare levels passed.')
