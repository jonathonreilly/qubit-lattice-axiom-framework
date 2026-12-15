"""Exact finite diagnostics for the mixed reflection argument."""
from fractions import Fraction as Q
from itertools import product


def exponents(e):
    r, L = Q(15,11), Q(18,11)+e
    D, T = -e/2, 3+e/2-L
    return {
        "S loss and S outer": 3-L-T, "M loss": Q(6,5)*r-L-D,
        "M outer": r-L-D, "packet": 2+12*(1-r), "real": 3-2*L,
        "local and frame": max(1-L,3-2*L),
        "residual": T+max(-r,-L), "cube": T+r-2*L, "terminal": T-2,
        "singleton M": T-D-L, "singleton S": 4-2*L-T,
        "Y local": T-2, "Y frame": 3-2*L, "color": T-L,
        "cross first": 3-2*L, "cross interior": 3+4*r/3-3*L,
        "cross improved": 3+r-3*L
    }


def cycle(T, period, theta):
    # Unnormalized moments on a periodic reversible spin chain.
    X = [(-1,0),(0,1),(Q(3,5),Q(4,5))]
    I = range(len(X))
    assert all(T[i][j] == T[j][i] for i,j in product(I, repeat=2))
    D = [[sum((a-b)**2 for a,b in zip(x,y)) for y in X] for x in X]
    P = [[[int(i==j) for j in I] for i in I]]
    for _ in range(period):
        P.append([[sum(P[-1][i][k]*T[k][j] for k in I) for j in I] for i in I])
    def pair(n):
        a = sum(D[i][j]**2*P[n][i][j]*P[period-n][j][i]
                for i,j in product(I,repeat=2))
        h = sum(D[i][j]*D[j][k]*P[n][i][j]*P[n][j][k]*P[period-2*n][k][i]
                for i,j,k in product(I,repeat=3))
        return a,h
    for n in range(1,(period-1)//8+1):
        a,j = pair(n)
        b,h = pair(2*n)
        assert b <= 4*(a+j)
        # h <= sqrt(j*b) + sqrt(j*h)
        assert max(0,h*h-j*(b+h))**2 <= 4*j*j*b*h
        # h/(1+theta) <= sqrt(j*h) + (j+theta*a)/sqrt(2*theta)
        x, y, z = (h/(1+theta))**2, j*h, (j+theta*a)**2/(2*theta)
        assert max(0,x-y-z)**2 <= 4*y*z


if __name__ == "__main__":
    theta, k, rho = Q(1,7), Q(13,32), Q(45,8)
    assert 4*(1+k) == rho and rho**2 < 32
    assert Q(19,8)**2 > rho and Q(15,8)**2 > 1/(2*theta)
    margin = rho*k-(1+theta)*(k*Q(19,8)+(k+theta)*Q(15,8))
    assert margin == Q(73,12544)
    print("mixed recurrence margin",margin)
    # Convex expressions in e, check endpoints.
    for e in (Q(0),Q(1,14)):
        assert max(exponents(e).values()) == -e/2
    for key,val in exponents(Q(0)).items():
        print(key, val)
    r,L = Q(15,11),Q(18,11)
    assert 2*r-1-L > 0 and 2+r-2*L > 0
    for T in ([[9,1,2],[1,4,1],[2,1,3]], [[1,8,0],[8,1,3],[0,3,2]],
              [[1,0,0],[0,2,0],[0,0,3]], [[1]*3 for _ in range(3)]):
        for period in (10,22,36,68):
            cycle(T,period,theta)
    print("both mixed estimates, 16 cycles and failed old powers tested")
