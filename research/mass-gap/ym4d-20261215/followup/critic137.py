"""Deterministic rational checks of CR137, including adverse controls."""
from fractions import Fraction as F
from math import comb, factorial


def exp_interval(x, k=28):
    """For x nonnegative, bound the Taylor tail by a geometric series."""
    x = F(x)
    assert 0 <= x < k + 2
    lo = sum(x**j / factorial(j) for j in range(k+1))
    hi = lo + x**(k+1) / factorial(k+1) / (1 - x/(k+2))
    return lo, hi


def slope_checks():
    h, a = F(1, 10**5), F(1, 20)
    assert exp_interval(31*a)[0] > 4*(1+h)
    assert F(5 - 4*(1+h), 2) > 8*a + 4*h
    q = exp_interval(a)[1]
    assert q/2 < F(53, 100) and q*16 < 17
    assert q*(1+h) < F(107, 100)
    tail = F(27, 100)
    assert F(53, 100)**10 * F(17**2, 2) <= tail
    assert F(107, 100) + F(13, 12)*tail*h < 4*(F(13, 8)-F(13, 12)*tail)
    # 12 X^13 - 13 X^12 + 1 = (X-1)^2 sum_{i=0}^{11}(i+1) X^i.
    coeff = [0]*14
    for i in range(12):
        for j, s in enumerate((1, -2, 1)):
            coeff[i+j] += s*(i+1)
    assert coeff == [1]+[0]*11+[-13, 12]
    # The top supplies a quadratic excess independently by binomial expansion.
    delta = [comb(13,i)-F(13,12)*comb(12,i) for i in range(2,14)]
    assert delta[0] == F(13,2) and min(delta) > 0


def extension_checks():
    eta = F(1, 2**30)
    assert (F(1, 20)+eta)/(1-eta) < F(52, 1000)
    # 5^((1.052)^3) < 20/3, certified using log(5)<1.61.
    assert exp_interval(F(161, 100))[0] > 5
    assert exp_interval(F(161, 100)*F(1052, 1000)**3)[1] < F(20,3)
    assert F(2,3)**64 < F(1,20000)**2
    h = F(1,10**6)
    assert (1+h)*exp_interval(F(14,10)/2**13)[1] < F(101,100)
    first = F(1, 2**22)
    wide = F(1, 2**13)
    assert exp_interval((1-first)*F(14,10))[0] > 4*(1+h)
    assert exp_interval((2-wide)*F(7,10))[0] > 4*(1+h)
    assert exp_interval((2-F(1,32))*F(71,100))[0] > 4*(1+10*h)
    assert 42+41**2*exp_interval(F(39,40)*F(14,10))[1] < 7000
    assert 7+36*exp_interval(2*F(71,100))[1] < 320
    assert (F(101,100)*41)**2*8 < 118**2
    assert (F(101,100)*2)**2*8 < 6**2
    assert 7000*(F(1,20000)+118*first)**2 < F(1,20000)
    assert 320*(F(1,1000)+6*wide)**2 < F(1,1000)
    for j in range(15):
        if j < 3:
            assert 64*2**j*eta <= first
        else:
            q = (j-3)//3
            assert 64*2**j*eta/2**q <= wide
    for n in range(1640, 1720, 2):
        assert 2*(n//40) <= n//20 and 41*(n//40) >= n
        assert n//4 >= F(n,5)
    assert exp_interval(2)[1] < 10 < exp_interval(3)[0]
    assert F(12,5*2**21)-27*eta >= F(1,2**20)
    assert 320*3 < 1000 and 1000**3 == 10**9
    # Removing the power at 2x leaves sqrt(h), not h.
    h = F(1,10**12)
    assert 2*h < F(1,10**6) and F(1,10**6)**2 == h


def adverse_checks():
    for bits in (15, 20, 25, 30):
        d = F(1, 2**bits)
        x = [1+d]+[1-d/3]*3+[4*d]
        moments = {k: sum(v**k for v in x)/4 for k in (1,2,12,13,32)}
        assert moments[1] == x[0]
        h = max(
            moments[k]-1 for k in (2,12,13,32))
        assert d*d <= h <= 200*d*d and h < F(1,10**5)
        assert d/2 > 50*h  # log(1+d) >= d/2, defeating this linear bound.
        assert h > 0 and d**2 <= 4*h
        # Omitting the tangential factor would change the moment normalization.
        assert 4*moments[1] > (1+h)*x[0]

    # A regular sign action has only one trivial character among eight.
    chars = [[(-1)**((i & j).bit_count()) for i in range(8)] for j in range(8)]
    assert [F(sum(row),8) for row in chars] == [1]+[0]*7
    p = 1-F(1, 2**30)
    assert p**64 > F(1,4)  # an added slow neutral excitation fails
    assert 1+7*p**64 > 7  # the projected regular representation can still pass
    # Bernoulli's inequality on a hidden slow mode after any finite wait.
    for wait in (0, 2, 17, 1000):
        assert p**(wait+64)/p**wait == p**64 > 1-F(64,2**30)


if __name__ == "__main__":
    slope_checks()
    extension_checks()
    adverse_checks()
    print("CR137 rational controls passed")
