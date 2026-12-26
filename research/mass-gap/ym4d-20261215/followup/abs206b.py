"""AS206b. Finite checks of the mixed-lift and even-period arguments."""
from itertools import product
from math import exp, fsum, log, sqrt


def close(x, y):
    assert abs(x-y) < 2e-10*max(1.,abs(x),abs(y)), (x, y)


# A time-dependent sign column. Sum both lifts independently. One
# reversal of a seam represents the negative-holonomy record.
B = 6
states = list(product((-1,1),repeat=B))
rows = []
for size in (.1,.5,1.):
    for twist in (-1,1):
        J = [.7*size, 1.2*size, 1.4*size, .4*size, size, twist*1.1*size]
        t = J[-1]
        def weight(x, y):
            return exp(sum(a*b*c for a,b,c in zip(J,x,x[1:]))+t*x[-1]*y[0])
        pi = sum(weight(x,x) for x in states)
        W = corr = 0.
        for x in states:
            for y in states:
                w = weight(x,y)*weight(y,x)
                same = weight(x,x)*weight(y,y)
                assert abs(log(w/same)) <= 4*abs(t)+1e-12
                W += w
                corr += w*x[0]*y[0]
        rho = corr/W
        rows.append((sqrt(W),pi,rho))
        assert rho*twist > 0
        assert abs(log(sqrt(W)/pi)) <= 2*abs(t)
    a,b = rows[-2:]
    close(a[0], b[0])
    close(a[2], -b[2])
    assert abs(a[1]-b[1]) > 1e-6

z = fsum(w for w,_,_ in rows)
p = fsum(y for _,y,_ in rows)
for w,y,r in rows:
    assert abs(log((w/z)/(y/p))) < 4*1.1
close(fsum(w*r/z for w,_,r in rows),0)
loss = -2*log(fsum(w*sqrt(1+r)/z for w,_,r in rows))
assert loss >= fsum(w*r*r/z for w,_,r in rows)/(1+sqrt(2))**2 > 0

# Compare actual closed walks, including a symmetric but indefinite
# restricted matrix, against the one-step prediction.
T = ((2.,1.),(1.,1.7))
G = ((0.,1.),(1.,.2))
assert G[0][0]*G[1][1] < G[0][1]**2
Z = good = once = 0.
for x in product(range(2),repeat=B):
    pairs = list(zip(x,x[1:]+x[:1]))
    v,w,on = 1.,1.,1.
    for i,(a,b) in enumerate(pairs):
        v *= T[a][b]
        w *= G[a][b]
        on *= (T if i else G)[a][b]
    Z += v
    good += w
    once += on
assert 0 < (once/Z)**B < good/Z < 1
print("AS206b passed: mixed and repeated signs, seam reversal, normalized weights, Jensen loss and even walks")
