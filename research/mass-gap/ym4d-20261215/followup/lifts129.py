"""LP129. Finite checks of the formulas, no Wilson simulation."""
from fractions import Fraction as F
from itertools import permutations, product
from math import exp, factorial, log, prod, sqrt


def sign(q):
    return int(q > 0) - int(q < 0)


def perm_sign(p):
    return (-1) ** sum(i > j for a, i in enumerate(p) for j in p[a+1:])


def main():
    # Unequal marginal probabilities and ties from repeated symbols.
    p = [[F(v, 49) for v in row] for row in ((13, 3, 2), (1, 9, 4), (2, 3, 12))]
    letters = list(product(range(3), repeat=2))

    def mass(z):
        return p[z[0]][z[1]]

    def h(z, w):
        return min(F(1), p[z[0]][w[1]] * p[w[0]][z[1]] / (mass(z)*mass(w)))

    assert sum(map(mass, letters)) == 1
    f = {z: sum(mass(w) * h(z, w) for w in letters) for z in letters}
    m = sum(mass(z)*f[z] for z in letters)
    t = sum(mass(z)*f[z]**2 for z in letters)
    assert m*m < t and t*t < m**3  # pretending edges iid misses covariance
    q = sum(sqrt(mass(z)*mass(w)*p[z[0]][w[1]]*p[w[0]][z[1]])
            for z,w in product(letters, repeat=2))
    assert q/(3*3.142*sqrt(2)*(6-log(q))) < m < q
    for n in (2, 3):
        ps = [(v, perm_sign(v)) for v in permutations(range(n))]
        direct = absolute = posterior2 = tilted = hmean = h2 = F(0)
        for rows in product(letters, repeat=n):
            density = prod(map(mass, rows))
            terms = [(prod(p[rows[i][0]][rows[v[i]][1]] for i in range(n)), s)
                     for v,s in ps]
            det = sum(s*a for a,s in terms)
            per = sum(a for a,_ in terms)
            direct += density*sign(det)
            absolute += abs(det)/factorial(n)
            posterior2 += det*det/per/factorial(n)
            score = sum(h(z,w) for i,z in enumerate(rows) for w in rows[i+1:])
            tilted += density*score*sign(det)
            hmean += density*score
            h2 += density*score**2
        count = n*(n-1)//2
        assert hmean == count*m and tilted == 0
        assert direct == absolute and direct**2 <= posterior2 <= direct < 1
        assert direct**2 * hmean**2 <= h2-hmean**2
        assert h2-hmean**2 <= count*m+n*(n-1)*(n-2)*t
        if n == 2:
            assert direct == 1-m
        print('n', n, 'signed', direct, 'fresh posterior square', float(posterior2))

    # Independent unbiased random entries on a fixed two-by-two table.
    # A permanent-weighted bound is required even at near ties.
    for tiny in (F(0), F(1, 10**6)):
        matrix = [1+tiny, F(1), F(1), F(1)]
        det0 = matrix[0]*matrix[3] - matrix[1]*matrix[2]
        per0 = sum([matrix[0]*matrix[3], matrix[1]*matrix[2]])
        expected, error = F(0), F(0)
        d = F(1, 50)
        for eps in product((-1,1), repeat=4):
            a,b,c,e = [v*(1+d*r) for v,r in zip(matrix,eps)]
            expected += F(sign(a*e-b*c),16)
            error += abs(a*e-b*c-det0)/16
        assert error**2 <= per0**2*((1+d*d)**2-1)
        assert abs((sign(det0)-expected)*det0) <= 2*error
        if tiny:
            assert abs(sign(det0)-expected) > F(1, 4)

    # Symmetric stochastic positive definite K. Matrix entries are transition
    # probabilities. The density with respect to stationary reference is 3K.
    k = [[F(v,10) for v in row] for row in ((6,3,1),(3,5,2),(1,2,7))]
    ix = range(3)
    def square(a):
        return [[sum(a[i][z]*a[z][j] for z in ix) for j in ix] for i in ix]
    tt = square(k)
    z1 = sum(tt[i][i] for i in ix)
    z2 = sum(square(tt)[i][i] for i in ix)
    joint = {(u,x,v,y): k[u][x]*k[x][v]*k[v][y]*k[y][u]/z2
             for u,x,v,y in product(ix, repeat=4)}
    assert sum(joint.values()) == 1
    aff = 0.0
    event = F(0)
    for (u,x,v,y), w in joint.items():
        ref = (tt[u][v]*tt[x][y]/z2)**2
        cond = k[u][x]*k[x][v]*k[v][y]*k[y][u]/tt[u][v]**2
        assert cond * tt[u][v]**2/z2 == w
        aff += sqrt(float(w*ref))
        if w <= ref*(2*z1)**4*z2*8**4:
            event += w
        pxy = (tt[x][y]**2/z2)
        assert sum(joint[i,x,j,y] for i,j in product(ix,repeat=2)) == pxy
    assert event >= 1/(32*z2)
    assert aff < 1/sqrt(z2)
    # Use one noisy bit for each middle row. Evaluate both forecasts
    # by summing the actual table. Dropping the first bit changes the second.
    def channel(x,b):
        return F(15 if int(x == 0) == b else 1, 16)
    obs = {}
    for u,v,b,c in product(ix,ix,range(2),range(2)):
        obs[u,v,b,c] = sum(joint[u,x,v,y]*channel(x,b)*channel(y,c)
                            for x,y in product(ix,repeat=2))
    first = lambda i,j: sum(w for (u,v,b,c),w in obs.items() if u==i and v==j)
    second = lambda i,j: sum(w for (u,v,b,c),w in obs.items() if b==i and c==j)
    raw1 = lambda i: second(i,0)+second(i,1)
    ob_aff = left = right = 0.
    assert raw1(1) != second(1,1)/raw1(1)
    for (u,v,b,c),w in obs.items():
        px = (obs[u,v,1,0]+obs[u,v,1,1])/first(u,v)
        py = obs[u,v,b,1]/(obs[u,v,b,0]+obs[u,v,b,1])
        assert px == py
        h2 = (px-raw1(1))**2+(py-second(b,1)/raw1(b))**2
        left += float(w)*exp(-256*float(h2)/45)
        right += float(w)*exp(-float(h2)/2)
        ob_aff += sqrt(float(w*first(u,v)*second(b,c)))
    assert aff < ob_aff and left**1.5 < ob_aff < right**(1/3)
    # Rank-one empirical kernel variance from a single normalized vector.
    err = F(0)
    for i in ix:
        wt = tt[i][i]/z1
        err += wt*sum((z1*k[i][j]*k[i][l]/tt[i][i]-tt[j][l])**2
                      for j,l in product(ix,repeat=2))
    assert err == z1**2-z2
    # Near-copy limit. Tied pairs erase the permutation sign.
    for n in (8,16,32):
        size = n**2
        distinct = prod(F(size-i, size) for i in range(n))
        assert F(1,2) < distinct < F(2,3)
        assert distinct < (1-F(1,size))**(n//2)
    print('overlap', m, 'joint mean', t, 'four-row affinity', aff)


if __name__ == '__main__':
    main()
