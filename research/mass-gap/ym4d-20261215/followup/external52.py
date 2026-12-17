"""EX52 finite diagnostics. Deterministic quadrature, no field simulation."""
from math import atanh, cosh, exp, expm1, log, pi, sqrt, tanh
from fractions import Fraction as Q


def close(a, b, tol=2e-7):
    assert abs(a-b) < tol*(1+abs(a)+abs(b)), (a, b)


def grid(lo, hi, n):
    assert n % 2 == 0
    for j in range(n+1):
        weight = 1 if j in (0, n) else 4 if j % 2 else 2
        yield lo+(hi-lo)*j/n, weight*(hi-lo)/(3*n)


# U takes signs +/- with two possible magnitudes. Group = simultaneous sign.
# R/P proportional to f(|U|)g(V), g(v)=1+3 exp(-v^2/2), V=U+G.
atoms = [(1., .55, .4), (3., .45, 2.)]
normalizer = sum(w*f*(1+3/sqrt(2)*exp(-a*a/4)) for a,w,f in atoms)
M = .08


def response(t):
    J = Dfine = Dcoarse = F = c = coarse = dual = 0.
    kappa = M/(1+M*t)
    for y, weight in grid(-12, 12, 320):
        z = sqrt(t)*y
        factor = weight*exp(-y*y/2)/sqrt(2*pi)
        row = []
        for a, w, f in atoms:
            # P density and reference posterior mean by the two-element orbit.
            p = w*exp(-t*a*a/2)*cosh(z*a)
            b = a*tanh(z*a)
            # Compute the tilted fine density independently, keeping each sign.
            q = dq = 0.
            for u in (a,-a):
                m = z+(1-t)*u
                d = 2-t
                h = 3*exp(-m*m/(2*d))/sqrt(d)
                base = w*.5*f*exp(z*u-t*a*a/2)/normalizer
                q += base*(1+h)
                dq += base*(u*(1+h)-m*h/d)
            row.append((p,q,b,dq))
        P = sum(r[0] for r in row)
        R = sum(r[1] for r in row)
        bar = sum(p*b for p,q,b,dq in row)/P
        dr = sum(r[3] for r in row)/R
        delta = sum(q*b for p,q,b,dq in row)/R - bar
        J += factor*sum(q*log(q*P/(p*R)) for p,q,b,dq in row)
        Dfine += factor*sum(q*log(q/p) for p,q,b,dq in row)
        Dcoarse += factor*R*log(R/P)
        F += factor*R*delta*delta/2
        c += factor*sum(q*(dq/q-b)**2 for p,q,b,dq in row)/2
        coarse += factor*R*(dr-bar)**2/2
        v = delta/kappa
        dual += factor*R*(log(sum(p*exp(v*(b-bar)) for p,q,b,dq in row)/P)
                          - kappa*v*v/2)
    close(J, Dfine-Dcoarse, 1e-11)
    assert (1+M*t)*F-M*J <= M*dual + 1e-11
    assert c-coarse >= -F-2*sqrt(c*F)-1e-12
    return J, Dfine, Dcoarse, F, c, coarse


def orbit_test():
    h = 1.e-5
    t = .46
    J, _, _, F, c, coarse = response(t)
    derivative = (response(t+h)[0]-response(t-h)[0])/(2*h)
    close(derivative, c-coarse, 2e-8)
    assert abs(derivative+F) > 1e-4  # deleting the output drift is detected
    start = response(0.)
    end = response(1.)
    cost = out = excess = 0.
    for t, w in grid(0, 1, 160):
        J, _, _, F, c, coarse = response(t)
        cost += w*c
        out += w*coarse
        excess += w*max(0., (1+M*t)*F-M*J)
    close(cost, end[1]-start[1], 1e-6)
    close(out, end[2], 1e-6)
    assert cost > 1e-3 and excess > 0.
    for p in (1.01, 1.4, 2., 6., 21.):
        r = 1+1/(2*(1+M)-1)
        q = 1+r*(p-1)
        alpha = 1/p-1/q
        rhs = (1-1/q)*start[1]+end[2]/p-alpha*4*excess
        assert end[1] >= rhs-1.e-8
    print('Orbit tilt. Forward and reverse KL, excess', *(f'{x:.8f}' for x in (cost,end[0],excess)))
    print('Dropping the future drift changes the derivative by', f'{abs(derivative+F):.8f}')


def constants():
    for delta in (Q(1,10), Q(1), Q(2)):
        for m in (Q(1,3), Q(20)):
            for p in (Q(1001,1000), Q(3,2), Q(50)):
                r = 1+1/((1+delta)*(1+m)-1)
                q = 1+r*(p-1)
                alpha = 1/p-1/q
                a = p*(1+delta)*(1+m)-1
                assert a == (1-1/p)/alpha
                assert (1/(1-1/p)-1) == r*(1/(1-1/q)-1)
                for j in range(11):
                    l = 1+m*Q(j,10)
                    w = a*l/(a+1-l)
                    assert 1 <= w <= 1/(alpha*p)
                    assert w*(1+w/a)/l == a*(a+1)/(a+1-l)**2
                    assert w*(1+w/a)/l <= (1+1/delta)**2
    print('Riccati weights and conjugate directions verified in rational arithmetic')


def controls():
    for m in (16., 256., 4096.):
        L = m*m
        # Gaussian oscillator at E=1 and E=2 pi/L.
        vg = 2/expm1(1/m)
        v0 = 2/expm1(2*pi/(m*L))
        assert vg < 2*m < v0
        for t in (.01,.2,1.):
            assert vg/(1+t*vg) <= 2*m/(1+2*m*t) < v0/(1+t*v0)
        x = exp(-1/m)
        beta = atanh(x)
        close(exp(4*beta), ((1+x)/(1-x))**2, 1e-11)
        # Gapped sign. Test the adverse event at both ends of its s window.
        for s in (2., 3.):
            for y in (-.1, 0., .1):
                w = [(h, p*exp(-.5*(y-sqrt(s)*h)**2)) for h,p in
                     ((-1.,(1+x)/4), (0.,(1-x)/2), (1.,(1+x)/4))]
                Z = sum(z for h,z in w)
                var = sum(h*h*z for h,z in w)/Z-(sum(h*z for h,z in w)/Z)**2
                assert var > .75 and ((1+m*s/(4*beta))*4*beta*var-m) > m/2
        # Hidden sign. Use expm1 so the small one-step loss remains visible.
        one_minus_x = -expm1(-exp(-25)/m)
        assert 1-(1+m**2)*one_minus_x/2 > .99999
    print('Gaussian slow and gapped controls separate. Gapped and hidden sign controls verified')


if __name__ == '__main__':
    constants()
    orbit_test()
    controls()


# Revealing only magnitude in the tails contradicts uniform-over-labels
# Gaussian entropic stability. Test the conditional sign inequality directly.
if __name__ == '__main__':
    ln2 = log(2)
    margin = []
    for i in range(1, 101):
        sigma = i/100
        kl = ((1+sigma)*log(1+sigma)
              + ((1-sigma)*log(1-sigma) if i < 100 else 0.))/2
        assert kl <= ln2*sigma**2 + 1e-14
        bound = (3.**2/2-4*ln2)*sigma**2
        excess = 3.**2*sigma**2/2-4*kl
        assert excess+1e-14 >= bound > 0
        margin.append(excess)
    print("Magnitude label, smallest conditional excess on grid", f"{min(margin):.9f}")
