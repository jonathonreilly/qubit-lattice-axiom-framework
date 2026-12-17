"""LC48. Three finite comparison chains, no sampled physical data."""
from decimal import Decimal as D, getcontext
from itertools import product
getcontext().prec = 75


def check(y, rho, cut):
    one = D(1)
    mu, lam = y.sqrt(), y.sqrt()**rho
    pi = ((1-rho)/2, (1-rho)/2, rho)
    ids = range(3)
    def half(i, j):
        if i == 2 or j == 2:
            return 1-mu+(mu/rho if i == j else 0)
        return (1-rho+rho*mu+(lam if i == j else -lam))/(1-rho)
    S = {(i,j):half(i,j) for i,j in product(ids, repeat=2)}
    K = {(i,j):sum(pi[k]*S[i,k]*S[k,j] for k in ids) for i,j in S}
    H = sum(pi[i]*K[i,i] for i in ids)
    J = {(i,j):pi[i]*pi[j]*v*v/H for (i,j),v in S.items()}
    z = (one,lam**2,y)
    eps = D('1e-60')
    assert abs(H-sum(z)) < eps and abs(sum(J.values())-1) < eps
    heat = sum(v*(1-v) for v in z)
    loss = sum(pi[i]*pi[j]*K[i,j]*(K[i,i].sqrt()-K[j,j].sqrt())**2
               for i,j in S)/2
    assert loss <= heat
    q = p = D(0)
    for (i,j),(k,l) in product(S,repeat=2):
        w = S[i,l]*S[k,j]/(S[i,j]*S[k,l])
        p += J[i,j]*J[k,l]*w
        if w < cut:
            q += J[i,j]*J[k,l]
    c3 = sum(J[i,j]*J[k,l]*J[r,s]*S[i,l]*S[k,s]*S[r,j]/
             (S[i,j]*S[k,l]*S[r,s]) for (i,j),(k,l),(r,s) in product(S,repeat=3))
    assert abs(p-sum(x*x for x in z)/H**2) < eps
    assert abs(c3-sum(x**3 for x in z)/H**3) < eps
    delta, m = 1-lam**2, lam**2/H
    floor = 2*m*(1-m)-4*lam*(delta*H.sqrt()+(delta*heat).sqrt())/(cut.sqrt()*H**2)
    assert floor <= q < 2*(p-c3) <= 2*p*(1-p)
    assert S[0,1]**2/S[0,0]**2 < cut < S[0,2]**2/(S[0,0]*S[2,2])
    if y == D('0.25'):
        assert abs(q-D(32)/81)<D('1e-6') and abs(2*(p-c3)-D(112)/243)<D('1e-6')
    else:
        assert abs((2*(p-c3)-q)/y-D('0.25')) < D('0.01')
    print(f"y={y} rho={rho} q={q:.12f} signed={2*(p-c3):.12f} Dirichlet/D={loss/heat:.7f}")


if __name__ == "__main__":
    for y in (D('1e-5'), D('1e-9')):
        check(y, y*y, y*y/(8*y.sqrt()))
    check(D('0.25'), D('1e-10'), D('1e-10')/8)
