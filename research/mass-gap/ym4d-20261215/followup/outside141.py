"""Finite exact controls for VB141. Standard library only. Run with assertions."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

assert __debug__


def bridge(r, beta, u):
    """A unit vector in each of Hermite degrees one and three."""
    v = r / (beta * (1-r*r))
    w = v * ((1-u)**2 + u*u + 2*u*(1-u)*r) + u*(1-u)/beta
    wp = (1-2*u)*(1/beta-2*v*(1-r))
    cx, cy = v*(1-u+u*r), v*(u+(1-u)*r)
    t, tp = cx**2/(v*w), -2*cx*(1-r)/w - (cx**2/(v*w))*wp/w
    # Direct Gram for predictors of H1+H3 and H1−2H3, including the cross term.
    A = (t+t**3, t-2*t**3, t+4*t**3)
    D = ((t+3*t**3)/w, (t-6*t**3)/w, (t+12*t**3)/w)
    det = A[0]*A[2] - A[1]**2
    assert det == 9*t**4
    trace = (D[0]*A[2]+D[2]*A[0]-2*D[1]*A[1])/det
    assert trace == 4/w == -4*beta*tp/t
    assert trace != D[0] + D[2] or u != Q(1, 4)
    # Antiderivative of 1/(beta*w) is log[(r+(1-r)u)/(1-(1-r)u)].
    assert 1/(beta*w) == (1-r)/(r+(1-r)*u)+(1-r)/(1-(1-r)*u)
    a, b = beta/u, beta/(1-u)
    Jx, Jy = a*a*(v-cx*cx/w), b*b*(v-cy*cy/w)
    assert a+b-Jx-Jy == 1/w
    gamma = Jx-Jy-a+b
    # One-dimensional compression of H1+H3. It is not an invariant space.
    p = t*t/(1+t*t)
    I = (1+2*p)/w
    Ip = 4*t*tp/((1+t*t)**2*w)-I*wp/w
    residual = 4*p*(1-p)/w**2
    assert residual > 0 and beta*Ip == gamma*I-residual
    assert beta*Ip != gamma*I
    if u == Q(1, 2):
        assert t == r and gamma == 0 and Ip < 0
    else:
        assert beta*Ip != -gamma*I-residual


def volume_test():
    for r, beta, u in product([Q(1, 2), Q(10, 11), Q(499, 500)],
                              [Q(2), Q(7, 3)], [Q(1, 100), Q(1, 4), Q(1, 2), Q(3, 4)]):
        bridge(r, beta, u)
    # Compare the Gaussian heat and all-wait ratios on a collapsing and gapped scale.
    for m in (10, 20, 40):
        gapped, slow = Q(m-1, m), Q(m*m-1, m*m)
        M = 10*m
        assert gapped**(2*M)/(1-gapped**(2*M)) < Q(1, 625)
        assert slow**(2*M) > Q(1, 625)
        for r, wait in product((gapped, slow), (0, 1, 100*m)):
            assert r**(2*(wait+M))/r**(2*wait) == r**(2*M)
    # A bit with arbitrarily small stationary probability and its normalized centered mode.
    p = Q(1, 2**256)
    r = Q(9999, 10000)
    f = (-p, 1-p)
    weights = (1-p, p)
    P = [[r*(i == j)+(1-r)*weights[j] for j in range(2)] for i in range(2)]
    assert sum(x*y for x,y in zip(weights, f)) == 0
    assert all(sum(row[j]*f[j] for j in range(2)) == r*f[i] for i,row in enumerate(P))
    assert sum(P[i][i] for i in range(2)) == 1+r
    print('Gram determinant, signed residual, Gaussian and rare-level controls passed')


def angular_bridge():
    # Independent Gaussian axes with distinct rates. The angular score is nonzero.
    for r, t, beta, u in product((Q(1,2), Q(99,100)), (Q(4,5), Q(1,3)),
                                  (Q(2), Q(31,10)), (Q(1,100), Q(1,4), Q(1,2), Q(97,100))):
        def pair(s):
            v = s/(beta*(1-s*s))
            w = v + u*(1-u)*(1/beta-2*v*(1-s))
            wp = (1-2*u)*(1/beta-2*v*(1-s))
            return v,w,wp
        def precision(s, x):
            return beta*(1-s)/(s+(1-s)*x)
        v,w,wp = pair(r)
        _,y,yp = pair(t)
        l, h = 1-u+u*r, u+(1-u)*r
        K = v*l*h*y/(w*w)
        Kp = K*((r-1)/l + (1-r)/h + yp/y - 2*wp/w)
        forward = -K*(precision(r,u)-precision(t,u))
        reverse = -K*(precision(r,1-u)-precision(t,1-u))
        assert beta*Kp == forward-reverse and forward != 0 and reverse != 0
        assert (Kp == 0) == (u == Q(1,2))
        assert beta*Kp != forward+reverse
    print('Forward and reverse angular responses passed')


def constants():
    B, eta = Q(100), Q(1, 100)
    assert 4/(Q(2, 5)**2 - 8/B) == 50
    assert 100*(1+32/B) <= 200 and 100*16*8/B**2 <= 2
    assert 400*4*eta/100 == Q(16, 100)
    assert 2 > 1 + Q(16, 100)
    assert Q(31, 20)/eta/25 > 6
    assert Q(49,100)*4*Q(31,20) > 3
    assert Q(49,100) < Q(1,2)
    assert Q(32, 11)-1 == Q(21, 11)
    # Tangent lower bounds at small radius and near unit radius.
    assert Q(81, 100)*(1-eta)/(Q(3, 10)+17*eta) > Q(17, 10)
    assert 1-Q(24, 500) > Q(9, 10)
    assert 72*Q(1, 10**5)+2 < 3
    assert 4*34**2 * Q(2,10**5) < Q(1,4)
    for beta, c in product((Q(1), Q(100), Q(10000)), (1000, 5000)):
        u = 1/(beta*c*c)
        assert u*beta/(1-u) < Q(2, 1000)**2
    # Finite trace loss after restriction of two centered orthogonal directions.
    # First two columns of the signed Hadamard basis excluding the constant.
    f = [(1, 1, -1, -1), (1, -1, 1, -1)]
    for size in (2, 3):
        q = Q(size, 4)
        R = [[Q(fi[i])-Q(sum(fi[:size]), size) for i in range(size)] for fi in f]
        trace = sum(z*z for row in R for z in row)/4
        outside_mass = 2*(1-q)
        assert 2-trace <= 2*outside_mass
        assert 2-trace > outside_mass
    print('Gaussian tail, rank threshold, curvature constants and recentering passed')


def finite_force():
    # Signed two-channel algebra. The adjoint block is distinct from the scalar block.
    r = Q(99, 100)
    A = [[Q(1, 2), Q(1, 6)], [Q(1, 6), Q(1, 3)]]
    rho = Q(2, 3)
    S, f = [Q(1), Q(-2)], [1, -1]

    def evolve(x):
        return [sum(a*b for a,b in zip(row, x)) for row in A]

    def solve(z, b):
        x, y = z-A[0][0], z-A[1][1]
        d = x*y-A[0][1]**2
        return [(y*b[0]+A[0][1]*b[1])/d, (x*b[1]+A[1][0]*b[0])/d]

    def trunc(z, b, length):
        v = [Q(0), Q(0)]
        for _ in range(length):
            v = [(x+y)/z for x,y in zip(b, evolve(v))]
        return v

    def response(t):
        first = evolve([x*y for x,y in zip(f,t)])
        return [a-r*b*c for a,b,c in zip(first, f, evolve(t))]

    t = solve(1, S)
    v = solve(r, response(t))
    assert all(r*x-y == w for x,y,w in zip(v, evolve(v), response(t)))
    assert response(t) != [0,0] and v != solve(1, response(t))
    for length in (1, 4, 21, 110):
        u = trunc(r, response(trunc(1, S, length)), length)
        bound = ((rho/r)**length*max(map(abs,v))
                 + (1+r)*rho**(length+1)*max(map(abs,t))/(r-rho))
        assert 0 < max(abs(x-y) for x,y in zip(v,u)) <= bound
        if length == 110:
            assert bound < Q(1,10**14)
    print('Adjoint force sign, inverse factor and double truncation passed')


def angular():
    # Haar SU(2) moments of the scalar coordinate are Catalan(l) / 4^l.
    # Recover raw tilt character moments from them independently of the Bessel formula.
    def moment(k):
        return Q(0) if k % 2 else Q(comb(k, k//2), 4**(k//2)*(k//2+1))

    for j in range(9):
        for n in range(17):
            # chi_j = U_j(cos theta).
            lhs = sum((-1)**l*comb(j-l, l)*2**(j-2*l)*moment(n+j-2*l)
                      for l in range(j//2+1)) / ((j+1)*factorial(n))
            k = (n-j)//2
            rhs = Q(0) if n < j or (n-j)%2 else Q(1, 2**n*factorial(k)*factorial(k+j+1))
            assert lhs == rhs
            if j == 2:
                assert lhs == (4*moment(n+2)-moment(n))/(3*factorial(n))
    print('SU(2) character normalization and tilt coefficients passed')


if __name__ == '__main__':
    volume_test()
    angular_bridge()
    constants()
    angular()
    finite_force()
