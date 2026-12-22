"""Integer certificate for the homogeneous AC, HP and JA inequalities.

All lengths are in units of 1/N. All returned costs have units of 1/(N*D).
The strict checks use integer arithmetic throughout.
"""

from functools import lru_cache

N = 2**20
D = 10**6
K = 158 * (D // 100)
CAP = 475 * (D // 1000) * N
SMALL = N // 100


@lru_cache(maxsize=40000)
def power(z):
    """Round (2z/N)^(-27/193) down at scale D."""
    assert z > 0
    lo, hi = 0, 10 * D
    bound = D**193 * N**27
    multiplier = (2*z)**27
    assert hi**193 * multiplier > bound
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**193 * multiplier <= bound:
            lo = mid
        else:
            hi = mid
    return lo


def rectangle(a, b):
    """Lower bound on P for a pair of intervals."""
    small = min(a[0], b[0])
    big = max(a[0], b[0])
    return (83*big + 110*small) * power(min(a[1], b[1])) // 83


def lower(a):
    return min(CAP, K*a[0], K*(N-a[1]))


def upper(a):
    return min(CAP, K*a[1], K*(N-a[0]))


def ac(lo, hi):
    # 2L+r=1. Tiny L is covered in the text.
    length = lo, hi
    r = N-2*hi, N-2*lo
    if rectangle(length, r) + lower(length) - upper(r) >= 2*hi*D:
        return 1, hi-lo
    assert hi-lo >= 2, (lo, hi)
    mid = (lo+hi)//2
    left, right = ac(lo, mid), ac(mid, hi)
    return left[0]+right[0], min(left[1], right[1])


def box(a, b, w):
    # By symmetry in JA and the hypothesis in HP take x >= y.
    if a+w < b or a+b >= N-SMALL:
        return 0, N
    x, y = (a, a+w), (b, b+w)
    r = a+b, min(a+b+2*w, N-SMALL)
    length = N-r[1], N-r[0]
    l = length[0]
    target = 4*length[1]*D
    px, py = rectangle(length, x), rectangle(length, y)
    joint = min(rectangle(length, r), l*power(r[1])+lower(r))
    joint += min(px-upper(x), l*power(x[1]))
    joint += min(py-upper(y), l*power(y[1]))
    good = joint >= target
    if good and r[0] <= N//2:
        # Check both endpoints of the affine function of u in HP.
        common = rectangle(length, (2*b, 2*(b+w))) - upper(y)
        hp = min(2*px-upper(x), 2*l*power(x[1])+lower(x)) + common
        good = hp >= target
    if good:
        return 1, w
    assert w >= 2, (a, b, w)
    half = w//2
    children = [box(a+i, b+j, half) for i in (0, half) for j in (0, half)]
    return sum(n for n, _ in children), min(d for _, d in children)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 50**27 * 50**193 > 79**193
    assert 2**27 * 9**193 < 10**193
    print("AC leaves and smallest width", ac(SMALL, N//2))
    print("JA and HP leaves and smallest width", box(0, 0, N))
