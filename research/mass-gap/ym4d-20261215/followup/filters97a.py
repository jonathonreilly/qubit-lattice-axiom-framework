"""Exact algebraic controls for SF97a. No sampling, asymptotic check or Wilson fit."""
from fractions import Fraction as Q
from math import comb, factorial as fact


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def laguerre(n):
    return [Q((-1)**j * comb(n+7, n-j), fact(j)) for j in range(n+1)]


def check_laguerre():
    for n in range(16):
        a = laguerre(n)
        d = fact(n+7) // fact(n)
        for k in range(n+1):
            raw = sum(c * fact(7+j+k) for j,c in enumerate(a))
            if k < n:
                check(raw == 0, ("orthogonality", n, k))
            else:
                check(raw * a[k] == d, ("norm", n))
        for s in (Q(0), Q(1,19), Q(4,3), Q(7)):
            lhs = sum(c * fact(7+j)/(1+s)**(8+j) for j,c in enumerate(a))
            rhs = d * s**n / (1+s)**(8+n)
            check(lhs == rhs, ("Laplace coefficient", n,s))
            if n:
                check(lhs != d * s**n / (1+s)**(7+n) or s == 0, "wrong power")
    print("Laguerre moments and Laplace coefficients agree through degree 15")


def cosine_polynomial(n):
    # Integer coefficients, numerator of the square of the bracket in (6).
    out = [n] + [0]*(n-1)
    p, q = [1], [-1,2]
    for j in range(1,n):
        for k,a in enumerate(q):
            out[k] += 2*(n-j)*a
        v = [0]*(len(q)+1)
        for k,a in enumerate(q):
            v[k] -= 2*a
            v[k+1] += 4*a
        for k,a in enumerate(p):
            v[k] -= a
        p,q = q,v
    return out


def check_geometric():
    # Rational points on the circle, compare geometric sum to polynomial evaluation.
    for n in range(1,32):
        coeff = cosine_polynomial(n)
        check(sum(map(abs,coeff)) <= n*n*7**(n-1), ("coefficient cost",n))
        for a,b in ((1,0),(0,1),(3,4),(5,-12),(21,20)):
            r = Q(a*a-b*b,a*a+b*b)
            t = Q(2*a*b,a*a+b*b)
            x = (1+r)/2
            u,v = Q(1),Q(0)
            g,h = Q(0),Q(0)
            for _ in range(n):
                g,h = g+u,h+v
                u,v = u*r-v*t,u*t+v*r
            poly = sum(c*x**j for j,c in enumerate(coeff))
            check(poly == g*g+h*h, ("shifted cosine",n,a,b))
            check(0 <= poly**6 <= n**12, ("unit envelope",n,a,b))
            if n > 1 and t == 0 and r == 1:
                check(poly != n, "omission of off-diagonal terms")
    print("Cosine expansion and direct geometric sums agree for sizes 1 through 31")


def check_covariance():
    a = [Q(2),Q(-3,2),Q(5,3),Q(-7,4),Q(11)]
    for z in (Q(0),Q(1,7),Q(3,5),Q(1)):
        gram = sum(x*y*z**abs(i-j) for i,x in enumerate(a)
                   for j,y in enumerate(a))
        proj = sum(x*z**i for i,x in enumerate(a))**2
        rem = (1-z*z)*sum(sum(x*z**i for i,x in enumerate(a[j:]))**2
                          for j in range(1,len(a)))
        check(gram == proj + rem, ("innovation decomposition",z))
        check((gram == proj) == (z == 1), "sum/difference swap")
    print("Absolute-difference covariance agrees with innovations, rejects sum kernel")


if __name__ == "__main__":
    check_laguerre()
    check_geometric()
    check_covariance()
