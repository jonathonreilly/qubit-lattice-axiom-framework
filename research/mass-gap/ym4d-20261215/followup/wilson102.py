"""WS102. Exact finite algebra and geometry. Standard library, assertions on."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def average(entries, f):
    return sum(w*f(x) for x, w in entries)/sum(w for _, w in entries)


def covariance(entries, f, g):
    return average(entries, lambda x: f(x)*g(x))-average(entries, f)*average(entries, g)


def masks_and_score():
    # Three binary latent entries, three independent noisy readings and
    # one additional retained sign reading with an exponential-family score.
    # The score calculations require no continuous-law quadrature.
    signs = (-1, 1)
    table = []
    for a, b, c in product(signs, repeat=3):
        for y in product(signs, repeat=3):
            base = 21 + 3*a*b + 2*b*c + 5*c*a + a*b*c + 2*a
            weight = Q(base*prod(5 + i*d*z for i, d, z in zip((1, 2, 3), (a,b,c), y)))
            # Gaussian log-likelihood exp(z b) at z=log(2), up to a constant.
            table.append(((a, b, c, y), weight*(4 if b == 1 else 1)))
    all_mask = frozenset(range(3))
    losses = {}
    for size in range(4):
        for sub in combinations(range(3), size):
            E = frozenset(sub)
            grouped = defaultdict(list)
            for row, weight in table:
                grouped[tuple(row[3][j] for j in sub)].append((row, weight))
            loss = Q(0)
            for values in grouped.values():
                by_full = defaultdict(list)
                for row, weight in values:
                    by_full[row[3]].append((row, weight))
                a = lambda r: r[0]
                b = lambda r: r[1]
                local = []
                for block in by_full.values():
                    local.append(((average(block, a), average(block, b),
                                   covariance(block, a, b)), sum(w for _,w in block)))
                D = covariance(local, a, a)
                K = covariance(local, b, b)
                J = covariance(local, a, b)
                inner = average(local, lambda r: r[2])
                assert covariance(values, a, b) == inner + J
                assert J*J <= K*D
                if not sub:
                    assert J != 0 and inner != 0
                    assert J != inner + J and inner != inner + J
                    # Direct derivative in exponential tilt exp(z b):
                    plus = sum(w for r,w in values if b(r)==1)
                    minus = sum(w for r,w in values if b(r)==-1)
                    fplus = sum(w*a(r) for r,w in values if b(r)==1)
                    fminus = sum(w*a(r) for r,w in values if b(r)==-1)
                    slope = 2*(fplus*minus-fminus*plus)/(plus+minus)**2
                    assert slope == inner + J
                    print("Covariance split", slope, "=", inner, "+", J)
                loss += D*sum(w for _,w in values)
            losses[E] = loss/sum(w for _,w in table)
    assert losses[all_mask] == 0
    # Expand the omission polynomial in monomials, then compare its
    # derivative against the expected sum over retained pivotal readings.
    coeff = [Q(0)]*4
    for E, value in losses.items():
        for j in range(len(E)+1):
            coeff[3-len(E)+j] += (-1)**j * comb(len(E), j)*value
    p = Q(2,5)
    derivative = sum(k*coeff[k]*p**(k-1) for k in (1,2,3))
    pivotal = sum(p**(3-len(E))*(1-p)**len(E)
                  *sum(losses[E-{i}]-value for i in E)
                  for E, value in losses.items())
    intact = sum(losses[all_mask-{i}] for i in all_mask)
    assert derivative > 0 and (1-p)*derivative == pivotal
    assert derivative != pivotal and derivative != intact
    print("Omission polynomial slope", derivative, "intact slope", intact)


def geometry():
    # Remove exactly two joining time layers. Check remaining product
    # variables against the incidence matrix in the heat-bath argument.
    shape = (8,8,8,6)
    vertices = product(*(range(k) for k in shape))
    def step(x, i):
        return x[:i]+((x[i]+1) % shape[i],)+x[i+1:]
    def pinned(link):
        x, i = link
        return i==3 and x[3] in (0,shape[3]//2)
    sizes = Counter()
    rows = Counter()
    for x in vertices:
        for i,j in combinations(range(4),2):
            q = {(x,i), (step(x,i),j), (step(x,j),i), (x,j)}
            active = {e for e in q if not pinned(e)}
            sizes[len(active)] += 1
            for e in active:
                rows[e] += len(active)-1
            if len(active)==2:
                assert j==3 and active == {(x,i), (step(x,3),i)}
    assert len(rows)==(4*shape[3]-2)*prod(shape[:3])
    assert set(sizes)=={2,4} and sizes[2]==6*prod(shape[:3])
    assert max(rows.values())==18 and min(rows.values())==16
    print("Face arities", sorted(sizes.items()), "row sums", sorted(Counter(rows.values()).items()))
    # Exact saturation of the range-ratio variation bound at reciprocal
    # endpoints. A factor of two missing from the exponent fails here.
    for q in (Q(5,4),Q(2),Q(3)):
        mass=1/(1+q*q)
        tv=mass*(q*q-1)
        assert tv==(q*q-1)/(q*q+1) and tv>(q-1)/(q+1)


def weight_control():
    # Detection of the ambiguity event in a finite sign posterior.
    # A noiseless extra sign makes the posterior covariance exactly rank one.
    m = 10
    q = Q(4,5)
    data = []
    for k in range(m+1):
        pos=q**k*(1-q)**(m-k)
        neg=q**(m-k)*(1-q)**k
        D=4*pos*neg/(pos+neg)**2
        mass=comb(m,k)*(pos+neg)/2
        data.append((D,mass))
    assert sum(w for _,w in data)==1
    unweighted=average(data,lambda d:m*d)
    weighted=average(data,lambda d:m*d*d)/average(data,lambda d:d)
    assert 0<unweighted<weighted<m
    assert max(d for d,_ in data)==1
    print("Weighted exceeds unweighted", weighted>unweighted, "max response", m)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    masks_and_score()
    geometry()
    weight_control()
