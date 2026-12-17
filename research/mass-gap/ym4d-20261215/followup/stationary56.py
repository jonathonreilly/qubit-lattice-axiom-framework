"""Finite tests of ST56. Run with Python 3 and NumPy. No Wilson data."""
from fractions import Fraction
from itertools import product
from math import prod, tanh, log, sqrt
import numpy as np

H = 5
tol = 2e-11
power = np.linalg.matrix_power
norm = np.linalg.norm


def close(x, y):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def schatten(x, p):
    return norm(np.linalg.svd(x, compute_uv=False), ord=p)


def psd(x):
    assert np.linalg.eigvalsh((x + x.T) / 2)[0] >= -tol


def window(pi, p, s, erase):
    """Enumerate the two observed sites, including state-dependent erasure."""
    n = len(pi)
    joint = np.zeros((n*n + 1, n, n))
    for z in product(range(n), repeat=H+1):
        mass = pi[z[0]] * prod(p[a, b] for a, b in zip(z, z[1:]))
        i, j = z[s], z[H-s]
        loss = erase * (1 + ((i+j+s) % 4)) / 4
        joint[i*n+j, z[0], z[-1]] += mass*(1-loss)
        joint[-1, z[0], z[-1]] += mass*loss
    close(joint.sum(0), pi[:, None]*power(p, H))
    good = np.zeros((n, n))
    counts = []
    for i, j in product(range(n), repeat=2):
        record = joint[i*n+j]
        close(record.T, joint[j*n+i])
        # Product of true oriented marginals with one factor of its mass.
        term = np.outer(record.sum(1), record.sum(0))/record.sum()
        close(term, record)
        good += term
        if i <= j:
            counts.append(record.sum(1) + (joint[j*n+i].sum(1) if i < j else 0))
    if erase:
        counts.append(joint[-1].sum(1))
    counts = np.array(counts)
    root = np.sqrt(counts.sum(1))
    a = counts / root[:, None] / np.sqrt(pi)[None, :]
    g = good / np.sqrt(np.outer(pi, pi))
    close(a @ np.sqrt(pi), root)
    psd(a.T @ a - g)
    return a, g, counts


def finite():
    pi = np.array([.52, .31, .17])
    n = len(pi)
    eye = np.eye(n)
    # Reversible, nonuniform and with two distinct nonconstant eigenvalues.
    flux = np.array([[0, .0008, .0004], [.0008, 0, .0002], [.0004, .0002, 0]])
    p = eye + (flux - np.diag(flux.sum(1))) / pi[:, None]
    root = np.sqrt(pi)
    r = p * root[:, None] / root[None, :]
    close(r, r.T)
    eig, base = np.linalg.eigh(r)
    rho = eig[-2::-1]
    assert rho[0] > rho[1] > 0
    centered = eye - np.outer(root, root)
    print("Row eigenvalues", *(f"{x:.9f}" for x in rho))
    for eps in (0., .025):
        walls = [window(pi, p, s, eps) for s in (1, 2)]
        for a, g, _ in walls:
            d = eye - power(r, H)
            h = eye - a.T @ a
            psd(d - h + eps*eye)
            psd(2*h - d)
            bad = power(r, H) - g
            assert norm(bad, ord=2) <= eps + tol
            if eps:
                assert norm(r @ (a.T @ a) - (a.T @ a) @ r) > 1e-9
                # A one-block stationary price can miss the spectral price.
                assert root @ bad @ root < norm(bad, ord=2) - 1e-8
        for j in (0, 1, 6, 37):
            half = (base * eig**(j/2)) @ base.T
            for a, g, _ in walls:
                bad = power(r, H) - g
                sandwich = half @ bad @ half
                for order in (2, 4, 8):
                    close(np.trace(power(sandwich, order)),
                          np.trace(power(bad @ power(r, j), order)))
                    assert schatten(sandwich, order) <= eps*schatten(power(r, j+H), order) + tol
            for ii in (0, 1):
                a, _, left = walls[0]
                b, _, right = walls[ii]
                # Join raw endpoint counts across the true chain, subtract product.
                pair = left @ power(p, j) @ (right / pi[None, :]).T
                if j:
                    wrong = (left / pi[None, :]) @ power(p, j) @ right.T
                    assert norm(wrong-pair) > 1e-6
                independent = np.outer(left.sum(1), right.sum(1))
                w = (pair-independent) / np.sqrt(independent)
                close(w, a @ centered @ power(r, j) @ centered @ b.T)
                close(norm(w)**2, np.sum((pair-independent)**2 / independent))
                sv = np.linalg.svd(w, compute_uv=False)[:n-1]
                assert np.all(sv <= rho**j + tol)
                assert np.all(sv + tol >= (1-2*(1-rho**H+eps))*rho**j)
                if j == 0:
                    assert (1-sv[0])/2-eps <= 1-rho[0]**H + tol
                    assert 1-rho[0]**H <= 2*(1-sv[0]) + tol
                for order in (2, 4, 8):
                    x = norm(rho**(j+H), ord=order)
                    y = schatten(w, order)
                    err = eps * (1+x**order)**(1/order)
                    assert x <= y + err + (2*sqrt(x*err) if ii else 0) + tol
                    assert x <= y + (3+2*sqrt(2))*err + tol
                    if j:
                        assert y <= norm(rho**j, ord=order) + tol
                if j == 37 and ii:
                    print(f"Erasure cap {eps:.3f}, shifted singular values {sv[0]:.9f}, {sv[1]:.9f}, chi-square {norm(w)**2:.9f}")


def noncommuting():
    # A stacked contraction with noncommuting errors. Dropping the price fails.
    root = np.diag([1., .7, .5])
    xmat = root @ root
    rows = []
    for v in (np.array([1., 2., -1.]), np.array([2., 1., 1.])):
        z = .12*v[:, None]
        eig, vec = np.linalg.eigh(xmat - z @ z.T)
        d = (vec * np.sqrt(eig)) @ vec.T
        b, c = np.linalg.solve(root, d), np.linalg.solve(root, z)
        close(b @ b.T + c @ c.T, np.eye(3))
        close(b @ d + c @ z.T, root)
        rows.append((b, c, d, z))
    w = rows[0][2] @ rows[1][2].T
    assert norm(w - w.T) > .001
    for order in (2, 4, 8):
        q = order/(order-1)
        x, y = schatten(xmat, order), schatten(w, order)
        e = max(schatten(z @ z.T, order) for _, _, _, z in rows)
        m = power(xmat/x, order-1)
        slack = []
        for b, c, d, z in rows:
            ti = np.trace(power(xmat/x, order) @ c @ c.T)
            slack.append(ti)
            assert schatten(np.sqrt(m) @ b, 2*q)**(2*q) <= 1-ti+tol
            assert abs(np.trace(m @ c @ z.T @ root)) <= sqrt(x*ti*e)+tol
        t = sum(slack)/2
        assert abs(np.trace(m @ rows[0][0] @ w @ rows[1][0].T)) <= y*sqrt(1-t)+tol
        assert y < x <= sqrt(y*y+4*x*e)+e+tol
        assert x <= y+(3+2*sqrt(2))*e+tol
    print(f"Noncommuting comparison p=8, x {x:.9f} > y {y:.9f}, error norm {e:.9f}")


def likelihood():
    # Each orientation may have unequal endpoint marginals.
    joint = np.array([[11., 3., 1.], [4., 7., 5.]])
    joint /= joint.sum()
    d = max(abs(log(joint[0, i]*joint[1, j]/(joint[1, i]*joint[0, j])))
            for i, j in product(range(3), repeat=2))
    corr = joint / np.sqrt(np.outer(joint.sum(1), joint.sum(0)))
    c = np.linalg.svd(corr, compute_uv=False)[1]
    assert tanh(d/8) < c <= tanh(d/4)
    print(f"Conditional correlation {c:.9f}, bound {tanh(d/4):.9f}, false halved exponent {tanh(d/8):.9f}")


def bit():
    # Rational enumeration, including arbitrarily unlikely label histories.
    q = Fraction(1, 10**7)
    pi = [1-q, q]
    j = 19
    for lam in (Fraction(9999, 10000), Fraction(4, 5)):
        def step(i, k):
            return (lam if i == k else 0) + (1-lam)*pi[k]
        b = []
        for s in (1, 2):
            counts = [[0, 0] for _ in range(3)]
            for z in product(range(2), repeat=H+1):
                mass = pi[z[0]]*prod(step(i, k) for i, k in zip(z, z[1:]))
                counts[z[s]+z[H-s]][z[0]] += mass
            squared = sum((row[1] - q*sum(row))**2/sum(row) for row in counts)/(q*(1-q))
            assert squared == (lam**(2*s) + lam**H)/2
            b.append(squared)
        c2 = lam**(2*j)*prod(b)
        assert c2 > lam**(2*(j+H))  # Independent product would instead give zero.
        if lam > Fraction(99, 100):
            assert c2 > Fraction(99, 100)
        else:
            assert c2 < Fraction(1, 1000)
        print(f"Rare bit q={float(q):.1e}, eigenvalue {float(lam):.4f}, shifted correlation {sqrt(c2):.9f}")


if __name__ == "__main__":
    finite()
    noncommuting()
    likelihood()
    bit()
