"""Exact latent tests for GE306. No Wilson data and no spin quadrature."""
from fractions import Fraction as Q


def excursion(m, start):
    # Integer weights, with positions a,0,1,...,m indexed by 0,1,2,...,m+1.
    e, z = m**4, m**16
    masses = [e] + [4**i for i in range(m+1)]
    total = sum(masses)
    edges = [(i+1, i+2, 4*e*e, e*e) for i in range(m)]
    edges += [(0, 1, 16, 16*e), (0, 2, 4, e)]
    denom = 16*e*e
    outgoing = [0] * len(masses)
    for i,j,u,v in edges:
        assert masses[i]*u == masses[j]*v
        outgoing[i] += u
        outgoing[j] += v
    assert 2*max(outgoing) <= denom
    a = [int(i == start) for i in range(len(masses))]
    # Propagate the exact uncompressed latent K. The omitted posterior errors
    # and hemisphere errors are bounded separately in the argument.
    for _ in range(m):
        b = [x*(denom-u) for x,u in zip(a,outgoing)]
        for i,j,u,v in edges:
            b[j] += a[i]*u
            b[i] += a[j]*v
        assert sum(b) == denom*sum(a)
        mass = sum(b)
        a = [x*total*(z-1) + mass*y for x,y in zip(b,masses)]
        assert sum(a) == mass*z*total
    band = [i+1 for i in range(m+1) if m <= 10*i and 3*i <= m]
    return Q(sum(a[i] for i in band), sum(a)), Q(sum(masses[i] for i in band),total)


def main():
    for m in (32, 64, 128):
        quiet, mass = excursion(m,0)
        gate, mass2 = excursion(m,1)
        assert mass == mass2
        p = Q(1,1+m**4)
        hit = p*gate+(1-p)*quiet
        # Direct conditional joint table. Independence would give zero.
        table = [[(1-p)*(1-quiet),(1-p)*quiet],[p*(1-gate),p*gate]]
        det = table[0][0]*table[1][1]-table[0][1]*table[1][0]
        r2 = det**2/(p*(1-p)*hit*(1-hit))
        assert quiet < p/m and gate > Q(1,2) and r2 > Q(1,2)
        assert mass*(1+m**4) < p
        # Break the link from the source to the gate but keep both margins.
        control = [[(1-p)*(1-hit),(1-p)*hit],[p*(1-hit),p*hit]]
        assert [sum(row) for row in control] == [sum(row) for row in table]
        assert [sum(col) for col in zip(*control)] == [sum(col) for col in zip(*table)]
        assert control[0][0]*control[1][1] == control[0][1]*control[1][0]
        if m == 128:
            assert r2 > Q(9,10)
    print("GE306 detailed balance, excursions, stationary dilution and conditional bit")


if __name__ == "__main__":
    main()
