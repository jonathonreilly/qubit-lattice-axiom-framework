# Step 1 of the proof of (b),(c): "Time integrals converge too: for real A, <A(0)A(t)> is convex in t on [0,T]".
# Convexity settles eps -> 0 at fixed T.  For T -> infinity it does not suffice on its own:
#   f_T(t) = e^{-t} + e^{-(T-t)} + 1/T is convex, symmetric about T/2, converges pointwise to e^{-t}, but int_0^T f_T -> 3, not 2.
# With the spectral form (finite box: simple ground state, gap, trace class) it converges.  Two-site example of h, s = 1.
import math
from smallh import phimat

def toy(T, n=200000):
    h = T / n
    f = lambda t: math.exp(-t) + math.exp(-(T - t)) + 1 / T
    return h * (0.5 * f(0) + 0.5 * f(T) + sum(f(k * h) for k in range(1, n)))
for T in (10, 40, 160):
    print("toy f_T, T=%d: int_0^T f_T = %.6f  (limit of the integrand has integral 2)" % (T, toy(T)))

# two sites, full diagonalisation (7 levels per site)
def jacobi(A):
    n = len(A)
    V = [[1.0 if i == k else 0.0 for k in range(n)] for i in range(n)]      # rows of V are eigenvectors
    for sweep in range(60):
        off = sum(A[i][k] ** 2 for i in range(n) for k in range(i + 1, n))
        if off < 1e-24:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                x = A[p][q]
                if abs(x) < 1e-17:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * x)
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                P, Q = A[p], A[q]
                A[p] = [c * a - s * b for a, b in zip(P, Q)]
                A[q] = [s * a + c * b for a, b in zip(P, Q)]
                for r in A:
                    a, b = r[p], r[q]
                    r[p], r[q] = c * a - s * b, s * a + c * b
                P, Q = V[p], V[q]
                V[p] = [c * a - s * b for a, b in zip(P, Q)]
                V[q] = [s * a + c * b for a, b in zip(P, Q)]
    return [A[i][i] for i in range(n)], V

N = 7
ph = phimat(N)
j = 1.2
dim = N * N
H = [[0.0] * dim for _ in range(dim)]
B = [[0.0] * dim for _ in range(dim)]
for a in range(N):
    for b in range(N):
        H[a * N + b][a * N + b] += 0.5 * ((a + 1) ** 2 - 1 + (b + 1) ** 2 - 1)
        for c in range(N):
            B[a * N + b][c * N + b] += ph[a][c]
            B[a * N + b][a * N + c] += ph[b][c]
            for d in range(N):
                H[a * N + b][c * N + d] -= j * ph[a][c] * ph[b][d]
E, V = jacobi(H)
o = sorted(range(dim), key=lambda i: E[i])
E = [E[i] for i in o]
V = [V[i] for i in o]
BV = [[sum(B[r][c] * v[c] for c in range(dim)) for r in range(dim)] for v in V]
M2 = [[sum(V[m][r] * BV[n][r] for r in range(dim)) ** 2 for n in range(dim)] for m in range(dim)]
E = [e - E[0] for e in E]
exact = sum(2 * M2[0][n] / E[n] for n in range(1, dim))
print("two sites, j=%.1f: gap %.5f, chi_box = int over R of <B(0)B(t)> = %.8f" % (j, E[1], exact))
for T in (2, 5, 10, 20, 40):
    Z = sum(math.exp(-T * e) for e in E)
    s = 0.0
    for m in range(dim):
        for n in range(dim):
            d = E[m] - E[n]
            s += M2[m][n] * (T * math.exp(-T * E[n]) if abs(d) < 1e-9 else (math.exp(-T * E[n]) - math.exp(-T * E[m])) / d)
    print("   T=%2d: int_0^T <B(0)B(t)>_T dt = %.8f" % (T, s / Z))
