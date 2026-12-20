"""OR117 (12), exact matrix-polynomial coefficient check."""
from fractions import Fraction as Q

lam = [Q(3, 2), Q(1, 3), Q(1, 3), Q(1, 8)]
n = len(lam)
G = [[Q((i + 1) * (k + 1) - 3, 7) for k in range(n)] for i in range(n)]


def trace_expansion(power):
    # Coefficients of (diag(lam)+tG)^power via multiplication modulo t^3.
    C = [[[Q(a == 0 and i == k) for k in range(n)]
          for i in range(n)] for a in range(3)]
    for _ in range(power):
        C = [[[C[a][i][k] * lam[k]
               + (sum(C[a-1][i][u] * G[u][k] for u in range(n)) if a else 0)
               for k in range(n)] for i in range(n)] for a in range(3)]
    return [sum(M[i][i] for i in range(n)) for M in C]


for j in [4, 6, 8, 12, 16, 32]:
    x = lam[0]
    r = range(1, n)
    linear = G[0][0]
    quadratic = sum(G[k][0]**2 / (x-lam[k]) for k in r)
    top2 = j*x**(j-1)*quadratic + j*(j-1)*x**(j-2)*linear**2/2
    raw = trace_expansion(j)
    direct = 2*(raw[2]-top2)
    lower = j*sum(G[i][k]**2 * sum(lam[i]**a * lam[k]**(j-2-a)
                                  for a in range(j-1)) for i in r for k in r)
    mixed = 2*j * sum(lam[k]**(j-1)*G[k][0]**2/(x-lam[k]) for k in r)
    assert lower - mixed == direct
    assert lower != direct and lower + mixed != direct
print("OR117 repeated-eigenvalue Hessian and top-subtraction controls pass")
