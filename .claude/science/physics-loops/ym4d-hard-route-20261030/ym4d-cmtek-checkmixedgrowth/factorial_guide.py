# Guide only (not a proof step): check n^{A n} (n!)^h <= E^n ((A+h)n)! with E = 271828/100000 < e,
# i.e. the claimed inequality n^{An}/((A+h)n)! <= e^n/(n!)^h with a slightly smaller base. Exact integers.
from math import factorial
bad = []
for A in range(0, 7):
    for h in range(0, 7):
        for n in range(1, 13):
            lhs = n**(A*n) * factorial(n)**h * 100000**n
            rhs = 271828**n * factorial((A+h)*n)
            if lhs > rhs: bad.append((A, h, n))
print("cases", 7*7*12, "violations", len(bad), bad[:5])
