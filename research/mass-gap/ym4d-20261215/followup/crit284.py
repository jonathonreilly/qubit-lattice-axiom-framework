"""CQ284. Finite floating-point checks of the identities, not continuum data."""
from math import atan2, cos, cosh, exp, pi, sin


def phase(t, q, n):
    return n*t + 2*atan2((1+q)*sin(t/2), (1-q)*cos(t/2))


def clark(T, q):
    n = T+1
    angles = []
    for k in range(n+1):
        lo, hi = 0., 2*pi
        for _ in range(64):
            t = (lo+hi)/2
            if phase(t, q, n) < (2*k+1)*pi:
                lo = t
            else:
                hi = t
        angles.append((lo+hi)/2)
    w = [1/(n+(1-q*q)/(1-2*q*cos(t)+q*q)) for t in angles]
    assert abs(sum(w)-1) < 1e-11
    assert all(abs(sum(a*cos(j*t) for a, t in zip(w, angles))) < 1e-11
               for j in range(1, n))
    for x in (0., .2, .5, .9):
        # Sum the node geometric series starting at n.
        s = sum(a*(cos(n*t)-x*cos((n-1)*t))/(1-2*x*cos(t)+x*x)
                for a, t in zip(w, angles))
        assert abs(s-(q-x)/(1-q*x+x**n*(x-q))) < 1e-10
        if x > q:
            assert s < 0  # a slower mode reverses the quadrature sign
    t = angles[0]
    v = [cos((j-T/2)*t) for j in range(n)]
    # Raw moments of a stationary sign. The numerator uses just one shift.
    def moment(lag):
        return sum(v[i]*v[j]*q**abs(i-j+lag) for i in range(n) for j in range(n))
    assert abs(moment(1)/moment(0)-cos(t)) < 1e-12
    if q:
        assert moment(1)/moment(0) > cos(pi/(T+2))
    return t


def check_reference():
    mutation_caught = False
    for m in (.1, .4, .75, 1.):
        for p in (0., .6, 2.):
            lam = (p*p+m*m)**.5
            c = cosh(lam)
            for phi in (-2., -.25, 0., .13, 1.):
                b = sin(phi)/(2*(c-cos(phi)))
                for j in range(-75, 76):
                    t = j*1e-6 if abs(j) < 5 else j/12
                    w = 2*sin(t/2)**2
                    raw = (c-cos(t-phi))/(c-cos(phi))
                    z = raw*(1+b*sin(t))**2
                    assert abs(z-1) <= 7*w/m**4+1e-12
                    if abs(raw-1) > 7*w/m**4+1e-9:
                        mutation_caught = True
                # A discrete set of mass components with weights bounded
                # by the corresponding sixth inverse moment budget.
                for omega in (.01, .1, 1., 3., 8., 17.):
                    t = omega+phi
                    w = 2*sin(t/2)**2
                    K = R = 0.
                    for mass, weight in ((1., 1.), (m, m**6)):
                        A = weight/(omega**2+p*p+mass**2)
                        H = cosh((p*p+mass*mass)**.5)
                        B = sin(phi)/(2*(H-cos(phi)))
                        K += A
                        R += A*(H-cos(omega))/(H-cos(phi))*(1+B*sin(t))**2
                    ref = R*(1-w/2)**28
                    assert 0 <= ref <= K+1e-12
                    assert K-ref <= 28*w*K+1e-12
            # Check the range-killing step on continuous lags.
            for lag in (-6., -1.01, 1.12, 3., 8.5):
                def ker(t):
                    return exp(-lam*abs(t))/(2*lam)
                assert abs(c*ker(lag)-(ker(lag-1)+ker(lag+1))/2) < 1e-12
    assert mutation_caught


def check_taper(k, s, x):
    # Unit-variance sign at even parity, differenced sign at odd parity.
    h = 3
    alpha = pi/(k+2)
    v = [sin((j+1)*alpha) for j in range(k+1)]
    coeff = [(j*h, s**j*y) for j, y in enumerate(v)]
    if s == -1:
        coeff += [(j+1, -y) for j, y in coeff]
    def cov(lag):
        return sum(a*b*x**abs(i-j+lag) for i, a in coeff for j, b in coeff)
    obs = s*cov(h)-cos(alpha)*cov(0)
    y = s*x**h
    mass = x**h if s == 1 else x**(h-1)*(1-x)**2
    pred = sin(alpha)**2*mass*(1+y**(k+2))/(1-2*y*cos(alpha)+y*y)
    assert abs(obs-pred) < 1e-11 and obs > 0
    if s < 0:
        wrong = sin(alpha)**2*mass*(1+abs(y)**(k+2))/(1+2*y*cos(alpha)+y*y)
        assert abs(obs-wrong) > 1e-9


if __name__ == "__main__":
    for width in (1, 2, 7, 12):
        for keep in (0., .35, .8, .97):
            clark(width, keep)
        for sign in (-1, 1):
            check_taper(width, sign, .72)
    check_reference()
    print("Clark moments, stationary signs, compact covariance and taper checks passed")
