"""NT238b finite controls. All comparisons here are exact."""
from fractions import Fraction as F
from itertools import permutations, product


def constants():
    for b in (1, 2):
        for i in range(-20, 21):
            z = F(i, 20)
            a = F(b, 5)-z/10
            assert a*(1-a) >= F(9, 100)
            for h in map(F, (1, 2, 3, 10, 50, 10000)):
                # w'/w = -h*a, w''/w = h^2 a^2 + h/10
                direct = (3+b*h*z - (1-z*z)*(h*h*a*a+h/10)
                          + (h*(1-z*z)-5*z)*h*a)
                assert direct == 3+(a*(1-a)*h*h-h/10)*(1-z*z)+h*z*z/2
                assert direct >= h/2
    # Without the slope correction the supersolution misses both poles.
    assert 3 < F(10, 2)
    for beta in (F(1, 3), F(1), F(888)):
        for r in (F(420001, 10000), F(96), F(1000)):
            k = beta*r
            c = 2*beta/(k-6*beta)
            assert c/(1-12*c) == 2*beta/(k-30*beta)
            assert 2 + 16*k/(k-30*beta) <= 58
    assert 2 + F(16*40, 40-30) > 58


def transport():
    # Uniform mass on six records. Two labels, three sites each.
    # A rational reward uses weight 1/2 for a unit move.
    p = list(product((0, 1), (-1, 0, 1)))
    f = [F(3), F(0), F(2), F(-2), F(-1), F(1)]
    def valid(i, j):
        return p[i][0] == p[j][0] and abs(p[i][1]-p[j][1]) <= 1

    def reward(i, j):
        return (f[i]-f[j])**2/2 if valid(i, j) else F(0)

    best = constrained = F(0)
    for perm in permutations(range(6)):
        r = sum(reward(i, j) for i, j in enumerate(perm))
        best = max(best, r)
        if all(valid(i, j) for i, j in enumerate(perm)):
            constrained = max(constrained, r)
    # Optimal dual for these two three-vertex paths.
    dual = [F(0), F(9, 2), F(0), F(0), F(2), F(0)]
    assert best == constrained == 2*sum(dual)
    assert all(dual[i]+dual[j] >= reward(i, j)
               for i, j in product(range(6), repeat=2))
    # Failing to condition on the label changes the optimum.
    assert (f[0]-f[3])**2/2 > dual[0]+dual[3]


if __name__ == "__main__":
    constants()
    transport()
    print("Supersolution, covariance constants, coupling and dual checks passed.")
