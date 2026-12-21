"""Finite identities for TM144. No Wilson scaling assertion is tested."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def kernel(w, r, d):
    # w is an exact rational unit vector. The nonconstant level is r.
    z = r**d
    return [[(1-z)*wi*wj + z*(i == k) for k, wj in enumerate(w)]
            for i, wi in enumerate(w)]


def assignment():
    # Four blocks, three states each. Sum their labels by disjoint cases.
    # Coincident labels support all words, distinct labels only even words.
    r = Q(3, 5)
    ds = 1, 2, 1, 2
    t = sum(ds)
    ks = [[[r**d*(a == b)+(1-r**d)/3 for b in range(3)] for a in range(3)] for d in ds]
    lc = list(product(range(3), repeat=2))
    ne = no = m2 = bias_abs = estimate = Q(0)
    bit_weights = {bits: 0 for bits in product((0, 1), repeat=len(ds))}
    for rows in product(lc, repeat=len(ds)):
        local = []
        for k, x, y in zip(ks, rows, rows[1:]+rows[:1]):
            local.append((k[x[0]][y[0]]*k[x[1]][y[1]],
                          k[x[0]][y[1]]*k[x[1]][y[0]]))
        total = prod(a+b for a, b in local)
        diff = prod(a-b for a, b in local)
        even, odd = (total+diff)/2, (total-diff)/2
        for bits in bit_weights:
            bit_weights[bits] += prod(row[i] for i, row in zip(bits, local))
        u = 4*odd/even
        # Equal magnetic label, sum four possibilities.
        ne += 4*even
        no += 4*odd
        estimate += 4*even*u
        m2 += 4*even*u*u
        bias_abs += 4*abs(diff)
    y = r**t
    for bits, mass in bit_weights.items():
        assert mass == (1+2*y*y if sum(bits) % 2 else (1+2*y)**2)
    # Distinct ordered labels. For each even word there are 4*3 choices.
    distinct = 2**(len(ds)-1)*12*(1+2*y)**2
    ne += distinct
    bias_abs += distinct
    S = (1+2*y*y)/(1+2*y)**2
    assert estimate/ne == S
    assert (ne-no)/(ne+no) == (4-S)/(4+S)
    assert bias_abs > ne-no
    assert m2/ne > S*S
    assert estimate/(ne-distinct) == 4*S
    for subset in product((0, 1), repeat=len(ds)):
        if all(subset):
            continue
        ne0 = no0 = 0
        for bits, mass in bit_weights.items():
            if any(a and b for a, b in zip(subset, bits)):
                continue
            if sum(bits) % 2:
                no0 += 4*mass
            else:
                ne0 += 16*mass
        assert ne0/ne == no0/no == Q(1, 2**sum(subset))
    print("long purity", S, "absolute bias exceeds signed bias", bias_abs > ne-no)


def seams():
    # Retained long half and complementary average over eight commuting flips.
    group = range(8)
    k = [prod((Q(1, 5), Q(1, 3), Q(1, 2))[j]
              for j in range(3) if u & (1 << j)) for u in group]
    J = sum(k)/8
    Z = 8*sum(x*x for x in k)
    Z0 = 64*J*J
    assert 1 <= Z/Z0 <= 8
    m1 = m2 = Q(0)
    for a, b in product(group, repeat=2):
        K = k[a ^ b]
        assert sum(k[a ^ b ^ g] for g in group)/8 == J
        d = (Z/Z0)*J/K
        m1 += d*K*K/Z
        m2 += d*d*K*K/Z
    assert m1 == 1 and m2 == Z/Z0 and m2*m2 <= 64
    # Use a positive Taylor lower for the exponential in WP144 (2).
    term = partial = Q(1)
    for i in range(1, 45):
        term *= Q(63**3, 20000*i)
        partial += term
    assert 8/partial < Q(3, 100000)
    print("long half second moment", m2, "independent pair", m2*m2)


def hidden():
    for h in (2, 10, 10**6):
        w = Q(h*h-1, h*h+1), Q(2*h, h*h+1)
        assert sum(x*x for x in w) == 1
        for r, d in ((Q(1, 4), 3), (Q(9999, 10000), 2)):
            K = kernel(w, r, d)
            p = [[w[i]*K[i][j]*w[j] for j in range(2)] for i in range(2)]
            assert sum(map(sum, p)) == 1
            assert sum(p[i][j]**2/(w[i]*w[j])**2
                       for i, j in product(range(2), repeat=2)) == 1+r**(2*d)
            a = sum(p[i][i] for i in range(2))
            b = sum(x**4 for x in w)
            assert a*a/b <= 1+r**(2*d)
            z = r**(2*d)
            S = (1+z*z)/(1+z)**2
            assert (S >= Q(50175, 100000)) == (r < Q(1, 2))
    print("rare mass", w[1]**2, "projected squared ratio verified")


def products():
    # On separate and joined loops, exact moments of a single score.
    t, d = 12, 2
    K = lambda j: ((1+Q(1, 2)**j)/2, (1-Q(1, 2)**j)/2)
    s = Q(1, 2)
    for joined in (False, True):
        M = Q(0)
        law = {i: Q(0) for i in (-1, 0, 1)}
        for a, b, c, e in product((0, 1), repeat=4):
            mass = K(d)[a ^ b]*K(d)[c ^ e]
            if joined:
                mass *= K(t-d)[b ^ c]*K(t-d)[e ^ a]
            else:
                mass *= K(t-d)[b ^ a]*K(t-d)[e ^ c]
            # Score with binary values. Sign-valued score is four times this.
            law[(a-c)*(b-e)] += mass
            M += mass
        for i in law:
            law[i] /= M
        corr = lambda h, lag: (s**lag+s**(h-lag))/(1+s**h)
        expected = corr(2*t, d)-corr(2*t, t-d) if joined else corr(t, d)
        assert 2*(law[1]-law[-1]) == expected > 0
        # A rational exponential Markov bound for a wrong score.
        moment = sum(p*Q(5, 4)**(-x) for x, p in law.items())
        assert moment < 1
        assert moment**2000 < Q(1, 100000)
    assert ((1+s**(2*t))/(1+s**t)**2)**100 > Q(9, 10)
    print("false short matching probability below 1/100000 on 2000 bits")


def filters():
    for j in range(1, 15):
        P = lambda x: sum(comb(j, a)*x**a*(1-x)**(j-a)
                          for a in range((j+1)//2, j+1))
        v = [P(Q(a, 64)) for a in range(65)]
        assert v[0] == 0 and v[-1] == 1 and v == sorted(v)
        assert v[32] >= Q(1, 2)
        # Build the stride-one Laurent polynomial P_j((2-z-1/z)/4).
        def convolve(A, B):
            c = [Q(0)]*(len(A)+len(B)-1)
            for i, x in enumerate(A):
                for k, y in enumerate(B):
                    c[i+k] += x*y
            return c
        coeff = [Q(0)]*(2*j+1)
        for a in range((j+1)//2, j+1):
            term = [Q(comb(j, a))]
            for k in range(j):
                b = Q(-1 if k < a else 1, 4)
                term = convolve(term, (b, Q(1, 2), b))
            coeff = [c+x for c, x in zip(coeff, term)]
        assert sum(map(abs, coeff)) <= 2**j
        for order in range(2*((j+1)//2)):
            assert sum(c*(k-j)**order for k, c in enumerate(coeff)) == 0
    # A nested rational projection model for the covariance comparison.
    # Curl vectors in this test are the differences on a three-cycle.
    for x in product(range(-2, 3), repeat=3):
        mean = Q(sum(x), 3)
        u = Q(x[0]-x[1], 2)
        a = tuple(z-mean for z in x)
        b = u, -u, Q(0)
        assert sum((i-k)**2 for i, k in zip(a, b)) == sum(i*i for i in a)-2*u*u
    print("binomial filter, vanishing moments and nested projections verified")


if __name__ == "__main__":
    assignment()
    seams()
    hidden()
    products()
    filters()
