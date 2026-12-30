"""AH288. Exact finite controls. Run python3 -B -W error heat288.py."""
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial

cut = F(5, 8)
w = F(9, 25)


def geometry(n):
    permutations3 = list(permutations(range(3)))
    signs = list(product((1, -1), repeat=3))
    for k in product(range(n), repeat=3):
        own = all(2 * x % n == 0 for x in k)
        core_momentum = own and len(set(k)) == 1
        # Annihilators from generators, without listing every element.
        assert own == all(2 * x % n == 0 for x in k)
        assert core_momentum == (
            own and all((k[i] + k[(i + 1) % 3]) % n == 0 for i in range(3))
        )
        for q in product((0, 1), repeat=3):
            orbit = {
                (tuple(s[j] * k[p[j]] % n for j in range(3)),
                 tuple(q[i] for i in p))
                for p in permutations3 for s in signs
            }
            if not own:
                assert len(orbit) >= 6
            elif not core_momentum or len(set(q)) > 1:
                assert len(orbit) >= 3
            else:
                assert len(orbit) == 1 and sum(q) in (0, 3)


def scalar():
    assert F(3, 36) < F(30, 101)**2
    assert w**2 >= F(1, 8)
    # y = 1/sqrt(54), w = 1/sqrt(8), so 6wy = sqrt(1/12).
    # Test (1+1/72)/(1+sqrt(1/12))^2 < 5/8 by squaring.
    assert F(1, 12) > ((F(73, 72)/cut - F(13, 12))/2)**2
    # A single orbit fails if its weight is too sharply reduced.
    y = F(7, 50)
    assert 6*y*y > F(1, 9)
    assert (1+6*(y/4)**2)/(1+6*y/4)**2 > cut
    assert (1+6*(y*w)**2)/(1+6*y*w)**2 < cut

    # U_B, U_C are per singleton, V per doubleton, W the exceptional sum.
    # Keep a W that can be paid for only by moving singletons.
    for u, v, j, z in product(range(4), repeat=4):
        ub, uc, vb, W = (F(i, 20) for i in (u, v, j, z))
        if W > ub + uc:
            continue
        B, C = 3*ub + 3*vb + W, 3*uc
        FB, FC = 3*ub**2 + 3*vb**2 + W**2, 6*(uc/2)**2
        assert FB <= B**2/3 + 2*B*C/9
        b = B/2 + w*C
        assert FB + FC <= 4*b*b/3
        assert FB/4 + w*w*FC <= b*b/3
        for i in range(11):
            a = F(i, 30)
            if (1+a*a+FB/4+w*w*FC)/(1+a+b)**2 >= cut:
                assert a*a+FB+FC <= F(1, 9)
    # A lone unpaired 111 with no singletons defeats the comparison.
    W = F(1, 2)
    assert (1+(W/2)**2)/(1+W/2)**2 > cut and W**2 > F(1, 9)
    # In one-flip alternative, each doubleton and 111 is capped by U.
    for U in range(6):
        for V, H in product(range(U+1), repeat=2):
            assert 3*U*U + 3*V*V + H*H <= (2*U+V)**2


def walk(y):
    # Independent direct Fourier enumeration on the size-four quotient.
    labels = list(product(range(4), repeat=3))
    ys = [y**sum((0,1,2,1)[i] for i in k) for k in labels]
    def weight(k):
        if any(x % 2 for x in k):
            return w
        return F(1) if len(set(k)) == 1 else F(1,2)
    zs = [weight(k)*u for k, u in zip(labels, ys)]
    s = (1+y)**6
    b = (1+y*y)**3
    a = 1+y**6
    assert sum(ys) == s
    assert sum(zs) == a + (b-a)/2 + w*(s-b)
    def purity(values):
        return sum(i*i for i in values) / sum(values)**2
    return purity(ys), purity(zs), sum(i*i for i in ys)-1


def crossing():
    # A strictly positive symmetric K. Enumerate the endpoint experiment.
    K = ((F(6), F(2), F(1)), (F(2), F(3), F(1)), (F(1), F(1), F(2)))
    fi = range(3)
    K2 = [[sum(K[i][j]*K[j][k] for j in fi) for k in fi] for i in fi]
    tr2 = sum(K2[i][i] for i in fi)
    tr4 = sum(K2[i][j]**2 for i, j in product(fi, repeat=2))
    cross, wrong = F(0), F(0)
    for x,u,y,v in product(fi, repeat=4):
        first = K[x][u]*K[y][v]
        second = K[x][v]*K[y][u]
        p = first**2/tr2**2
        cross += p*second/(first+second)
        wrong += p*second**2/(first**2+second**2)
    assert 2*cross == tr4/tr2**2 and wrong < cross


def controls():
    raw, filtered, excess = walk(F(9, 100))
    assert raw < cut < filtered and excess < F(1, 9)
    assert walk(F(999, 1000))[1] < cut
    # Core bit with arbitrary stationary mass.
    for p in (F(1, 2), F(1, 10**60)):
        for z in (F(1, 4), F(1, 3), F(99, 100), F(1)):
            T = [[z*(i==j) + (1-z)*(p if j else 1-p) for j in range(2)]
                 for i in range(2)]
            s = sum(T[i][i] for i in range(2))
            d = sum(T[i][j]*T[j][i] for i,j in product(range(2), repeat=2))
            assert d/s**2 == (1+z**2)/(1+z)**2
            assert (d/s**2 >= cut) == (z <= F(1, 3))
    assert ((1+F(1,16))/(1+F(1,4))**2)**2 < cut
    # pi < 22/7 and 1/sqrt(8)>1/3. Bound the exponential by a geometric tail.
    x = F(22,7)
    exp_upper = sum(x**i/factorial(i) for i in range(11))
    exp_upper += x**11 / factorial(11) / (1-x/12)
    assert exp_upper < 27
    print("walk unfiltered, filtered, full excess", raw, filtered, excess)


if __name__ == "__main__":
    for size in (4, 8):
        geometry(size)
    scalar()
    crossing()
    controls()
    print("AH288 orbit, charge, purity, assignment and adverse controls passed")
