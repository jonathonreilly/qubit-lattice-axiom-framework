"""SB320. Exact finite checks with counting measure. No Wilson estimates."""
from fractions import Fraction as Q
from itertools import product


def pairs(rho, perturb=Q(0)):
    """Two observed length-two connectors and the full intervening bridge."""
    states = range(2)
    o = Q(3, 5), Q(4, 5)

    def kernel(z, i, j):
        return (1 - z) * o[i] * o[j] + z * (i == j)

    def R(t, i, j):
        return kernel(rho**t, i, j)

    def path(z):
        weight = Q(1)
        for i, j in zip(z, z[1:]):
            weight *= R(1, i, j)
        return weight

    gamma = rho**6 + perturb
    assert 0 <= gamma < 1
    # C is the top-normalized entrywise root of a rational symmetric table.
    # t^2 = (1+rho^12)/(1+gamma^2) <= 1, 1-t <= perturb.
    if perturb:
        assert (1 - perturb)**2 * (1 + gamma**2) <= 1 + rho**12
        assert 3 * perturb <= (1 - rho**6) / 4
    C = {(i, j): kernel(gamma, i, j)
         for i, j in product(states, repeat=2)}
    assert sum(x*x for x in C.values()) == 1 + gamma**2
    # The discarded arms each have length two.  Retain three actual rows.
    strips = list(product(states, repeat=3))
    law = {}
    for i, j in product(states, repeat=2):
        for z in strips:
            law[i, j, z] = (R(2, i, z[0]) * path(z) * R(2, z[-1], j)
                            / R(6, i, j))
        assert sum(law[i, j, z] for z in strips) == 1
    for k in (0, 1, 3, 9):
        mid = {(i, j): kernel(gamma**k, i, j)
               for i, j in product(states, repeat=2)}
        tv = mass = Q(0)
        bad = False
        for z, w in product(strips, repeat=2):
            actual = sum(
                o[i] * C[i, j] * law[i, j, z] * mid[j, a]
                * C[a, b] * law[a, b, w] * o[b]
                for i, j, a, b in product(states, repeat=4))
            target = (o[z[0]] * path(z) * R(4 + 6*k, z[-1], w[0])
                      * path(w) * o[w[-1]])
            tv += abs(actual - target)
            mass += actual
            if k == 0:
                held = Q(0)
                for patch in strips:
                    conditional = (path((z[-1],) + patch + (w[0],))
                                   / R(4, z[-1], w[0]))
                    held += conditional
                    full = o[z[0]] * path(z + patch + w) * o[w[-1]]
                    # A stationary patch independent of the ends is wrong.
                    reset = o[patch[0]] * path(patch) * o[patch[-1]]
                    bad |= target * reset != full
                    assert target * conditional == full
                    if not perturb:
                        assert actual * conditional == full
                assert held == 1
        assert mass == 1
        if k == 0:
            assert bad == bool(rho)
        if not perturb:
            assert tv == 0
        else:
            # epsilon <= 3 perturb by scaling C and comparing its second level.
            # For Z_b <= 2 use sqrt(Z_b) <= 2.
            e = 3 * perturb
            assert 0 < tv <= (1+e)**2 * (6*e+(14+24*bool(k))*e/(1-rho**6))


def nonexact_pins():
    """A three-state example with an actual error in the quadrature."""
    states = (-1, 0, 1)
    rho, delta = Q(1, 2), Q(1, 4)

    def R(t, i, j):
        return Q(1, 3) + Q(1, 2) * rho**t * i * j

    def weight(i):
        return 1 + (delta if i else -2*delta)

    def mul(X, Y):
        return {(i, j): sum(X[i, u]*Y[u, j] for u in states)
                for i, j in product(states, repeat=2)}

    def make(t):
        return {(i, j): R(t, i, j) for i, j in product(states, repeat=2)}

    # The label top is sqrt(weight(i)/3) with eigenvalue one.
    assert sum(weight(i) for i in states) == 3
    assert all(sum(R(6, i, j) * weight(j) for j in states) == 1
               for i in states)
    W = {(i, j): weight(i) * (i == j) for i, j in product(states, repeat=2)}
    Q2, A, H = make(2), make(4), make(2)
    B = mul(mul(Q2, W), Q2)
    error = delta * rho**4
    gap = 1 - rho**6
    assert 0 < error <= gap/4
    G = B
    for k in range(17):
        truth = make(4 + 6*k)
        distance2 = sum((G[p] - truth[p])**2 for p in G)
        assert distance2 == (rho**(4+6*k)*((1+delta)**(k+1)-1))**2
        assert distance2 <= (12*error/gap)**2 * (1+rho**12)
        if k == 0:
            assert distance2 == error**2
        G = mul(mul(G, H), B)


if __name__ == "__main__":
    for rate in (Q(0), Q(3, 5), Q(99999, 100000)):
        pairs(rate)
    pairs(Q(3, 5), Q(1, 100000))
    nonexact_pins()
    print("SB320 exact fills, omitted waits, perturbed table, pin errors and reset control passed")


def midpoint(delta):
    rho = Q(1, 2)
    states = (-1, 0, 1)
    keys = list(product(states, repeat=2))

    def R(j, x, y):
        return Q(1, 3) + rho**j*x*y/2

    def weight(x):
        return 1 + (delta if x else -2*delta)

    def B(x, y):
        return sum(R(2, x, u) * weight(u) * R(2, u, y) for u in states)

    def multiply(A, C):
        return {(i, j): sum(A[i, k]*C[k, j] for k in states)
                for i, j in keys}

    def mean(K):
        return sum(K.values())/3

    L = {(i, j): R(1, i, j) for i, j in keys}
    hole = {(i, j): B(i, j) for i, j in keys}
    X = multiply(multiply(L, hole), L)
    assert all(sum(X[i, j] for j in states) == 1 for i in states)
    assert all(X[i, j] == R(6, i, j)+delta*rho**6*i*j/2 for i, j in keys)
    kernel = {pair: Q(0) for pair in keys}
    watched = [kernel.copy() for _ in range(6)]
    test, reversed_test = kernel.copy(), kernel.copy()

    def mark(path):
        return path[0]*path[4] - 2*path[2] + (path[3] == 0)

    for z in product(states, repeat=7):
        value = hole[z[1], z[5]] / R(4, z[1], z[5])
        for i in range(6):
            value *= L[z[i], z[i+1]]
        key = z[0], z[6]
        kernel[key] += value
        for i in range(6):
            if not z[i]:
                watched[i][key] += value
        test[key] += value*mark(z)
        reversed_test[key] += value*mark(z[::-1])
    assert kernel == X
    assert all(reversed_test[i, j] == test[j, i] for i, j in keys)
    gram = mean(multiply(reversed_test, test))
    assert gram == sum(sum(test[i, j] for j in states)**2
                       for i in states)/3 > 0

    a = 3*rho**4/2
    drop = 4*delta*a*a / (27*(1-a*a))
    means = [mean(K) for K in watched]
    assert means == [Q(1, 3)-drop*(i in (2, 3, 4)) for i in range(6)]
    pairs = []
    for i, K in enumerate(watched):
        periods, phase = divmod(i+8, 6)
        if periods == 2:
            K = multiply(K, X)
        joint = mean(multiply(K, watched[phase]))
        assert joint == means[i]*means[phase]
        pairs.append(joint)
    covariance = sum(pairs)/6 - (sum(means)/6)**2
    assert covariance == -drop**2/12
    assert (covariance < 0) == bool(delta)


if __name__ == "__main__":
    for bias in (Q(0), Q(1, 4), Q(1, 100000)):
        midpoint(bias)
    print("SB320 midpoint transfer, reflected Gram and random-phase failure passed")


def ratios():
    states = (-1, 0, 1)
    pairs = list(product(states, repeat=2))
    rho, c, bias = Q(1, 2), Q(3, 2), Q(1, 400)
    b = bias*(1-rho**6)/(1-bias**2/c)
    w = {i: 1 + b*i/rho**3 for i in states}
    t = 1+b*bias/c
    assert min(w.values()) > 0 and t > 1

    def transition(n, i, j):
        return (1+c*rho**n*i*j)/3

    def weighted(n, i, j):
        return sum(transition(n, i, r)*w[r]*transition(n, r, j)
                   for r in states)

    # psi(i)psi(j) is rational for this deliberately biased list.
    def ends(i, j):
        return (1+bias*i)*(1+bias*j)/(3+2*bias**2)

    X = {(i, j): weighted(3, i, j)/t for i, j in pairs}
    assert sum(ends(i, i) for i in states) == 1
    assert all(sum(X[i, k]*ends(k, j) for k in states) == ends(i, j)
               for i, j in pairs)

    # Independent grouping by the two hole endpoints checks normalization.
    T, U = {}, {}
    for i, a, b0, j in product(states, repeat=4):
        outer = transition(1, i, a)*transition(1, b0, j)
        T[i, a, b0, j] = outer*transition(4, a, b0)
        U[i, a, b0, j] = outer*weighted(2, a, b0)/t
    assert all(sum(U[i, a, b0, j] for a, b0 in pairs) == X[i, j]
               for i, j in pairs)
    step = X
    for lag in range(1, 8):
        # Observe a second entire interval after an omitted run. The
        # stationary endpoint factors do not recur on the hidden chain.
        pi = sum(ends(i, j)*X[i, a]*step[a, b0]*X[b0, j]
                 for i, a, b0, j in product(states, repeat=4))
        assert pi == 1
        if lag in (1, 7):
            for v in ((0, 1, -1, 0), (1, 0, 0, -1)):
                for z in ((-1, 1, -1, 1), (0, 0, -1, 1)):
                    i, a, b0, x = v
                    y, d, e, j = z
                    true = T[v]*transition(6*lag, x, y)*T[z]/3
                    got = ends(i, j)*U[v]*step[x, y]*U[z]
                    ratio = (3*ends(i, j)*weighted(2, a, b0)/transition(4, a, b0)
                             * weighted(2, d, e)/transition(4, d, e)
                             * step[x, y]/transition(6*lag, x, y)/t**2)
                    assert got == ratio*true and got != ratio*true*t**2
                    assert 3*ends(i, j) != 1
        step = {(i, j): sum(step[i, k]*X[k, j] for k in states)
                for i, j in pairs}
    # An arbitrarily small absolute error does not control conditioning.
    rare = Q(1, 10**60)
    p, q = (1-rare, rare, 0), (1-rare, 0, rare)
    variation = sum(abs(a-b0) for a, b0 in zip(p, q))
    assert variation == 2*rare and variation/rare == 2


if __name__ == "__main__":
    ratios()
    print("SB320 conditional ratio, both normalization factors and rare-label control passed")


def complete_pin():
    states = (-1, 0, 1)
    rho = Q(1, 2)
    bias = Q(1, 400)
    b0 = bias*(1-rho**6)/(1-bias**2/Q(3, 2))
    t = 1+b0*bias/Q(3, 2)
    weights = [1+b0*i/rho**3 for i in states]
    def mat(j):
        return [[Q(1, 3)+rho**j*i*k/2 for k in states] for i in states]
    def mul(A, B):
        return [[sum(x*y for x, y in zip(row,col)) for col in zip(*B)]
                for row in A]
    def power(A, j):
        S = [[Q(i == k) for k in states] for i in states]
        for _ in range(j):
            S = mul(S, A)
        return S
    def trace(A):
        return sum(A[i][i] for i in range(3))
    def pin(A, B, i):
        return trace(B)*(A[i][i]/B[i][i])**2
    def cost(a, b):
        return max(a/b, b/a)
    weight = [[weights[j]*(i == j) for j in range(3)] for i in range(3)]
    V = mat(3)
    C = mul(mat(6), weight)
    X = [[x/t for x in row] for row in mul(mul(V, weight), V)]
    for k in (1, 2, 5, 13):
        U, W = power(X, k), power(X, 2*k)
        A, B = mat(6*k), mat(12*k)
        err = max(cost(a[i][i], b[i][i]) for a,b in [(U,A),(W,B)] for i in range(3))
        def value(k, i):
            return mul(mul(mul(V,weight),power(C,k-1)),V)[i][i]
        for i in range(3):
            surrogate = trace(power(C,2*k))*(value(k, i)/value(2*k, i))**2
            assert surrogate == pin(U,W,i)
            assert cost(surrogate,pin(A,B,i)) <= err**5
            assert surrogate != (value(k, i)/value(2*k, i))**2


if __name__ == "__main__":
    complete_pin()
    print("SB320 complete-pin matrix test and omission of the bulk trace passed")

