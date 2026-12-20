"""Exact finite algebra for the midpoint-return estimate. No simulation."""
from fractions import Fraction as Q
from itertools import product


def check(projector, lam, u, parity_first=False):
    n = len(projector)
    rows = range(n)
    pairs = list(product(rows, repeat=2))
    assert n == 2 and sum(projector[i][i] for i in rows) == 1
    for i,j in pairs:
        assert sum(projector[i][k]*projector[k][j] for k in rows) == projector[i][j]

    def R(t, i, j):
        return (i == j) * lam**t + (1 - lam**t) * projector[i][j]

    def weight(x):
        return R(u//2,x[0],x[1]) * R(u//2,x[1],x[2]) * \
            R(u//2,x[2],x[3]) * R(u//2,x[3],x[0])

    law = {x:weight(x) for x in product(rows, repeat=4)}
    assert sum(law.values()) == 1 + lam**(2*u)

    def bridge(z, a):
        return R(u//2, z[0], a)*R(u//2, a, z[1])/R(u,*z)

    for i,j in pairs:
        for a,c in pairs:
            assert law[a,i,c,j] == R(u,i,j)**2*bridge((i,j),a)*bridge((i,j),c)

    def split(z):
        return ((z[0]^z[1]) if parity_first else z[0], z[1])

    wrong_copy, wrong_tilt, strict_growth = False, False, False
    nodes = {}
    for prefix in [(),(0,),(1,)]:
        group = {x:v for x,v in law.items() if
                 split((x[1],x[3]))[:len(prefix)] == prefix}
        Z = sum(group.values())
        data = {(a,c,w): sum(v for x,v in group.items()
                            if x[0] == a and x[2] == c and
                            split((x[1],x[3]))[len(prefix)] == w)/Z
                for a,c,w in product(rows, repeat=3)}
        P = {(a,c): sum(data[a,c,w] for w in rows) for a,c in pairs}
        mu = {a:sum(P[a,c] for c in rows) for a in rows}
        p = {w:sum(data[a,c,w] for a,c in pairs) for w in rows}
        f = {(a,w):sum(data[a,c,w] for c in rows)/mu[a] for a,w in pairs}
        h = {(a,w):sum(P[a,c]*f[c,w] for c in rows)/mu[a] for a,w in pairs}
        for w in rows:
            assert sum(mu[a]*f[a,w]/h[a,w] for a in rows) <= 1
        assert sum(mu[a]*f[a,w]/h[a,w] for a,w in pairs) <= 2
        alpha = sum(P[a,c]*(f[a,1]-p[1])*(f[c,1]-p[1])
                    for a,c in pairs)/(p[1]*p[0])
        by_latent = Q(0)
        for i,j in pairs:
            mz = sum(v for x,v in group.items() if (x[1],x[3]) == (i,j))/Z
            by_latent += mz*sum(bridge((i,j),a)*(f[a,1]-p[1])
                                for a in rows)**2/(p[1]*p[0])
        assert 0 <= alpha == by_latent <= 1
        # The two case-control paths go via a fresh terminal leaf.
        returns = []
        for w in rows:
            prob = Q(0)
            for a, i, j, new_a in product(rows, repeat=4):
                endpoint = mu[a]*f[a,w]/p[w]
                leaf = sum(v for x,v in group.items()
                           if x[:2] == (a,i) and x[3] == j)/(Z*mu[a])
                prob += endpoint * leaf * bridge((i,j),new_a) * f[new_a,1]
            returns.append(prob)
        assert returns[1]-returns[0] == alpha
        # Store unscaled centered forecasts to avoid taking any square roots.
        nodes[prefix] = (Z,alpha,mu,{a:f[a,1]-p[1] for a in rows},p[0]*p[1])
        assert sum(mu[a]*f[a,w]*h[a,w]/p[w] for a,w in pairs) == 1 + alpha
        for a,c,w in data:
            child = data[a,c,w]*p[w]/(mu[a]*f[a,w]*mu[c]*f[c,w])
            parent = P[a,c]/(mu[a]*mu[c])
            tilt = P[a,c]*f[c,w]/(mu[a]*h[a,w])
            residual = data[a,c,w]/(mu[a]*f[a,w]*tilt)
            # Equality of the positive arguments before taking logs.
            assert parent/child == (h[a,w]/p[w])/residual
            wrong_copy |= f[a,w]/p[w] != (parent/child)*residual
            wrong_tilt |= parent/child != h[a,w]/p[w]
            if prefix == () and parity_first:
                assert f[a,w] == p[w] == h[a,w]
                strict_growth |= residual != 1
    assert wrong_copy and wrong_tilt
    missing_off_diagonal = False
    for prefix,(Z,alpha,old_mu,g,scale) in nodes.items():
        total = Q(0)
        for child,(Y,_,mu,h,child_scale) in nodes.items():
            if child[:len(prefix)] != prefix:
                continue
            overlap = sum(mu[a]*g[a]*h[a] for a in rows)**2/(scale*child_scale)
            total += Y*overlap
            if child != prefix and overlap:
                missing_off_diagonal = True
                wrong_law = sum(old_mu[a]*g[a]*h[a] for a in rows)**2/(scale*child_scale)
                if not parity_first:
                    assert wrong_law != overlap
        assert total == Z*alpha
    if not parity_first:
        assert missing_off_diagonal
    if parity_first:
        assert strict_growth  # zero score at root with strictly negative signed loss


for lag in (2,4):
    check(((Q(9,25),Q(12,25)),(Q(12,25),Q(16,25))),Q(1,2),lag)
    check(((Q(1,2),Q(1,2)),)*2,Q(2,3),lag,True)
print("Exact midpoint bridge, reciprocal, covariance, signed tilt and ancestor identities passed.")
