"""GUIDE only (floats, no proof weight). Row 2057 check of row 2049.

Compares, on small 4D tori, three hand-derived statements used in the
n^2 cancellation of row 2049 (and row 2032 L675-L693):

  (a) double-cubic term: (1/2) E[A_3^2] computed from the original
      plaquette triple form (1/2) sum det(X_a, X_b, X_c) by the Wick rule
      E[det det] = 6 det C, against the regrouped position formula
      (3V/4) sum_r sum_{i != j} [G^2 - G(r+e_j) G(r-e_j)] (4G + A_i).
  (b) ghost square: -(1/2) E tr(N^2) from the edge definitions
      (S_e G d_f^t, tr ad ad = -2 v.w, colour covariance 3G), against
      -(3V/4) sum_{r,i} G B_i^2.
  (c) sum_r G sum_i (A_i^2 + B_i^2) = -2 sum_r G^2 S_r.
  (d) I = sum_{r,i} A_i^2 -> 1 - 4g on large tori (infinite-lattice identity).

Usage: python3 -I vacuum_guide.py
"""
import itertools
import numpy as np

D = 4


def green(b):
    """Mean-zero lattice Green function G_b(r) with symbol 1/lambda."""
    k = 2 * np.pi * np.arange(b) / b
    lam = np.zeros((b,) * D)
    for ax in range(D):
        shape = [1] * D
        shape[ax] = b
        lam = lam + (2 - 2 * np.cos(k)).reshape(shape)
    inv = np.zeros_like(lam)
    nz = lam > 1e-12
    inv[nz] = 1.0 / lam[nz]
    return np.real(np.fft.ifftn(inv))  # (1/V) sum_p e^{ipr}/lambda


def shift(G, ax, s):
    return np.roll(G, -s, axis=ax)  # value at r + s e_ax


def unit(ax):
    v = [0] * D
    v[ax] = 1
    return np.array(v)


def double_cubic_bruteforce(b, G):
    V = b ** D
    # triples of signed links of plaquette at x in plane (mu, nu)
    def plaquette_links(x, mu, nu):
        x = np.array(x)
        return [(+1, mu, x), (+1, nu, x + unit(mu)), (-1, mu, x + unit(nu)), (-1, nu, x)]

    def triples(x, mu, nu):
        L = plaquette_links(x, mu, nu)
        return list(itertools.combinations(L, 3))

    planes = [(mu, nu) for mu in range(D) for nu in range(mu + 1, D)]
    origin_triples = [t for (mu, nu) in planes for t in triples((0,) * D, mu, nu)]
    total = 0.0
    for t in origin_triples:
        for (mu, nu) in planes:
            for xs in itertools.product(range(b), repeat=D):
                for t2 in triples(xs, mu, nu):
                    C = np.zeros((3, 3))
                    for k, (s1, d1, p1) in enumerate(t):
                        for l, (s2, d2, p2) in enumerate(t2):
                            if d1 == d2:
                                r = tuple(((p2 - p1) % b).tolist())
                                C[k, l] = s1 * s2 * G[r]
                    total += np.linalg.det(C)
    return 0.75 * V * total  # (1/2)(1/4) 6 sum det C, times V by translation


def position_formulas(b, G):
    V = b ** D
    A = [shift(G, i, 1) + shift(G, i, -1) - 2 * G for i in range(D)]
    B = [shift(G, i, 1) - shift(G, i, -1) for i in range(D)]
    dc = 0.0
    for i in range(D):
        for j in range(D):
            if i == j:
                continue
            minor = G ** 2 - shift(G, j, 1) * shift(G, j, -1)
            dc += np.sum(minor * (4 * G + A[i]))
    dc *= 0.75 * V
    ghost = -0.75 * V * sum(np.sum(G * B[i] ** 2) for i in range(D))
    S = sum(A)
    lhs = np.sum(G * sum(A[i] ** 2 + B[i] ** 2 for i in range(D)))
    rhs = -2 * np.sum(G ** 2 * S)
    return dc, ghost, lhs, rhs, A, B


def ghost_bruteforce(b, G):
    """-(1/2) E tr(N^2), N_ef = (1/2) ad_{b_e} [S_e G d_f^t] (direct edge sums)."""
    V = b ** D
    total = 0.0
    sites = list(itertools.product(range(b), repeat=D))
    # translation invariance: first edge at origin, sum over all second edges
    for mu in range(D):
        xe, ye = np.zeros(D, int), unit(mu)
        for nu in range(D):
            if nu != mu:
                continue  # colour covariance of b_e, b_f vanishes for different axes
            for xs in sites:
                xf = np.array(xs)
                yf = xf + unit(nu)

                def g(v):
                    return G[tuple((v % b).tolist())]

                # (G d_f^t)(z) = G(z - y_f) - G(z - x_f); S_e sums at x_e, y_e
                SeGdf = (g(xe - yf) - g(xe - xf)) + (g(ye - yf) - g(ye - xf))
                SfGde = (g(xf - ye) - g(xf - xe)) + (g(yf - ye) - g(yf - xe))
                cov = 3 * g(xe - xf)  # E[b_e . b_f]
                total += 0.25 * SeGdf * SfGde * (-2) * cov
    return -0.5 * V * total


def main():
    for b in (3, 4):
        G = green(b)
        dc_bf = double_cubic_bruteforce(b, G)
        dc, ghost, lhs, rhs, _, _ = position_formulas(b, G)
        gh_bf = ghost_bruteforce(b, G)
        print(f"b={b}: double-cubic brute {dc_bf:.12f} formula {dc:.12f} diff {dc_bf - dc:.2e}")
        print(f"b={b}: ghost-square brute {gh_bf:.12f} formula {ghost:.12f} diff {gh_bf - ghost:.2e}")
        print(f"b={b}: sum G(A^2+B^2) {lhs:.12f} vs -2 sum G^2 S {rhs:.12f} diff {lhs - rhs:.2e}")
    for b in (16, 24, 32, 40):
        G = green(b)
        _, _, _, _, A, _ = position_formulas(b, G)
        I = sum(np.sum(a ** 2) for a in A)
        g = G[(0,) * D]
        print(f"b={b}: g_b={g:.6f} I_b={I:.6f} 1-4g_b-I_b={1 - 4 * g - I:+.3e}")


if __name__ == "__main__":
    main()
