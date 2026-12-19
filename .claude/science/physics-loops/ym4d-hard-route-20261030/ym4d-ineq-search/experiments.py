"""Exact Wilson integrals for FINISH 2140. Run with Python 3.9 or later."""
from functools import lru_cache
from fractions import Fraction as Q
from math import comb, factorial
import os
import resource
import sys

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

ORDER = 32
GRID = (5, 7, 10, 20)  # The denominator is ten.
TAYLOR_ERROR = Q(2 * 2**(ORDER + 1), factorial(ORDER + 1))


def memory_guard():
    unit = 1 if sys.platform == "darwin" else 1024
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * unit >= 2**31:
        raise MemoryError("Two GiB budget reached")


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) + (-self)

    def __mul__(self, other):
        other = interval(other)
        corners = (self.lo * other.lo, self.lo * other.hi,
                   self.hi * other.lo, self.hi * other.hi)
        return Interval(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        assert other.lo > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def grid(self, scale):
        return (self.lo * scale).__floor__(), (self.hi * scale).__ceil__()


def interval(x):
    return x if isinstance(x, Interval) else Interval(x)


def enclose(value, faces):
    error = faces * 8 ** (faces - 1) * TAYLOR_ERROR
    return Interval(value - error, value + error)


@lru_cache(None)
def multiplicity(m, n):
    if n > m or (m - n) % 2:
        return 0
    j = (m - n) // 2
    return comb(m, j) - (comb(m, j - 1) if j else 0)


def haar_moment(k):
    return Q(multiplicity(k, 0), 2**k)


class Wilson:
    def __init__(self, deci):
        self.deci = deci
        self.den = 20**ORDER * factorial(ORDER)
        self.weights = [deci**j * 20**(ORDER-j) *
                        (factorial(ORDER) // factorial(j)) for j in range(ORDER+1)]

    @lru_cache(None)
    def coeff(self, n, power):
        numerator = sum(w * multiplicity(j + power, n)
                        for j, w in enumerate(self.weights))
        return Q(numerator, self.den * 2**power * (n+1))

    @lru_cache(None)
    def integral(self, powers, surface):
        """sphere, torus, twist, even, or free (one independent Haar face)."""
        total = Q(0)
        for n in range(ORDER + max(powers) + 1):
            if surface == "free" and n:
                break
            if surface == "even" and n % 2:
                continue
            term = Q((n+1)**2 if surface == "sphere" else 1)
            if surface == "twist" and n % 2:
                term = -term
            for power in powers:
                term *= self.coeff(n, power)
            total += term
        return enclose(total, len(powers))

    def moment(self, powers, surface="sphere", faces=6):
        word = tuple(sorted(tuple(powers) + (0,)*(faces-len(powers))))
        return self.integral(word, surface) / self.integral((0,)*faces, surface)

    def assoc(self):
        cases = []
        for i in range(1, 5):
            for j in range(i, 5):
                single = lambda k: self.moment((k,), "free", 1)
                cases.append(("one", i, j, single(i+j)-single(i)*single(j)))
                cases.append(("cube", i, j, self.moment((i, j)) -
                              self.moment((i,))*self.moment((j,))))
        for k in (1, 2, 3):
            sign = self.moment((1,)*6) - self.moment((1,)*k)*self.moment((1,)*(6-k))
            cases.append(("split", k, 6-k, sign))
        for name in ("one", "cube", "split"):
            rows = [r for r in cases if r[0] == name]
            smallest = min(rows, key=lambda r: r[3].lo)
            print("A", name, "minimum lower endpoint attained at", smallest[1:3],
                  "outward 1e-12", smallest[3].grid(10**12))
            assert all(r[3].lo > 0 for r in rows)

    def pearson(self):
        m = self.moment((1,))
        s, h = self.moment((2,)), self.moment((1, 1))
        mixed = self.moment((2, 1))
        mp = s + 5*h - 6*m*m
        sp = self.moment((3,)) + 5*mixed - 6*m*s
        hp = 2*mixed + 4*self.moment((1, 1, 1)) - 6*m*h
        var, cov = s - m*m, h - m*m
        derivative = ((hp-2*m*mp)*var - cov*(sp-2*m*mp)) / (var*var)
        return derivative

    def curvature(self, faces, surface):
        first = faces * self.moment((1,), surface, faces)
        second = faces * self.moment((2,), surface, faces)
        if faces > 1:
            second += faces * (faces-1) * self.moment((1,1), surface, faces)
        return first, second-first*first

    def purity(self, t):
        n = self.integral((0,)*(2*t), "even")
        d = self.integral((0,)*t, "even")
        value = n/(d*d)
        logarithmic = 2*t*(self.moment((1,), "even", 2*t) -
                           self.moment((1,), "even", t))
        return value*logarithmic

    def radial(self, petals, cube):
        # Exactly integrate the radial Taylor polynomial against 4 r^3 dr.
        def coeff_poly(n):
            return [w*multiplicity(j, n) for j, w in enumerate(self.weights)]

        free = [1]
        for _ in range(petals):
            free = product(free, coeff_poly(0))
        faces = petals + (6 if cube else 0)
        if cube:
            z, ball = Q(0), Q(0)
            for n in range(ORDER+1):
                memory_guard()
                p = coeff_poly(n)
                # Two cube faces scale with r, the other four remain at b.
                numerator = product(product(p, p), free)
                factor = Q(sum(p)**4, self.den**faces * (n+1)**4)
                z += factor*sum(numerator)
                ball += factor*ball_mean(numerator)
        else:
            z = Q(sum(free), self.den**faces)
            ball = ball_mean(free)/self.den**faces
        return enclose(ball, faces) / enclose(z, faces)

    def tube(self):
        h = enclose(self.coeff(0, 0), 1)
        total = Interval(0)
        for n in range(1, 9):
            ratio = enclose(self.coeff(n, 0), 1) / h
            square = ratio*ratio
            total += (n+1)**2 * square*square
        # For n >= 9, r_n <= 1/(n+1)! and successive bound ratio < 1/2.
        total += Interval(0, Q(2*10**2, factorial(10)**4))
        return 2*total/(1+total)

    def projective(self):
        """Enclose the negative pair covariance in units of 2*r_1^92/beta^2."""
        c0, c1, c2 = [enclose(self.coeff(n, 0), 1) for n in range(3)]
        beta = Q(self.deci, 10)
        x1 = 1 + beta*(c2/c1-c1/c0)
        tail = Q(12, 3**92)  # Sum |w_n/a| n^2 after the fundamental.
        a_max = Q(1, 2**91)
        partition = Interval(1-a_max, 1)
        second = (x1*x1 + Interval(-tail, tail))/partition
        first_max = (x1.hi+tail)/partition.lo
        return second + Interval(0, a_max*first_max**2)

    def book(self):
        """All one-face extensions for the actual three-disk partition."""
        h = enclose(self.coeff(0, 0), 1)
        r = [Interval(1)] + [enclose(self.coeff(n, 0), 1)/h for n in range(1, 13)]
        caps = []
        for n in range(7):
            weight = Interval(n+1)
            for _ in range(5):
                weight *= r[n]
            caps.append(weight)
        # Supremum tail of a truncated five-face disk, in the class angle.
        disk_tail = Q(2*8**2, factorial(8)**5)
        z = {}
        for mask in range(8):
            mask_i, mask_j = bool(mask & 2), bool(mask & 4)
            if mask in (0, 1, 2, 4):
                z[mask] = Interval(1)
                continue
            value = Interval(0)
            for i in range(7 if mask_i else 1):
                for j in range(7 if mask_j else 1):
                    if mask & 1:
                        central = sum(((k+1)*r[k] for k in range(abs(i-j), i+j+1, 2)),
                                      Interval(0))
                    else:
                        central = Interval(int(i == j))
                    value += caps[i]*caps[j]*central
            z[mask] = value + Interval(-4*disk_tail, 4*disk_tail)

        disks = (1, 31 << 1, 31 << 6)
        complete = [sum(1 << i for i, disk in enumerate(disks) if d & disk == disk)
                    for d in range(2**11)]
        root_disk = [1] + [2]*5 + [4]*5

        def density(mask, root):
            if not mask & root or mask in (1, 2, 4):
                return None  # Exactly zero by the disk contractions.
            return mask, mask ^ root

        comparisons = {}
        for d, before in enumerate(complete):
            for added in range(11):
                if d & (1 << added):
                    continue
                after = complete[d | (1 << added)]
                for face, root in enumerate(root_disk):
                    if d & (1 << face):
                        key = (density(before, root), density(after, root))
                        comparisons[key] = comparisons.get(key, 0) + 1
        strict, equal = 0, 0
        value = lambda k: 1-z[k[1]]/z[k[0]] if k is not None else Interval(0)
        for (before, after), count in comparisons.items():
            if before == after:
                equal += count
            else:
                assert (value(after)-value(before)).lo > 0
                strict += count
        assert equal+strict == 11*10*2**9
        return strict, equal


def product(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i+j] += x*y
    return out


def ball_mean(p):
    return sum((Q(4*c, k+4) for k, c in enumerate(p) if c), Q(0))


def twist_series(area, twisted, beta):
    """Independent scalar Fourier sums for area one and two, differentiated."""
    values = []
    for order in range(3):
        central = Q(0)
        for m in range(order, ORDER + 1):
            if area == 1:
                k = m+1
                middle = comb(k, k//2) if k % 2 == 0 else 0
                coeff = Q(2**k-middle, 2**k*factorial(k))
                if twisted and m % 2:
                    coeff = -coeff
            elif m % 2 == 0:
                k = m//2 + 1
                middle = comb(2*k, k)
                numerator = middle if twisted else 4**k-middle
                coeff = Q(numerator, 2*factorial(k)**2*4**(k-1))
            else:
                continue
            central += coeff * (factorial(m)//factorial(m-order)) * beta**(m-order)
        k = ORDER + 1 - order
        error = Q(2 * area**order * 4**k, factorial(k))
        values.append(Interval(central-error, central+error))
    slope = values[1]/values[0]
    return slope, values[2]/values[0] - slope*slope


def bessel_replay(b):
    """Smaller positive-series enclosures used in the radial Lean source."""
    den = 20**29 * factorial(12) * factorial(18)
    polynomials = [[b**(n+2*j) * 20**(29-n-2*j) *
                    (factorial(12)//factorial(j)) *
                    (factorial(18)//factorial(n+j+1)) for j in range(13)]
                   for n in range(6)]
    err = Q(2, factorial(13)*factorial(14))
    absolute = 91*10*2**9*err + Q(2**10*2*49, factorial(7)**6)
    assert absolute < Q(1,10**12)
    cap = [0]*30
    for n, p in enumerate(polynomials):
        weight = (n+1)**2 * sum(p)**4
        for j, value in enumerate(product(p, p)):
            cap[n+j] += weight*value
    bins = {}
    for k in (2, 6):
        for cube in (False, True):
            p = cap if cube else [1]
            for _ in range(k-2 if cube else k):
                p = product(p, polynomials[0])
            assert len(p) <= 78
            divisor = den**(k+4 if cube else k)
            z = Q(sum(p), divisor)
            a = sum((Q(2*c, j+2) for j, c in enumerate(p)), Q(0))/divisor
            bins[k,cube] = (Interval(a, a+absolute)/Interval(z, z+absolute)).grid(10**8)
    h = Q(sum(polynomials[0]), den)
    ratios = [Interval(Q(sum(p),den), Q(sum(p),den)+err)/Interval(h,h+err)
              for p in polynomials[1:]]
    lo = sum((n+2)**2*r.lo**4 for n, r in enumerate(ratios))
    hi = sum((n+2)**2*r.hi**4 for n, r in enumerate(ratios)) + Q(98,factorial(7)**4)
    tube_bin = Interval(2*lo/(1+lo), 2*hi/(1+hi)).grid(10**8)
    c = [Interval(Q(sum(p),den), Q(sum(p),den)+err) for p in polynomials[:3]]
    x1 = 1 + Q(b,10)*(c[2]/c[1]-c[1]/c[0])
    tail, a = Q(12,3**92), Q(1,2**91)
    surface = Interval(x1.lo**2-tail,
                       (x1.hi**2+tail)/(1-a)+a*((x1.hi+tail)/(1-a))**2)
    return bins, tube_bin, surface.grid(10**8)


def normalizations():
    assert haar_moment(0) == 1 and haar_moment(2) == Q(1, 4)
    assert haar_moment(10) == Q(21, 512)
    assert sum((n+1)*multiplicity(8, n) for n in range(9)) == 2**8
    bare = Wilson(0)
    assert bare.coeff(0, 0) == 1 and bare.coeff(1, 0) == 0
    assert bare.coeff(0, 2) == Q(1, 4) and bare.coeff(0, 10) == Q(21, 512)
    assert sum(bare.coeff(n, 1) for n in range(2)) == Q(1, 4)
    assert sum(bare.coeff(n, 2) for n in range(3)) == Q(1, 3)
    assert sum((n+1)**2*bare.coeff(n, 1)**6 for n in range(2)) == Q(1, 1024)
    assert bare.coeff(1, 1) == Q(1, 4)  # r_1'(0) is the single-coordinate variance.
    assert ball_mean([1,0,1]) == Q(5,3)
    print("Haar M2=1/4 M10=21/512; commutator M1=1/4 M2=1/3; cube product=1/1024")


def main():
    normalizations()
    for b in GRID:
        memory_guard()
        model = Wilson(b)
        print("beta", Q(b,10))
        radial_bins, q_bin, surface_bin = bessel_replay(b)
        model.assoc()
        print("B all elementary domain comparisons, strict/equal", model.book())
        pearson = model.pearson()
        print("C Pearson derivative 1e-8", pearson.grid(10**8))
        assert pearson.lo > 0
        for t in (1, 2):
            pur = model.purity(t)
            first, curv = model.curvature(t, "torus")
            tfirst, tcurv = model.curvature(t, "twist")
            sp, hp = twist_series(t, False, Q(b,10))
            sm, hm = twist_series(t, True, Q(b,10))
            for direct, fourier in ((tcurv, hm), (tfirst-first, sm-sp),
                                    (tcurv-curv, hm-hp)):
                assert direct.grid(10**6) == fourier.grid(10**6)
            print("C P0 derivative T", t, "1e-8", pur.grid(10**8))
            print("D area", t, "1e-6 raw curvature, relative slope, relative curvature",
                  tcurv.grid(10**6), (tfirst-first).grid(10**6), (tcurv-curv).grid(10**6))
            assert pur.hi < 0 and tcurv.lo > 0 and (tfirst-first).hi < 0
            relative = tcurv - curv
            assert relative.hi < 0 or relative.lo > 0
        for k in (2, 6):
            fan, cube = model.radial(k, False), model.radial(k-2, True)
            print("E k", k, "1e-8 mean g fan, cube", fan.grid(10**8), cube.grid(10**8))
            assert cube.hi < fan.lo < fan.hi < 1
            assert (fan.grid(10**8), cube.grid(10**8)) == (radial_bins[k,False], radial_bins[k,True])
        q = model.tube()
        print("H tube q 1e-8", q.grid(10**8))
        assert q.hi < 1 and (b != 10 or q.hi < Q(1,32))
        assert q.grid(10**8) == q_bin
        crosscap = model.projective()
        print("92-face surface: -beta^2 Cov(Xp,Xq)/(2*r1^92), 1e-8", crosscap.grid(10**8))
        assert crosscap.lo > Q(1,3) and crosscap.hi < 2
        assert crosscap.grid(10**8) == surface_bin
    print("All 24 torus derivative bins also pass the scalar Fourier-series bounds.")
    print("All 16 radial bins and four tube bins also pass the positive Bessel-polynomial bounds.")
    print("Four scaled projective-plane covariances pass the first-mode and relative-tail bounds.")


if __name__ == "__main__":
    main()
