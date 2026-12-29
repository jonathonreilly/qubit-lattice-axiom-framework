"""Finite algebraic controls for IP266. No Wilson data or asymptotic claim."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def check_subtraction():
    # Compute by solving the complex geometric sum via its real part.
    # Vary the coincident term independently, as for a thick record.
    for x, c, base in product(
        (Q(0), Q(1, 5), Q(2, 3), Q(99, 100)),
        (Q(-1), Q(-2, 5), Q(0), Q(3, 5), Q(1)),
        (Q(2), Q(7)),
    ):
        t = 2 - 2*c
        direct = base + 2*(c-x)/(1-2*x*c+x*x)
        edge = base - 2/(1+x)
        denom = (1-x)**2 + x*t
        alpha = (1-x)/(1+x)
        assert direct == edge + (4-t)*alpha/denom
        if t < 4 and x:
            assert direct != edge + (4-t)*(1-x)/denom
        # Zero-lag subtraction cannot be dropped, even for x=0.
        if edge:
            assert direct != (4-t)*alpha/denom


def check_cone():
    # c_n=cos(n theta), b_n=cosh(n E) by separate recurrences.
    # Start at the smallest b_1 permitted by the single-step cone.
    for c in (Q(-1), Q(-1, 3), Q(3, 5), Q(99, 100), Q(1)):
        b = 2-c
        u, v, w, z = Q(1), c, Q(1), b
        for _ in range(16):
            assert 2*(z-1) >= 2*(1-v)
            u, v, w, z = v, 2*c*v-u, z, 2*b*z-w


def check_reciprocal():
    atoms = ((Q(1, 7), Q(1)), (Q(4, 9), Q(3)), (Q(3, 8), Q(11)))
    A = sum(w for w, _ in atoms)
    for u in (Q(1, 10), Q(1), Q(50)):
        g = sum(w/(u+s) for w, s in atoms)
        d = sum(w/(u+s)**2 for w, s in atoms)
        spread = sum(w*v*(1/(u+s)-1/(u+t))**2
                     for (w,s), (v,t) in product(atoms, repeat=2))/2
        assert A*d-g*g == spread > 0
        assert g-g*g/(A/(u+1)) >= 0
        assert g-(u+1)*d >= 0
    # Face symmetry and separate Stieltjes representations without the cone.
    def bad(a, b):
        return (1/(a+2*b)+1/(2*a+b))/2
    assert bad(Q(1), Q(0)) != 2*bad(Q(1), Q(1))
    assert bad(Q(3), Q(1)) == bad(Q(1), Q(3))


def check_interpolation():
    p = (Q(1), Q(2), Q(3))
    for b in (Q(5), Q(13), Q(33)):
        T = b*b
        # Corner remainder for a resolvent at its own exact axis value.
        values = []
        for mask in product((0, 1), repeat=3):
            w = prod(z/b if a else 1-z/b for a,z in zip(mask,p))
            values.append((w, sum(mask)))
        assert sum(w for w,_ in values) == 1
        assert sum(w*k*b for w,k in values) == sum(p)
        assert sum(w for w,k in values if k >= 2) <= 11/b**2
        interpolated = sum(w/(T+k*b) for w,k in values)
        exact = 1/(T+sum(p))
        assert 0 < interpolated-exact <= sum(p)*b/T**3


def check_spectral_law():
    # Integrate the polynomial tests (1-exp(-s))^k against s exp(-s) ds.
    for k in range(12):
        moments = sum(Q((-1)**j*comb(k,j), (j+1)**2) for j in range(k+1))
        # Direct substitution y=1-exp(-s), then integrate y^k*(-log(1-y)).
        integral = sum(Q(1, j) for j in range(1, k+2))/(k+1)
        assert moments == integral
        if k:
            assert moments != Q(1, k+1)
    # Residue control on the lattice multiplier, comparing the massless
    # kernel with a fixed positive mass.
    for r in (Q(1, 32), Q(1, 256), Q(1, 65536)):
        t = (r, 2*r, 3*r, 4*r)
        massless = r/sum(t)
        massive = r/(2+sum(t))
        assert massive <= r/2 < massless == Q(1, 10)


def check_hidden_label():
    # Raw finite trajectories. The sign in the second coordinate is static.
    states = list(product((-1, 1), repeat=2))
    for rho, c in product((Q(1, 2), Q(3, 4)), (Q(0), Q(1, 3))):
        f = {(x,s): x+c*s for x,s in states}
        v = dict(f)
        P = {(a,b): Q(a[1] == b[1])*(1+rho*a[0]*b[0])/2
             for a,b in product(states, repeat=2)}
        for h in range(9):
            raw = sum(f[a]*v[a] for a in states)/4
            assert raw-c**2 == rho**h
            if c:
                assert raw != rho**h
            v = {a: sum(P[a,b]*v[b] for b in states) for a in states}


if __name__ == "__main__":
    check_subtraction()
    check_cone()
    check_reciprocal()
    check_interpolation()
    check_spectral_law()
    check_hidden_label()
    print("IP266 finite algebraic controls passed")
