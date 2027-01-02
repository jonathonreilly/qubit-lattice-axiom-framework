#!/usr/bin/env python3
"""Row 2438 (cmtex-slab-check). GUIDE (floating point) for the conditional trace
implication: K = sum_ab pi_ab |f_a><f_b|, <1,f_a> = 1, ||f_a||^2 <= e^(1/16),
h(K) = 2 log Tr K^2 - log Tr K^4.
 (i)   symmetric pi: random search for the largest h; the extremal two-function example;
 (ii)  non-symmetric pi: the same search (the written proof does not cover it);
 (iii) the two-state channel: h(K tensor diag(1,q)) - h(K) = 2 log(1+q^2) - log(1+q^4).
"""
import numpy as np
rng = np.random.default_rng(2438)
EPS = np.exp(1 / 16) - 1


def h_of(pi, F):
    # F: rows = coordinates of f_a in an orthonormal basis whose first vector is 1
    G = F @ F.T
    M = pi @ G                      # Tr K^j = Tr (pi G)^j
    M2 = M @ M
    return 2 * np.log(np.trace(M2)) - np.log(np.trace(M2 @ M2))


def sample(n, d, sym):
    Phi = rng.normal(size=(n, d))
    Phi /= np.linalg.norm(Phi, axis=1, keepdims=True)
    Phi *= np.sqrt(EPS * rng.uniform(0.2, 1.0, size=(n, 1)) ** rng.choice([0.0, 1.0]))
    F = np.hstack([np.ones((n, 1)), Phi])
    pi = rng.exponential(size=(n, n)) ** rng.choice([1.0, 4.0])
    if sym:
        pi = pi + pi.T
    pi /= pi.sum()
    return pi, F


for sym in (True, False):
    best = -1.0
    for _ in range(40000):
        n = int(rng.integers(2, 7))
        d = int(rng.integers(1, 6))
        pi, F = sample(n, d, sym)
        best = max(best, h_of(pi, F))
    print("random search, pi %s: largest h = %.6f  (bound 2/225 = %.6f)"
          % ("symmetric" if sym else "NOT symmetric", best, 2 / 225))

# extremal symmetric example: f = 1 +- phi, ||phi||^2 = EPS, pi = (delta_11 + delta_22)/2
F = np.array([[1.0, np.sqrt(EPS)], [1.0, -np.sqrt(EPS)]])
pi = np.diag([0.5, 0.5])
print("two-function example: h = %.6f ; 2 log(1+eps^2) - log(1+eps^4) = %.6f ; eps = %.6f"
      % (h_of(pi, F), 2 * np.log(1 + EPS ** 2) - np.log(1 + EPS ** 4), EPS))
pi = np.array([[0.0, 0.5], [0.5, 0.0]])
M = pi @ (F @ F.T)
print("off-diagonal symmetric pi: eigenvalues of K =", np.sort(np.linalg.eigvals(M).real),
      " h = %.6f (a negative eigenvalue is present)" % h_of(pi, F))

print("two-state channel: excess = 2 log(1+q^2) - log(1+q^4)")
for q in (0.99, 0.9, 0.5, 0.1, 0.05, 0.0236, 0.0224, 0.01):
    print("  q = %-7g excess = %.6f" % (q, 2 * np.log(1 + q * q) - np.log(1 + q ** 4)))
print("  log 2 = %.6f ; budgets 1/900 = %.6f, 1/1000 = %.6f" % (np.log(2), 1 / 900, 1 / 1000))
