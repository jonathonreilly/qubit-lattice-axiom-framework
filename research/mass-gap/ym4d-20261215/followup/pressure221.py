"""Finite identities and perturbations for NP221, counting measure."""
from math import exp, log, sqrt
from itertools import product


def matrix_product(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def power(a, n):
    v = [[float(i == j) for i in range(len(a))] for j in range(len(a))]
    for _ in range(n):
        v = matrix_product(v, a)
    return v


def divergence(a, b):
    return sum(x*log(x/y) for row, ref in zip(a,b) for x,y in zip(row,ref) if x)


def joint(a, transition):
    return [[z*x for x in row] for z,row in zip(a,transition)]


def kernel(p, r):
    return [[(1-r)*y+r*(i == j) for j,y in enumerate(p)] for i in range(len(p))]


def verify():
    mu = [0.1, 0.3, 0.6]
    a = [0.55, 0.2, 0.25]
    h2 = [0.4, 0.4, 0.2]
    h = [sqrt(x) for x in h2]
    n = len(a)
    indices = list(product(range(n), repeat=2))
    product_a = [[x*y for y in a] for x in a]
    for u,r,t in product((1, 3), (.51, .93), (.16, .82)):
        P = kernel(mu,r)
        K = [[sqrt(x/y)*P[i][j] for j,y in enumerate(mu)]
             for i,x in enumerate(mu)]
        T = power(K,u)
        Pu = power(P,u)
        L = [[T[i][j]/sqrt(x*y) for j,y in enumerate(mu)]
             for i,x in enumerate(mu)]
        Q = kernel(a,t)
        J = joint(a,Q)
        I = divergence(J, product_a)
        D = divergence(J, joint(a,Pu))
        for theta in (.01, .3, .5):
            base = [[(h[i]*T[i][j]*h[j])**(1-theta)
                     *(h2[i]*h2[j])**theta for j in range(n)] for i in range(n)]
            alt = sum(mu[i]*mu[j]*(h[i]*h[j]/sqrt(mu[i]*mu[j]))**(1+theta)
                      *L[i][j]**(1-theta) for i,j in indices)
            assert abs(sum(map(sum,base))-alt) < 1e-12
            assert alt <= 1+1e-12
            k = sum(x*log(x/y) for x,y in zip(a,h2))
            assert abs(divergence(J,base)-theta*I-(1-theta)*D-(1+theta)*k) < 1e-12
            assert abs(divergence(J,base)-theta*I-(1-theta)*D) > .01
        for ell in (1, 3):
            Z = power(K,2*ell*u)
            F = sum(J[i][j]*log(T[i][j]/sqrt(Z[i][i]*Z[j][j])) for i,j in indices)
            cost = divergence(joint(a,power(Q,2*ell)),joint(a,power(Pu,2*ell)))
            A = sum(x*log(Z[i][i]/x) for i,x in enumerate(a))
            assert abs(I-F-D-A) < 1e-12
            assert A >= -cost-1e-12 and cost <= 2*ell*D+1e-12
            assert I >= F-(2*ell-1)*D-1e-12

    # Tilt at a fixed fraction and a common refresh across V bits.
    for V in (16, 256, 4096):
        r = exp(-1)
        th = 1/sqrt(V)
        diagonal = (1-r)*exp(-V*log(2))+r
        value = diagonal**(1-th)*exp(-V*log(2)*th) + (
            1-exp(-V*log(2)))*(1-r)**(1-th)
        assert (1-r)**(1-th)-1e-12 <= value <= 1
        assert -log(value)/(V*th) <= -log(1-r)/sqrt(V)


if __name__ == "__main__":
    verify()
    print("NP221: fractional normalization, entropy, repeated blocks and shared refresh passed")
