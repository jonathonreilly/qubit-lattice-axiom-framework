"""WT56. Independent finite signs. Exact rational checks on a symmetric bit."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

spins = (-1, 1)
pairs = list(product(spins, repeat=2))


def check(m, k, t, rho):
    def trans(x, y, l):
        return (1+x*y*t**l)/2

    def path(x, y, l):
        return trans(x[0], y[0], l) * trans(x[1], y[1], l)

    def end(x, y, l):
        return path(x, y, l) + path(x[::-1], y, l)

    z = t**(2*m)
    v, loss = {}, {}
    for i in range(k, m+1):
        atoms = defaultdict(lambda: [F(0), F(0)])
        norm = sq = F(0)
        for x, prev, y, nxt in product(pairs, repeat=4):
            w = (end(x, prev, i-1)*path(prev, y, 1)*path(y, nxt, 1)
                 * end(x, nxt, 2*m-i-1))
            f = (path(x, y, i) - path(x[::-1], y, i)) / end(x, y, i)
            norm += w
            sq += w*f*f
            atom = atoms[x, prev, nxt]
            atom[0] += w
            atom[1] += w*f
        assert norm == 2*((1+z)**2 + 1+z**2)
        v[i] = sq/norm
        loss[i] = (sq-sum(c*c/b for b,c in atoms.values()))/norm
        a = t**(2*i)
        assert v[i] == (a+z*z)/((1+a)*(1+z+z*z))
        assert loss[i]/v[i] == (1-t*t)/(1+t*t)*(1-z*z)/((1+a)*(1+z*z/a))

    p = (1+z*z)/(1+z)**2
    assert v[m] == (1-p)/(1+p)
    assert z <= 2*v[m]/(1-v[m])
    theta = (1-rho)/(1+rho)
    defect = sum(rho**(m-1-i)*(theta*v[i]-loss[i]) for i in range(k+1, m))
    endprice = (rho**(m-1-k)*(v[k]-v[k+1])+rho*(v[m-1]-v[m]))/(1+rho)
    bound = rho**(m-1-k)*v[k]+(1+rho)*defect
    assert v[m] <= bound-endprice <= bound
    i = k+2*((m-1-k)//2)-1
    ratio = loss[i]/(v[i]*(1-v[i]/v[i-2]))
    print("t, rho", t, rho)
    print("last ratio, defect, v_m, upper, corrected upper",
          *(format(float(x), ".10g") for x in (ratio, defect, v[m], bound, bound-endprice)))
    return ratio, defect


ratio, defect = check(8, 2, F(4,5), F(7,10))
assert ratio < F(1,2) and defect < 0
assert check(8, 2, F(999,1000), F(17,20))[1] > 0
assert check(8, 2, F(1,3), F(1,2))[1] < 0
