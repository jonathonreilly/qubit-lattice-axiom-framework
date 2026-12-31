"""TA305. Exact arithmetic on opposite arms, plus a numerical Hellinger diagnostic."""
from fractions import Fraction as Q
from math import sqrt


def trial(N):
    p = Q(1, N)
    r = 1-p
    mu = [1-p, p]
    P = [[r*(x == y)+(1-r)*mu[y] for y in range(2)] for x in range(2)]
    g = [0, int(sqrt(N))]
    assert p*g[1]**2 == 1
    f = [sum(P[x][y]*g[y] for y in range(2)) for x in range(2)]
    b = [sum(P[x][y]*P[x][z]*g[y]*g[z] for y in range(2)
             for z in range(2)) for x in range(2)]
    assert b == [u*u for u in f]
    a = sum(pi*y for pi, y in zip(mu,g))
    assert sum(mu[i]*(f[i]-a)**2 for i in range(2)) == (1-p)*r*r
    plain = weighted = 0.
    for i in range(2):
        for j in range(2):
            joint = [mu[x]*P[x][i]*P[x][j] for x in range(2)]
            mass = sum(joint)
            err = sum((sqrt(joint[x]/mass)-sqrt(mu[x]))**2 for x in range(2))
            plain += float(mass)*err
            weighted += float(mass)*g[i]*g[j]*err
    assert plain <= 8*p and weighted > 1
    assert (14+4*sqrt(2))*plain < r*r  # dropping the arms fails
    print(N, round(plain,9), round(weighted,9))


if __name__ == "__main__":
    for size in (400, 10000, 1000000):
        trial(size)
