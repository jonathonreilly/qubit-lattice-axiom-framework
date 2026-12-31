"""Finite controls for ES314. Python 3. No sampling or asymptotic certification."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import ceil, sqrt, prod


def loads(r):
    # Exact edge marginals for ordered monotone stems, integrated by bands.
    points = [(0,)]
    boxes = [points * 3]
    h = 1
    while h <= r:
        boxes.append([range(h,2*h)]*3)
        h *= 2
    boxes.append([range(2*r,3*r),range(2*r,2*r+r//4),range(2*r,3*r)])
    P, D = Counter(), Counter()
    for a, b in zip(boxes,boxes[1:]):
        for i in range(3):
            # endpoints along the moving coordinate, two frozen coordinates
            xy = [b[j] if j<i else a[j] for j in range(3) if j!=i]
            wt = Q(2,len(a[i])*len(b[i])*len(xy[0])*len(xy[1]))
            for l,u,y,z in product(a[i],b[i],*xy):
                for t in range(l,u):
                    P[i,t,y,z] += wt
    for x,y,z in product(*boxes[-1]):
        for t in range(r):
            for j in (0,r):
                D[0,x+t,y+j,z] += Q(4,r**3)
                D[1,y+t,x+j,z] += Q(4,r**3)
    assert sum(D.values())==4*r and max(D.values())<=Q(8,r**2)
    assert sum(x*x for x in D.values())<=Q(32,r)
    # initial edge is shared by all stems, so dropping the middle factor fails
    assert P[0,0,0,0]==2
    S = sum(x*x for x in P.values())
    assert 4<=S<=500
    print('r and exact stem square',r,S)


def qm(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)


def conj(x):
    return x[0],-x[1],-x[2],-x[3]


def chord(x,y):
    return sum((a-b)**2 for a,b in zip(x,y))


def checks():
    qs=[(Q(3,5),Q(4,5),0,0),(Q(5,13),0,Q(12,13),0),
        (Q(7,25),0,0,Q(24,25))]
    cross=0
    for a,b,u in product(qs,repeat=3):
        plus=qm(qm(a,u),conj(b))[0]
        minus=qm(qm(conj(a),u),b)[0]
        scalar=1-chord(a,b)/2
        assert qm(conj(b),a)[0]==scalar
        cross+=((plus+minus)/2!=scalar*u[0])
        assert ((plus+minus)/2-scalar*u[0])**2 <= (
            (1-a[0]**2)*chord(a,b)*(1-u[0]**2))
    assert cross>0   # ignoring the imaginary term is wrong
    for r in (4,8,16,32):
        L=ceil(sqrt(r))
        assert r*L**2<=4*r*r and Q(1,L**2)<=Q(1,r)
    for r in (4,8):
        loads(r)
    # A reset circle, exact pin normalization and ideal midpoint identity
    for x in [Q(1,4),Q(3,5),Q(999,1000)]:
        for b,d in ((8,1),(8,4),(16,3),(16,8)):
            p=(1+x**d)*(1+x**(b-d))/(2*(1+x**b))
            assert 0<p<1
            affinity=(1+4*p*(1-p))/2
            purity=(1+x**(2*b))/(1+x**b)**2
            if 2*d==b:
                assert affinity==purity
            else:
                assert affinity<purity
            assert (1-4*p*(1-p))**4/2 >= 1-4*affinity
    # A rare two-valued survivor tilt still leaves one ordinary comparison.
    p=Q(1,1000000)
    for i,j in product((-p,1-p),repeat=2):
        assert (i-j)**2/2<=i*i+j*j
    print('ES314 finite controls passed')


if __name__=='__main__':
    checks()

# Separate product prices do not imply mixed prices.
for n in (5, 16, 65):
    rows = [(Q(1,n), (n,0), (0,n)), (1-Q(1,n), (0,0), (0,0))]
    for j in (1, 2):
        for indices in ((0,), (1,), (0,1)):
            assert sum(row[0]*prod(row[j][i] for i in indices)
                       for row in rows) <= 1
    assert sum(p*(a[0]+b[0])*(a[1]+b[1]) for p,a,b in rows)==n>4
    for d in (Q(0), Q(1,3), Q(2)):
        lam=Q(1,n)
        assert d <= (lam+d*d/lam)/2
print("ES314 mixed-product control passed")
