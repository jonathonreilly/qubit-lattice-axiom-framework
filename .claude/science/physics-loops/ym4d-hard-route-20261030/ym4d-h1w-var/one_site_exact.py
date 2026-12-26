"""Exact polynomial integrals for the one-site, beta=2 falsifier.

The printed comparisons are an external arithmetic check. The accompanying
Lean file asks its kernel to check the same two strict integer inequalities.
"""

from math import comb, factorial, prod


BETA = 2
DEGREE = 24


def odds(m):
    return prod(range(1, m + 1, 2))


def radial_rows(degree, x):
    # Integral of (1-c^2)^p c^s times the Taylor polynomial of exp(x*c).
    largest = 2 * degree + 1 + (degree + 1) // 2
    scale = factorial(degree) * 2**largest * factorial(largest + 1)
    rows = []
    for s in (0, 1):
        row = []
        for p in range(2 * degree + 2):
            value = 0
            for u in range(s, degree + 1, 2):
                v = (u + s) // 2
                order = p + v
                value += (x**u * (factorial(degree) // factorial(u))
                          * odds(2*p + 1) * odds(2*v - 1)
                          * 2**(largest - order)
                          * (factorial(largest + 1) // factorial(order + 1)))
            row.append(value)
        rows.append(row)
    return scale, rows[0], rows[1]


def angular_row(degree, x, j, scale):
    # Eigenvalue for P_(2j) of the Taylor polynomial of one pair kernel.
    return [(-1)**(k + j) * x**k * 2**(k - j) * comb(2*j, j)
            * (factorial(k) // factorial(k-j))
            * (scale // odds(2*k + 2*j + 1)) for k in range(j, degree+1)]


def integrals(beta, degree):
    radial_scale, r, c = radial_rows(degree, 2*beta)
    angular_scale = odds(4*degree+1)
    f = [3*beta*r[p] - 6*beta*c[p] + 2*beta**2*r[p+1]
         for p in range(2*degree+1)]
    z, numerator = 0, 0
    for j in range(degree+1):
        values = list(enumerate(angular_row(degree, 2*beta, j, angular_scale), start=j))
        for k, a in values:
            for ell, b in values:
                pair = (4*j+1)*a*b*r[k+ell]
                for m, d in values:
                    common = pair*d*r[ell+m]
                    z += common*r[k+m]
                    numerator += common*f[k+m]
    return z, numerator, (angular_scale*radial_scale)**3


def main():
    beta, degree = BETA, DEGREE
    x = 2*beta
    z, numerator, scale = integrals(beta, degree)
    # The uniform error of the product of six weights is <= eps_num/eps_den.
    eps_num = 7 * 3**(3*x) * x**(degree+1)
    eps_den = factorial(degree+1)
    if 100*x**(degree+1) > eps_den:
        raise ArithmeticError("The Taylor error exceeds the fixed threshold.")
    if eps_den*z <= eps_num*scale:
        raise ArithmeticError("The lower bound on the mass is nonpositive.")
    # Write D > -1/40 and D < -1/50 as tests on unnormalized integrals.
    for denominator, desired_sign in ((40, 1), (50, -1)):
        center = denominator*numerator + 3*z
        bound = denominator*(9*beta + 2*beta**2) + 3
        if desired_sign*center*eps_den <= bound*eps_num*scale:
            raise ArithmeticError(f"The comparison with -1/{denominator} failed.")
    print("External integer checks pass: n=1, beta=2, -1/40 < D < -1/50.")
    print("Polynomial degree 24. No floating-point operations. Kernel replay separate.")


if __name__ == "__main__":
    main()
