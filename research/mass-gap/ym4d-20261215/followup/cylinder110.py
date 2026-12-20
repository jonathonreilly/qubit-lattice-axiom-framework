"""Finite algebra controls for cylinder110. Standard library, no Wilson sampling."""
from itertools import product
from math import comb, exp, expm1, fsum, log, log1p, prod, sqrt


def close(a, b):
    assert abs(a - b) < 3e-12 * (1 + abs(a) + abs(b)), (a, b)


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def adj(a):
    return [[x.conjugate() for x in col] for col in zip(*a)]


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def reflected():
    # Unequal 01 and 10, with a wrong sign if the reflection is discarded.
    a = [[.34, .12+.07j], [-.29+.06j, .19]]
    s, width, t, h = 120, 4, 46, 12
    n = s - 2*width
    assert t != n-t and abs(a[0][1]) != abs(a[1][0])
    for r in (.972, .993, .9999):
        def corr(u, flip=True):
            left = mul(a, [[1, 0], [0, r**u]])
            right = mul(adj(a) if flip else a, [[1, 0], [0, r**(n-u)]])
            return tr(mul(left, right))

        def second(flip):
            return corr(t-h, flip) + corr(t+h, flip) - 2*corr(t, flip)

        w01 = abs(a[0][1])**2 * r**(t-h)
        w10 = abs(a[1][0])**2 * r**(n-t-h)
        answer = (1-r**h)**2 * (w01+w10)
        close(second(True), answer)
        assert second(True).real > 0 > second(False).real
        assert answer >= (h/s)**2 * (1-r**s)**2 * (w01+w10)
        print(f"rank two    r={r:.4f}    reflected={answer:.8g}    "
              f"unreflected real part={second(False).real:.8g}")


def four_marks():
    # A small low-level splitting alone cannot force commutation. The order
    # comparison is essential. Unequal widths change the intervening gaps.
    s, r = 256, 1.-1.e-11
    f = [[.31, .12], [.12, .72]]
    width = {"F": 4, "A": 7, "B": 7}
    for perturbation in (1.e-7, .19):
        a = [[.355, .06+perturbation], [.06, .56]]
        marks = {"F": f, "A": a, "B": adj(a)}

        def ordered(word, padded):
            u = [[1., 0.], [0., 1.]]
            for letter in word:
                u = mul(u, marks[letter])
                if padded:
                    gap = s//4-width[letter]
                    u = mul(u, [[1., 0.], [0., r**gap]])
            return tr(u)

        words = ("FFAB", "FFBA", "FAFB")
        unpadded = [ordered(w, False) for w in words]
        measured = [ordered(w, True) for w in words]
        assert max(abs(x-y) for x, y in zip(unpadded, measured)) <= 8*(1-r**s)
        norm2 = sum((x-y)**2 for u, v in zip(mul(f, a), mul(a, f))
                    for x, y in zip(u, v))
        close(norm2, unpadded[0]+unpadded[1]-2*unpadded[2])
        spread = max(measured)-min(measured)
        assert norm2 <= 2*spread+32*(1-r**s)
        assert (spread > 1.e-4) == (perturbation > .1)
        print(f"four marks    perturbation={perturbation:.3g}    "
              f"order spread={spread:.7g}    commutator squared={norm2:.7g}")


def signed_words():
    # A reversible binary chain. State 1 has small stationary mass.
    j, k = 9, 5
    pi, r = (.986, .014), .94
    p = [[r*(x == y) + (1-r)*pi[y] for y in range(2)] for x in range(2)]
    psi = [-sqrt(pi[1]/pi[0]), sqrt(pi[0]/pi[1])]
    overlap = sum(w*abs(u) for w, u in zip(pi, psi))
    words = list(product((0, 1), repeat=j))
    signed = []
    for w in words:
        path = pi[w[0]] * prod(p[x][y] for x, y in zip(w, w[1:]))
        signed.append(path * psi[w[0]] * psi[w[-1]])
    loss = fsum(abs(x)-x for x in signed)
    close(fsum(signed), r**(j-1))
    close(loss, (1-r**(j-1))*overlap**2)
    assert any(x < 0 for x in signed)
    direct = fsum(x for w, x in zip(words, signed) if sum(w) >= k)
    majorant = fsum(abs(x) for w, x in zip(words, signed) if sum(w) >= k)
    assert 0 < majorant-direct < loss
    # Evaluate the signed intersections first, then charge the loss only once.
    terms, budget = [], 0
    for mask in words:
        d = sum(mask)
        if d < k:
            continue
        coef = (-1)**(d-k)*comb(d-1, k-1)
        budget += abs(coef)
        joint = fsum(x for w, x in zip(words, signed)
                     if all(not b or a for a, b in zip(w, mask)))
        terms.append(coef*joint)
    close(fsum(terms), direct)
    assert budget <= 3**j
    for length in range(1, 20):
        for threshold in range(1, length+1):
            for count in range(length+1):
                coefsum = sum((-1)**(d-threshold)*comb(d-1, threshold-1)*comb(count, d)
                              for d in range(threshold, count+1))
                assert coefsum == int(count >= threshold)
    print(f"Boolean    {len(words)} signed words    coefficient mass={budget}    "
          f"threshold={direct:.9g}    absolute={majorant:.9g}    discrepancy={loss:.9g}")


def secants():
    # Four independent species, each a product of chains along its own axis.
    # One chain in every transverse location. A pair of reflected soft masks
    # per L-cell gives a positive transfer even when the middle step is odd.
    r = .935

    def d(n):
        x = .5*(1+r**n)
        return [[x, 1-x], [1-x, x]]

    for length in (8, 9, 12, 15):
        s, h, pad = 2*length, length//2, length//4
        mask = [[.997, 0], [0, .023]]
        a = mul(mul(d(pad), mask), d(h-pad))
        m = mul(mul(a, d(length-2*h)), adj(a))
        explicit = mul(mul(mul(mul(d(pad), mask), d(length-2*pad)), mask), d(pad))
        for i, j in product(range(2), repeat=2):
            close(m[i][j], explicit[i][j])
        gap = sqrt((m[0][0]-m[1][1])**2+4*m[0][1]**2)
        top, second = (tr(m)+gap)/2, (tr(m)-gap)/2
        assert 0 < second < top < 1
        close(tr(mul(m, m)), top**2+second**2)
        y = second/top

        def f(q):
            # q=0 denotes an infinite axis.
            return log(top)/length + (log1p(y**q)/(q*length) if q else 0)

        star = f(1)+3*f(2)
        deficits = [star-((i+1)*f(0)+(3-i)*f(2)) for i in range(4)]
        for x, z in zip(deficits, deficits[1:]):
            assert 0 <= x <= z <= 2*x
        heat = s**3*log1p(y)
        marked = s**3*(deficits[-1]-deficits[0])
        close(deficits[0], heat/(length*s**3))
        close(marked, 3*s**2*log1p(y*y))
        assert marked <= 14*heat/s
        # Compare the Perron pressure before and after the masks.
        raw = 3*s**2*log1p(r**s)
        log_ratio = length*(s**3*(f(0)+3*f(2))-raw)
        assert log_ratio <= 0 and raw <= marked-log_ratio/length
        print(f"cell L={length:2d}    middle steps={length-2*h}    "
              f"second/top={y:.7g}    s*d_mark/G_mark(L)={s*marked/heat:.7g}")


def threshold():
    # Spectral list only. The B-powers are exactly (1,1-epsilon,epsilon).
    # Use log1p and expm1 to retain the small loss at the larger sizes.
    m = 128
    last = 1.
    for size in (32, 128, 512, 2048):
        b = 2*round(m*log(size)/2)
        eps = exp(-.2*size)
        close(log(fsum((1., 1.-eps, eps))), log(2.))
        loss = -expm1(log1p(-eps)*m/b)
        tail = exp(log(eps)*m/b)
        contrast = max(loss*(1-loss), tail*(1-tail))
        assert contrast < last
        last = contrast
        # Replacing the third level by a fixed physical energy violates the cap.
        excess = log1p((exp(-.3*b/m)-eps)/2)
        assert excess > 0
        print(f"log 2 cap    S={size:4d}    maximal delay 1 to 2 drop={contrast:.7g}    "
              f"excess with E=0.3 instead={excess:.7g}")


if __name__ == "__main__":
    reflected()
    four_marks()
    signed_words()
    secants()
    threshold()
    print("Finite controls passed. No Wilson asymptotic bound is tested.")
