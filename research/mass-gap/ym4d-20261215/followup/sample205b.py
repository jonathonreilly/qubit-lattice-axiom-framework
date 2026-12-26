"""Small exact tests of the highest iid projection in sample205b.md."""
from itertools import combinations, product
from fractions import Fraction as F
from math import comb, prod


def coefficient(P, X, D, Q):
    # Direct formal division over E[exp(zD)].
    from math import factorial
    m = [sum(p*d**j for p,d in zip(P,D))/factorial(j) for j in range(Q+1)]
    mx = [sum(p*x*d**j for p,x,d in zip(P,X,D))/factorial(j) for j in range(Q+1)]
    ans = []
    for j in range(Q+1):
        ans.append(mx[j] - sum(ans[i]*m[j-i] for i in range(j)))
    return ans[Q]


def mean(P, X):
    return sum(p*x for p,x in zip(P,X))


def projection(P, X, D, f, Q, n):
    p = Q+1
    assert mean(P,f) == 0
    # Use exact finite differences of the target under the tilt.
    step = F(1,1000)
    values = [coefficient([w*(1+j*step*t) for w,t in zip(P,f)], X, D, Q)
              for j in range(p+1)]
    for j in range(p):
        values = [(y-x)/(step*(j+1)) for x,y in zip(values,values[1:])]
    c = (-1)**Q * mean(P,[x*t for x,t in zip(X,f)]) * mean(P,[d*t for d,t in zip(D,f)])**Q
    assert c and values == [c]
    first = second = signed = 0
    for sample in product(range(len(P)), repeat=n):
        prob = prod(P[i] for i in sample)
        W = sum(prod(f[sample[k]] for k in J) for J in combinations(range(n),p))
        first += prob*W
        second += prob*W**2
        # Only the highest-order product survives. Lower terms use fewer slots.
        S = (-1)**Q * X[sample[0]]*prod(D[i] for i in sample[1:p])
        signed += prob*S*W
    assert first == 0 and second == comb(n,p)*mean(P,[x*x for x in f])**p
    assert signed == c
    # Reusing one sample makes the ratio independent of the formal parameter.
    reused = sum(w*coefficient([F(1)],[x],[d],Q) for w,x,d in zip(P,X,D))
    assert reused == 0 and coefficient(P,X,D,Q) != reused


def geometry():
    # Definition of the selected direction in (2) of jets204b.
    mask = (1,3,1,2,0,0,3,2,2,3,0,0,2,1,3,1)
    def chosen(x,i):
        return mask[sum((a%2)<<j for j,a in enumerate(x))] == i
    def shift(x,i,d):
        return tuple((a+d*(i==j))%6 for j,a in enumerate(x))
    for x in product(range(2),repeat=4):
        for i in range(4):
            if chosen(x,i):
                continue
            linked = set()
            for j in range(4):
                if j == i:
                    continue
                for z in (x,shift(x,j,-1)):
                    face = [(z,i),(z,j),(shift(z,i,1),j),(shift(z,j,1),i)]
                    e, = [a for a in face if chosen(*a)]
                    linked.add(e)
            assert len(linked) == 6


if __name__ == '__main__':
    geometry()
    for Q in range(1,5):
        projection([F(1,2),F(1,3),F(1,6)], [1,4,-3], [3,-1,2], [2,-1,-4], Q, Q+2)
    print('Six distinct stars and exact iid projections for Q = 1 through 4.')
