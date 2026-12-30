"""ST284. Finite floating-point identities and deliberate defective controls."""
from cmath import exp as cexp
from math import atan2, cos, exp, pi, sin, sqrt


def moments(k):
    a = [sin(2.71*j+.7)+1j*cos(1.38*j) for j in range(k+1)]
    n = 2*k+8
    # Direct integration by roots of unity, above the alias threshold.
    integral = 0.
    for j in range(n):
        t = 2*pi*j/n
        f = sum(v*cexp(1j*t*i) for i, v in enumerate(a))
        integral += abs(f)**2*(1-cos(t))**2/n
    b = [0]+a+[0]
    inside = sum(abs(b[j]-.5*(b[j-1]+b[j+1]))**2 for j in range(1, k+2))
    assert abs(integral-inside-.25*(abs(a[0])**2+abs(a[-1])**2)) < 1e-10
    assert abs(integral-inside) > .1  # dropping the outer coefficients fails
    N = k+2
    A = cos(pi/N)
    top = [sqrt(2/N)*sin(pi*j/N) for j in range(1, N)]
    h = sum(t*x for t, x in zip(top, a))
    u = [x-t*h for t, x in zip(top, a)]
    def form(z):
        return sum(abs(v)**2 for v in z)-sum(
            (x.conjugate()*y).real for x, y in zip(z, z[1:]))
    defect = form(a)-(1-A)*sum(abs(v)**2 for v in a)
    assert form(u) <= 1.5*defect + 1e-10


def root(T, q):
    lo, hi = 0., pi
    for _ in range(64):
        t = (lo+hi)/2
        total = (T+1)*t+2*atan2((1+q)*sin(t/2), (1-q)*cos(t/2))
        if total < pi:
            lo = t
        else:
            hi = t
    return (lo+hi)/2


def plane(T, q, x):
    theta = root(T, q)
    v = [cos((j-T/2)*theta) for j in range(T+1)]
    def moment(h):
        return sum(a*b*x**abs(i-j+h)
                   for i, a in enumerate(v) for j, b in enumerate(v))
    d = cos(theta)*moment(0)-moment(1)
    boundary = (q-x)*v[0]*sum(y*x**j for j, y in enumerate(v))
    assert abs(d-boundary) < 1e-9
    if q == 0:
        gain = x*sin(theta)**2*(1+x**(T+2))/(1-2*x*cos(theta)+x*x)
        assert abs(d+gain) < 1e-9
        if x == 1:
            assert abs(gain-(1+cos(theta))) < 1e-10
    if x > q:
        assert d < -1e-8  # a mode beyond the assumed endpoint reverses the sign


def even_window(d, N):
    # Even coefficients with negative short lags, on a stationary sign.
    alpha = pi/N
    v = [sin((i+1)*alpha) for i in range(N-1)]
    a = [(-1.2)**min(i, d-i) for i in range(d+1)]
    z = [.0]*(N+d-1)
    for i, value in enumerate(v):
        for j, weight in enumerate(a):
            z[i+j] += value*weight
    def raw(b, lag):
        return sum(x*y*(.46**abs(i-j+lag)) for i, x in enumerate(b)
                   for j, y in enumerate(b))
    total = raw(z, 1)-cos(alpha)*raw(z, 0)
    edge = sin(alpha)*sum(sin(j*alpha)*raw(a, j) for j in range(1, N))
    assert abs(total-edge) < 1e-10
    assert raw(a, d) >= 0
    if d == 2:
        assert raw(a, 1) < 0
        assert edge < sin(alpha)*sum(sin(j*alpha)*raw(a, j) for j in range(d, N))


def markov(p):
    # Recover two latent masses from mixed observations by conditional
    # covariance, then deliberately remove the second observation.
    masses = [0., 1.7]
    rows = [[2., 1.], [-1., 3.]]
    def kernel(i, j, t):
        return sum(rows[i][a]*rows[j][a]*sqrt(1+m*m)/sqrt(p*p+m*m)
                   *exp(-t*sqrt(p*p+m*m)) for a, m in enumerate(masses))
    a, b, c = kernel(0, 0, 0), kernel(0, 1, 0), kernel(1, 1, 0)
    u, v = kernel(0, 0, 1), kernel(0, 1, 1)
    y = kernel(0, 0, 2)
    assert abs(y-(c*u*u-2*b*u*v+a*v*v)/(a*c-b*b)) < 1e-11
    assert y-u*u/a > 1e-7


if __name__ == "__main__":
    for k in (1, 2, 7, 18, 60):
        moments(k)
        for q in (0., .4, .95):
            for x in (0., .2, q, .99, 1.):
                plane(k, q, x)
    even_window(2, 23)
    even_window(6, 53)
    for p in (.1, .6, 1., 2.):
        markov(p)
    print("Quartic moment, path defect, plane trial and slice conditioning checks passed")
