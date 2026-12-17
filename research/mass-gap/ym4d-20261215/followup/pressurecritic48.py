"""OC48 controls. Exact finite identities only. No Wilson asymptotic test."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

def anchor(side):
    # Rooted Laplacian with one outgoing edge source. Identify vertices
    # related by permutations of the last three axes only.
    points = [(a, *b) for a in range(side)
              for b in combinations_with_replacement(range(side), 3)]
    root, source = points[0], (1, 0, 0, 0)
    cols = {x: i for i, x in enumerate(points[1:])}
    rows = []
    for x in cols:
        row = [F(0)] * (len(cols) + 1)
        row[-1] = F(-int(x == source))
        for axis, shift in product(range(4), (-1, 1)):
            y = list(x)
            y[axis] += shift
            if 0 <= y[axis] < side:
                y = (y[0], *sorted(y[1:]))
                row[cols[x]] += 1
                if y != root:
                    row[cols[y]] -= 1
        rows.append(row)
    n = len(rows)
    for j in range(n):
        divisor = rows[j][j]
        rows[j] = [a / divisor for a in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                coeff = rows[i][j]
                rows[i] = [a - coeff * b for a, b in zip(rows[i], rows[j])]
    values = {x: rows[i][-1] for x, i in cols.items()}
    assert all(values[(a,)*4] == F(-1, 4) for a in range(1, side))
    assert sum(values.values(), F()) < 0
    print("rooted outgoing source", side, "diagonal", values[(side//2,)*4])

def second_score():
    # Independent N(0,1) coordinates and test G=1+xy. Every polynomial
    # integrated here has degree at most three in each variable, so its
    # Gaussian mean equals the four equally weighted sign evaluations.
    a, b, c, d = F(2,3), F(-1,2), F(2,5), F(1,3)
    raw = total = F(0)
    for x, y in product((-1, 1), repeat=2):
        g = 1 + x*y
        ri = (1-a)*x - b*y
        rj = -c*x + (1-d)*y
        raw += F(x*y*g, 4)
        total += (b*g + (a*d+b*c) + rj*(a*y+b*x) + ri*(c*y+d*x)
                  + ((1-a)*c - b*d + ri*rj)*g) / 4
    # If the coordinate contraction h_i(j) or the first term of
    # D_j rho_i is transposed individually, the identity fails.
    assert total == raw and total + c - b != raw and total + b - c != raw
    print("asymmetric contact", raw, "wrong orders", total + c - b, total + b - c)

def endpoint():
    # Multiply positive matrices directly. The log derivative in the
    # coupling is zero. The ratio before logs is strictly above one.
    for w in (4, 8, 16):
        r = F(w-1, w)
        diag, off = F(1), F(0)
        for step in range(1, 2*w+1):
            diag, off = ((diag*(1+r)+off*(1-r))/2,
                         (off*(1+r)+diag*(1-r))/2)
            if step == w:
                trace = 2*diag
        assert trace == 1 + r**w and trace**2 > 2*diag
        assert trace - 1 > F(1,4)
        print("constant transfer", w, "one-site heat above top", trace - 1)

if __name__ == "__main__":
    for side in (2, 4):
        anchor(side)
    second_score()
    endpoint()
