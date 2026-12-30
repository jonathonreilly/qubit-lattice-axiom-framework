"""RC304. Conditional square costs and controls, no Wilson trajectory data."""
from fractions import Fraction as Q
from itertools import product
from math import asin, exp, pi, sin, sqrt
from collections import defaultdict


def direct_reveal():
    # Arbitrary dependent strictly positive distributions. Conditional correlations
    # of two binary coordinates are the absolute Pearson coefficients.
    n = 3
    rows = list(product(range(2), repeat=n))
    for seed in range(9):
        mass = {(x,y): 1+((i+5)*(j+2)*(seed+3)+j*j+seed) % 31
                for i,x in enumerate(rows) for j,y in enumerate(rows)}
        total = sum(mass.values())
        prob = {k:Q(t,total) for k,t in mass.items()}
        f = {x:Q((i+1)**2+seed*x[0]) for i,x in enumerate(rows)}
        mean = sum(p*f[x] for (x,y),p in prob.items())
        f = {x:a-mean for x,a in f.items()}
        var = sum(p*f[x]**2 for (x,y),p in prob.items())
        orders = [(0,i) for i in range(n)]+[(1,i) for i in range(n)]
        def project(order):
            out = defaultdict(Q)
            denom = defaultdict(Q)
            key = {z:tuple(z[a][b] for a,b in order) for z in prob}
            for z,p in prob.items():
                out[key[z]] += p*f[z[0]]
                denom[key[z]] += p
            return {z:out[k]/denom[k] for z,k in key.items()}
        def energy():
            last = {z:Q(0) for z in prob}
            e = {}
            for k,l in enumerate(orders):
                new = project(orders[:k+1])
                e[l] = {z:p*(new[z]-last[z])**2/var for z,p in prob.items()}
                last = new
            assert sum(sum(a.values()) for a in e.values()) == 1
            return e, sum(sum(e[l].values()) for l in orders if l[0]==1)
        angles = loss = 0
        e,y2 = energy()
        assert y2 == 0
        for d in range(1-n,n):
            a = Q(1+(seed+2*d)%4,14)
            hit, bad_x = set(), Q(0)
            for i in range(n):
                j = i+d
                if not 0 <= j < n:
                    continue
                k = orders.index((0,i))
                assert orders[k+1] == (1,j)
                assert set(orders[:k]) == {(0,v) for v in range(i)} | {(1,v) for v in range(j)}
                cells = defaultdict(lambda: [0]*4)
                for (x,y),p in prob.items():
                    cells[x[:i],y[:j]][2*x[i]+y[j]] += p
                bad = set()
                for key,(u,v,w,t) in cells.items():
                    if (u*t-v*w)**2 > a*a*(u+v)*(w+t)*(u+w)*(v+t):
                        bad.add(key)
                for x,y in prob:
                    if (x[:i],y[:j]) in bad:
                        hit.add((x,y))
                        bad_x += e[0,i][x,y]
                orders[k],orders[k+1] = orders[k+1],orders[k]
            paid = sum(prob[x,y]*f[x]**2/var for x,y in hit)
            assert bad_x <= paid
            old = y2
            e,y2 = energy()
            assert float(y2) <= sin(min(pi/2,asin(sqrt(old))+asin(float(a))))**2+float(bad_x)+1e-13
            angles += asin(float(a))
            loss += paid
            assert sqrt(y2) <= sin(min(pi/2,angles))+sqrt(loss)+1e-13
        pred = project([(1,j) for j in range(n)])
        assert y2 == sum(p*pred[z]**2/var for z,p in prob.items())


def controls():
    for p in (Q(1,32), Q(1,128), Q(1,1024)):
        r = 1-p
        eps = p**4
        v = r*(1-p)/(1-eps)
        a = r*eps*(1-p)**2/((1-eps)*p*(1-p))
        assert a <= p**3
        b = p+a*(1-p)
        assert b*(1-b) >= p/2
        assert v*v*p**3*(1-p**3)/(b*(1-b)) <= (2*p)**2
        # Exactly the joint law of nested H flags, conditioned on L=L'=1.
        hh = eps*(r+(1-r)*eps)
        hl = eps*(r+(1-r)*p)
        ll = p*b
        assert (hh*ll-hl*hl)/(hl*(ll-hl)) > p**3
        assert sin(asin(float(p**3))+2*asin(float(2*p)))+sqrt(ll) < r
        star_r = sqrt(p)
        star_h = star_r**(1-float(p))
        q = float(p)+(1-float(p))*star_r
        assert star_h < q and star_h/q > 0.9 and star_r+sqrt(q) < 0.8
    for r,t,c in product(range(1,7),range(1,7),[Q(i,8) for i in range(-8,9)]):
        w = r*t*(1-c)/(r+t)
        assert 4*w*w <= r*r+t*t-2*r*t*c
    for n in (2,4,12):
        inverse_mass = Q(3,2)**n - 1
        assert inverse_mass > Q(1,2)
        assert exp(-2*pi/n) < exp(-2*pi/(2*n))
    assert sin(pi/3)+0.1 < 1


if __name__ == '__main__':
    direct_reveal()
    controls()
    print('RC304 conditional grids, stopping, nested flags and cap tests passed')
