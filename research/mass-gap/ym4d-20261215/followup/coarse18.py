"""Same-lineage finite rational diagnostics of coarse18; not continuum tests."""
from fractions import Fraction as Q
from itertools import combinations, product


def finite_cosine_sum_checks():
    # Rational cosines on the D=4,6 time grids.
    cases = {4: [Q(1), Q(0), Q(-1), Q(0)],
             6: [Q(1), Q(1,2), Q(-1,2), Q(-1), Q(-1,2), Q(1,2)]}
    for D, cos in cases.items():
        for r in (Q(0), Q(1,100), Q(1,2), Q(99,100), Q(1)):
            vals = {}
            for j, c in enumerate(cos):
                s = sum((r**(l-1)*cos[(l*j)%D] for l in range(1,D)), Q())
                # Reverse time exponents must give the same value.
                reverse = sum((r**(D-l-1)*cos[(l*j)%D] for l in range(1,D)), Q())
                assert reverse == s
                if r < 1:
                    den = 1-2*r*c+r*r
                    assert s == ((1+r**D)*c-r-r**(D-1))/den
                    assert (1-r*r)*(1-r**D)/den**2 > 0
                else:
                    assert s == (D-1 if j==0 else -1)
                vals[c] = s
            ordered = [vals[c] for c in sorted(vals)]
            assert ordered == sorted(ordered)
    print("finite cosine sums, exact derivative and monotonicity at D=4,6: PASS")


def exact_projection_and_cube_checks():
    # Period-two Fourier symbols of the linear exact-form Gaussian control.
    # This toy lattice verifies projection rank/normalization, not Wilson.
    pts = list(product((0,1),repeat=4))
    faces = list(combinations(range(4),2))
    V = len(pts)
    def plus(a,b): return tuple((x+y)%2 for x,y in zip(a,b))
    def dot(a,b): return sum(x*y for x,y in zip(a,b))
    def drows(k):
        q = tuple(-2*x for x in k)
        return [tuple(q[i]*(l==j)-q[j]*(l==i) for l in range(4)) for i,j in faces]
    Pk = {}
    for k in pts:
        rows = drows(k)
        q2 = sum(4*ki for ki in k)
        P = [[Q(dot(a,b),q2) if q2 else Q() for b in rows] for a in rows]
        for i,j in product(range(6),repeat=2):
            assert sum(P[i][l]*P[l][j] for l in range(6)) == P[i][j]
        assert sum(P[i][i] for i in range(6)) == (3 if q2 else 0)
        Pk[k] = P
    Px = {}
    for x in pts:
        Px[x] = [[sum(Q((-1)**dot(k,x),V)*Pk[k][i][j] for k in pts)
                  for j in range(6)] for i in range(6)]
    for i in range(6):
        assert sum(Px[x][i][j]**2 for x in pts for j in range(6)) == Px[(0,0,0,0)][i][i]
    # Cube lower corner to face base-site offsets in its two complement axes.
    offsets = {}
    for i,(a,b) in enumerate(faces):
        complement = [c for c in range(4) if c not in (a,b)]
        offsets[i] = [tuple(dict(zip(complement, bits)).get(l,0) for l in range(4))
                      for bits in product((0,1), repeat=2)]
        assert len(set(offsets[i])) == 4
    C = {}
    for x in pts:
        C[x] = sum(Q(3,32)*Px[plus(x,plus(a,b))][i][j]**2
                   for i,j in product(range(6),repeat=2)
                   for a in offsets[i] for b in offsets[j])
    chi = sum(C.values())
    assert all(c >= 0 for c in C.values())
    assert chi == Q(9,2)*(1-Q(1,V)) == Q(135,32)
    print("finite rank-three projection; Wick/cube susceptibility:", chi,
          "= (9/2)*(1-1/16)")
    # Add one independent constant variable with variance c/V.
    c = Q(7,3)
    perturbed = {x: C[x]+c/V for x in pts}
    assert sum(perturbed.values()) - chi == c
    for k in pts:
        diff = sum((-1)**dot(k,x)*(perturbed[x]-C[x]) for x in pts)
        assert diff == (c if not any(k) else 0)
    print("microscopic-invisible constant-mode spike (c/V) adds chi =", c)


if __name__ == '__main__':
    finite_cosine_sum_checks()
    exact_projection_and_cube_checks()
