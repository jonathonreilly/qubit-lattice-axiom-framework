"""CR114 finite controls. Python 3, standard library, no simulation."""
from fractions import Fraction as Fr
from math import e, log, sqrt
from itertools import product


def split(probs):
    """Exact predictive probabilities for every positive-mass prefix."""
    masses = {}
    for word, weight in probs.items():
        for i in range(len(word) + 1):
            prefix = word[:i]
            masses[prefix] = masses.get(prefix, 0) + weight
    return {v: tuple(Fr(masses.get(v + (j,), 0), weight) for j in (0, 1))
            for v, weight in masses.items() if weight and len(v) < len(word)}


def contrasts(p, q):
    return sum(((x-y)**2 / (2*(x+y)) if x+y else Fr(0))
               for x, y in zip(p, q))


def trigger(n, a):
    # Build from support words, without using the predictor formula in §3.
    blank = (0,) * n
    units = [tuple(int(i == y) for i in range(n)) for y in range(n)]
    laws = [{blank+y: 1-a, y+y: a} for y in units]
    marginal = {z: w/n for law in laws for z, w in law.items()}
    p = split(marginal)
    cost = []
    for y, law in zip(units, laws):
        q, z = split(law), y+y
        d = sum(contrasts(p[z[:i]], q[z[:i]]) for i in range(2*n))
        assert d <= 3*a
        j = y.index(1)
        assert p[z[:j]][1] == a/(n-j*a)
        assert q[z[:j]][1] == a
        cost.append(d)
    assert sum(w for z, w in marginal.items() if any(z[:n])) == a
    # The observed squared score at a trigger can be large versus its cost.
    assert ((a-a/n)/(a+a/n))**2 > max(cost)
    print(f"n={n} a={a} maximum trigger contrast {float(max(cost)):.8f}")


def positive_circle():
    # n=2, trigger probability 9/25. Integer scaling cancels in all laws.
    words = list(product((0,1), repeat=4))
    n = len(words)
    factors = []
    for y in [(1,0), (0,1)]:
        factors.append({(0,0)+y: 4, y+y: 3})
    t = [[1 + 1000*sum(u.get(i,0)*u.get(j,0) for u in factors)
          for j in words] for i in words]
    t2 = [[sum(a*b for a,b in zip(u,v)) for v in t] for u in t]
    joint = {x: {z:v*v for z,v in zip(words,row)} for x,row in zip(words,t2)}
    marg = {x: sum(row.values()) for x,row in joint.items()}
    total = sum(marg.values())
    # Nontrivial two-dimensional span of the constant and the sum of factors.
    top = (25000+n+sqrt((25000-n)**2+4*1000*2*7**2))/2
    g = log(total/top**4)
    assert g >= log(2)/2
    p = split(marg)
    cand_mass = Fr()
    arith_2 = Fr()
    harm_2 = Fr()
    wrong_law = Fr()
    affinity = 0.
    for x,row in joint.items():
        q = split(row)
        r_mass = Fr()
        for z, weight in row.items():
            raw, r = Fr(marg[x],total), Fr(marg[x],total)
            yy, rr, costs = Fr(1), Fr(1), Fr(0)
            for i,j in enumerate(z):
                v = z[:i]
                d = contrasts(p[v], q[v])
                m = (p[v][j]+q[v][j])/2
                post = q[v][j]/(2*m)
                race_success = 2*post*(1-post)
                raw *= m
                r *= 2*m*race_success/(1-d)
                yy *= 1-((p[v][j]-q[v][j])/(2*m))**2
                rr *= 1-d
                costs += d
            arith_2 += raw*yy
            harm_2 += r*rr
            wrong_law += Fr(weight,total)*rr
            r_mass += r
            affinity += sqrt(weight*marg[x]*marg[z]/total**3)
            if any(z[:2]) and costs <= 4*Fr(9,25):
                cand_mass += Fr(weight,total)
        assert r_mass == Fr(marg[x],total)
    assert arith_2 == harm_2
    assert wrong_law != harm_2
    assert cand_mass >= Fr(9,50)
    assert e**(-3*g) <= affinity**2 <= float(harm_2) <= affinity <= e**(-g/2)
    print(f"B=4 log heat {g:.8f} harmonic read {float(harm_2):.8f}"
          f" wrong-law read {float(wrong_law):.8f}")


def batches():
    # Enumerate all accepted signs. Check second moments and the reuse bias.
    for size in (1, 2, 4):
        for p in (Fr(1,2), Fr(1,6), Fr(2,3), Fr(99,100)):
            batch = []
            for u in product((0,1),repeat=size):
                j = sum(u)
                batch.append((Fr(2*j-size,size),p**j*(1-p)**(size-j)))
            m1 = sum((1-a*b)*r*s for a,r in batch for b,s in batch)
            m2 = sum((1-a*b)**2*r*s for a,r in batch for b,s in batch)
            same = sum((1-a*a)*r for a,r in batch)
            assert m1 == 4*p*(1-p)
            assert m2 <= (1+Fr(1,size**2))*m1
            assert same == m1*(1-Fr(1,size)) < m1
    print("Independent sign moments and same-batch bias verified by enumeration.")


if __name__ == "__main__":
    for n, a in [(8,Fr(1,16)),(16,Fr(1,32)),(40,Fr(1,100))]:
        trigger(n,a)
    positive_circle()
    batches()
