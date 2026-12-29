"""IR265 finite algebra and adversarial controls. Run with python3."""
from fractions import Fraction as F
from itertools import product


def grid_test():
    # Enumerate differences with their actual multiplicity on the nonperiodic grid.
    # The product exponential in the four absolute coordinates is an exact,
    # coordinate-reflection-positive test, with an additional invariant variance.
    for L in range(1, 8):
        c, r = F(1, 2), F(3, 4)
        shell, kernel = [0] * L, F()
        for delta in product(range(1-L, L), repeat=4):
            count = 1
            for h in delta:
                count *= L-abs(h)
            shell[max(map(abs, delta))] += count
            kernel += count * (c + (1-c)*r**(2*sum(map(abs, delta))))
        assert sum(shell) == L**8 and shell[0] == L**4
        single = sum(r**(2*abs(x-y)) for x in range(L) for y in range(L))
        assert kernel/L**8 == c+(1-c)*(single/L**2)**4
        upper = L**4 + sum(shell[d]*r**d for d in range(1, L))
        assert kernel/L**8-c <= (1-c)*upper/L**8
        for d in range(1, L):
            interior = (2*d+1)**4-(2*d-1)**4
            assert shell[d] <= L**4*interior <= L**4*80*d**3
    # Dropping the invariant from only the right hand side must fail.
    assert kernel > (1-c)*upper


def balance_test():
    # dyadic measures with CDF at most y^2, including empty low bands
    for step in (2, 3, 4, 6):
        atoms = [(F(1, 2**i), F(1, 2**(step*i))-F(1, 2**(step*(i+1))))
                 for i in range(12)]
        atoms.append((F(1, 2**12), F(1, 2**(step*12))))
        for j in range(15):
            q = F(1, 2**j)
            p = sum((w for e, w in atoms if e <= q), F())
            assert p <= q*q
            for J in (2, 8, 32, 128, 512, 2048):
                best = None
                for ell in range(J.bit_length()):
                    L = 1 << ell
                    mass = sum(w*min(1, (L*e)**(-4)) for e, w in atoms)
                    assert mass <= p+F(16, 3)/(L*q)**2/L**2
                    cost = L**2*p+1/(L*q)**2
                    best = cost if best is None else min(best, cost)
                # Verify without irrational arithmetic.
                assert max(F(0),best-1/(J*q)**2)**2 <= 25*p/q**2

    # The finite-(Jq) correction cannot be removed.
    assert p == 0 and best > 0


def scalar_test():
    # Density 2y on (0,1) by its two antiderivatives, versus one unit-energy atom.
    for L in (2, 4, 8, 16, 32, 64):
        low = F(1, L**2)
        high = F(L**2-1, L**4)
        massless = low + high
        massive = F(1, L**4)
        assert 1 <= L**2*massless < 2
        assert L**2*massive < 1
        assert massless > low  # dropping the high part loses a term of leading order
    # The two-law critical reset discrepancy survives despite small Hellinger;
    # derive the transition law from a common redraw and persistence coin.
    for J in (4, 8, 16, 32, 64):
        p = F(1, J*J)
        def pair(u):
            return {(x,y): (u if x else 1-u) * (F(x==y,2)+F(1,2)*(u if y else 1-u))
                    for x,y in product(range(2), repeat=2)}
        a, b = pair(p), pair(2*p)
        disc = sum((a[k]-b[k])**2/(a[k]+b[k]) for k in a)
        assert disc <= 4*p
        assert (b[1,1]-a[1,1])/p >= F(1,2)
        # Independent replication in four dimensions breaks the enlarged-box budget.
        # The all-zero event alone supplies a lower bound for triangular discrimination.
        L = 4
        a0, b0 = (1-p)**(L**4), (1-2*p)**(L**4)
        if J == 64:
            prob_gap = ((a0-b0)**2/(2-a0-b0))
            assert prob_gap > 4*L**2*p


if __name__ == "__main__":
    grid_test()
    balance_test()
    scalar_test()
    print("IR265 grid, spectral balance, invariant subtraction and endpoint controls passed")
