# exact integer pre-check of the Lean statements (row 2328)
def UV(M, s, n):
    u, v = 1, 1
    for _ in range(n): u, v = M*u + (M*v + s*u), M*v + s*u
    return u
sig = 1936 + 49*144
for L in (8, 16, 32, 64, 128, 256):
    k = L//2; M = 49*L*L
    U = UV(M, sig, k-1)
    lhs = 50*L*M**(k-1)
    print(L, lhs >= U, float(lhs)/float(U) if U < 10**300 else (lhs*1000//U)/1000)
# sanity: U_n(1+s/2) small cases vs Chebyshev
from fractions import Fraction as F
def cheb(n, c):
    a, b = F(1), 2*c
    if n == 0: return a
    for _ in range(n-1): a, b = b, 2*c*b - a
    return b
for n in range(6):
    M, s = 7, 3
    print(n, F(UV(M, s, n), M**n) == cheb(n, 1 + F(s, M)/2))
