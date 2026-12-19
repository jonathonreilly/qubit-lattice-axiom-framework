# GUIDE ONLY (floating point; not a proof step).
# Finite analogue of Lemma A, Theorem 1 and Corollary 2 of repair.md.
#   P(x,y) = S(x,y)^2 / sum S^2, S symmetric PSD (m x m); channel k(y,z) row-stochastic (m x r).
#   (i)   A = sum sqrt(P(x,z)P(x',z')P(x',z)P(x,z')) = E_{z,z'} BC(P_{X|z},P_{X|z'})^2
#   (ii)  A >= (1 - TV)^4, TV = TV(P_XZ, P_X x P_Z)
#   (iii) 2 TV <= 2 sqrt(t_K) + t_K + sum_{i,j<=K} c_i c_j Delta_ij
import numpy as np
rng = np.random.default_rng(2508)
w1 = w2 = w3 = -1e9
for trial in range(3000):
    m = int(rng.integers(2, 8)); r = int(rng.integers(2, 8))
    Am = rng.normal(size=(m, m)); S = Am @ Am.T
    s, phi = np.linalg.eigh(S); order = np.argsort(-s); s = s[order]; phi = phi[:, order]
    c = s / np.sqrt(np.sum(s**2))
    Pxy = S**2 / np.sum(S**2); w = Pxy.sum(axis=1)
    k = rng.random(size=(m, r)) ** rng.uniform(0.5, 4.0); k /= k.sum(axis=1, keepdims=True)
    Pxz = Pxy @ k; pz = Pxz.sum(axis=0)
    R = np.sqrt(Pxz)
    Hm = R @ R.T                                   # sum_z sqrt(P(x,z)P(x',z))
    A = np.sum(Hm**2)
    post = Pxz / pz[None, :]                       # P(x|z)
    BC = np.sqrt(post).T @ np.sqrt(post)           # BC(z,z')
    A2 = pz @ (BC**2) @ pz
    TV = 0.5 * np.sum(np.abs(Pxz - np.outer(w, pz)))
    w1 = max(w1, abs(A - A2)); w2 = max(w2, (1 - TV)**4 - A)
    K = int(rng.integers(1, m + 1))
    tK = np.sum(c[K:]**2)
    tot = 0.0
    for i in range(K):
        for j in range(K):
            Hij = (phi[:, i] * phi[:, j]) @ k      # H(phi_i phi_j)(z)
            tot += c[i] * c[j] * np.sum(np.abs(Hij - (pz if i == j else 0.0)))
    w3 = max(w3, 2 * TV - (2 * np.sqrt(tK) + tK + tot))
print("(i)   max |A - E BC^2|            :", w1)
print("(ii)  max (1-TV)^4 - A            :", w2, "(<= 0 means no violation)")
print("(iii) max 2TV - bound of Theorem 1:", w3, "(<= 0 means no violation)")
