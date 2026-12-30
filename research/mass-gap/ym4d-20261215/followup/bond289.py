"""Finite rational controls for BD289. No Wilson spectral lower is computed."""
from fractions import Fraction as F
from itertools import product
from math import comb


def gauss_predictions():
    # Infer moments directly from the two-row law with ambient bridge noise.
    for q, beta in product([F(1, 16), F(1, 2), F(23, 24)], [F(1), F(17, 3)]):
        variance = q / (beta * (1 - q*q))
        for t in [F(i, 16) for i in range(9)]:
            a, b = 1-t, t
            v = variance * (a*a+b*b+2*a*b*q) + a*b/beta
            cross = variance * (a + b*q)
            h = cross**2 / (variance*v)
            dv = variance * 2*(b-a)*(1-q) + (1-2*t)/beta
            dh = h * (2*variance*(q-1)/cross - dv/v)
            # Hermite prediction Gram and gradient, tested for multiple levels.
            for k in [1, 2, 5, 13]:
                gram = h**k
                derivative = k*h**(k-1)*dh
                gradient = k*gram/v
                assert beta*derivative == -gradient
                if t == 0:
                    assert gram == 1
                if t == F(1, 2):
                    assert gram == q**k
                    assert variance*q == cross**2/v
            # Log derivative of the factored primitive for the first cost.
            assert (1-q)/(q+(1-q)*t) + (1-q)/(1-(1-q)*t) == 1/(beta*v)
            if t == F(1, 4):
                # Delete the independent bridge noise.
                wrong = cross**2 / (variance*(v-a*b/beta))
                assert wrong != h
            for c in [F(1, 7), F(1), F(2)]:
                product_cost = (a*a+b*b+c*a*b)/v
                assert product_cost == (1-(2-c)*t*(1-t))/v
                assert product_cost >= min(c, 1/q-1)*beta


def partial_sums():
    # Product spectral comparison need not hold at the second index separately.
    x, y = [3, 3, 8, 10], [1, 5, 6, 11]
    assert x[1] < y[1]
    for v in [F(i, 4) for i in range(57)]:
        def ramp(row):
            measured = sum(max(v-z, 0) for z in row)
            assert measured == max(k*v-sum(row[:k]) for k in range(len(row)+1))
            return measured
        assert ramp(x) <= ramp(y)
    for r in [F(1, 2), F(9, 10), F(999, 1000)]:
        assert sum(r**i for i in x) <= sum(r**i for i in y)
    assert sum(F(1, 2)**i for i in [0, 3, 8, 10]) > sum(F(1, 2)**i for i in y)


def joint_invariants():
    # Swap two points. The positive pair heat has even weight one and odd r.
    # Gaussian Hermites under simultaneous sign reversal split by degree.
    for n, r, u in product([1, 4, 8], [F(1, 4), F(3, 5)], [F(1, 3), F(5, 8)]):
        terms = [comb(n+d-1, d)*u**d for d in range(19)]
        joint = sum(value*(r if d%2 else 1) for d, value in enumerate(terms))
        full, twisted = sum(terms), sum((-1)**d*t for d, t in enumerate(terms))
        assert joint == ((1+r)*full + (1-r)*twisted)/2
        assert sum(terms[::2]) < joint <= full < (1-u)**(-n)
        # A signed pair operator whose twisted trace is negative fails the bound.
        assert ((1+1/r)*full + (1-1/r)*twisted)/2 > full


def changed_endpoints():
    # The symmetric two-point transfer has vacuum squared masses pi.
    q = F(3, 4)
    pi = (F(1, 7), F(6, 7))
    p = [[q*(i == k)+(1-q)*pi[k] for k in range(2)] for i in range(2)]
    # Actual period-two row marginal by summing closed paths.
    circles = [sum(p[i][k]*p[k][i] for k in range(2)) for i in range(2)]
    prob = [z/sum(circles) for z in circles]
    assert sum(circles) == 1 + q*q
    u = [F(1), F(1, 2)]  # h / vacuum, up to a common scale
    norm = sum(pi[i]*u[i]**2 for i in range(2))
    assert prob == [pi[i]*u[i]**2/norm for i in range(2)]
    weights = [1/(1+q*q), q*q/(1+q*q)]
    phi_sq = [pi, pi[::-1]]
    ratio = [sum(p[i][k]*u[k] for k in range(2))/u[i] for i in range(2)]
    diag = [sum(v*z for v, z in zip(row, ratio)) for row in phi_sq]
    pair = [[pi[i]*p[i][k]*u[i]*u[k]/norm for k in range(2)] for i in range(2)]
    mass = sum(map(sum, pair))
    assert sum(w*(z-1) for w, z in zip(weights, diag)) == mass-1 < 0
    assert diag[0] > 1  # no termwise removal of the initial Gram
    assert sum(pair[0])/mass != prob[0]  # not the circular pair marginal
    assert sum(w*(z-1) for w, z in zip(weights[::-1], diag)) != mass-1
    # Normalizing the pair prematurely changes the midpoint Gram.
    for i, eigen in enumerate([F(1), q]):
        f = ([F(1), F(1)] if i == 0 else [F(6), F(-1)])
        size = sum(a*b*b for a, b in zip(pi, f))
        cross = sum(pair[x][y]*f[x]*f[y]*norm/(u[x]*u[y]*size)
                    for x, y in product(range(2), repeat=2))
        assert cross == eigen and cross/mass != eigen



def periodic_frequencies():
    for q,beta,j in product([F(1,15),F(1,3),F(999,1000)], [F(1),F(17,4)], [2,3,40]):
        v = q/(beta*(1-q*q))
        vj = v*(1+q**j)/(1-q**j)
        diag = beta/q + (1/vj-1/v)/2
        slow = beta*(1/q-1)*(1-q**(j+1))/(1+q**j)
        assert diag-beta == slow and diag+beta >= 2*beta
        assert 0 < slow < beta*(1/q-1)
        levels = [q,q*q,q**5]
        J = sum(x**j for x in levels)
        assert sum((x**j/J) * x**(1-j) for x in levels) == sum(levels)/J
        assert J >= q**j
        assert J/(1+J) < 1

def crowded_period():
    # Literal finite matrix powers at N=4 leaves, plus exact inequalities
    # for the growing N=m**8 controls. Squared ratios avoid radicals.
    m, n = 4, 4
    b = F(1, 2*m*m)
    d, q = 1-b, 1-F(1, m)
    a = q + (d-q)/n
    rows = [[d]+[b/2]*n]
    for i in range(n):
        rows.append([b/2]+[q*(i == k)+(d-q)/n for k in range(n)])
    z = (d-q)/(n*q+d-q)
    y = b*b/(d*(d-q))
    assert a*z == rows[1][2]
    assert a*d*y*z == rows[0][1]**2
    power = rows
    for j in range(1, 10):
        diag = [power[i][i] for i in range(n+1)]
        assert sum(diag) == 1+(d-b)**j+(n-1)*q**j
        assert n*diag[1]/diag[0] == 1+2*(n-1)*q**j/(1+(d-b)**j)
        assert n*diag[1]/diag[0] != 1
        power = [[sum(x*y for x, y in zip(row, col)) for col in rows]
                 for row in power]
    for m in [4, 8, 16, 32, 64]:
        n, j = m**8, 2*m
        b = F(1, 2*m*m)
        d, q = 1-b, 1-F(1, m)
        u2 = 1+2*(n-1)*q**j/(1+(d-b)**j)
        assert b*b*u2 > d*d
        assert (d-b)**m > (q/d)**m
        assert q/d < 1-F(1, 2*m)


def angular_constants():
    # Worst conditional modulus and the two-by-two trace/determinant bound.
    assert 18 < F(9, 2)**2
    assert (3+2*F(9, 2))/24 <= F(1, 2)
    for u in [F(1, 3), F(1, 8), F(1, 101)]:
        for modulus_squared in [F(0), F(1, 16), F(1, 4)]:
            determinant = u*(1-u)*(1-modulus_squared)
            assert determinant >= u/2
        assert u*(1-u)*(1-F(9, 10)) < u/2
    assert 2 * 24**2 == 1152 and F(2304, 4608) == F(1, 2)




if __name__ == "__main__":
    gauss_predictions()
    partial_sums()
    joint_invariants()
    changed_endpoints()
    periodic_frequencies()
    crowded_period()
    angular_constants()
    print("BD289 rational prediction, ordering, gauge and thermal endpoint controls passed")
