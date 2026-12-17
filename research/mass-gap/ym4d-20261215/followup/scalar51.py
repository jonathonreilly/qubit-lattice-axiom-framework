"""SC51 finite controls. Python 3 standard library, no random samples."""
from fractions import Fraction as Fr
from itertools import product
from math import exp, fsum, log, pi, sqrt

states = (0, 1)
pairs = tuple(product(states, repeat=2))


def circle(w, r, j, K):
    """Exact rational signs. K is a direct-endpoint threshold parameter."""
    p = (w, 1-w)
    def kernel(i, k, l):
        return 1 + r**l * (Fr(i == k)/p[k]-1)
    q = {(i, k): p[i]*p[k]*kernel(i, k, 1) for i, k in pairs}
    B = 1+r**j
    s = (j-1)//2
    success = reuse = affinity = increment = total = Fr(0)
    energy = kl = 0.0
    for y in states:
        a = [kernel(i, y, s) for i in states]
        u = [sum(q[i, k]*a[k] for k in states)/p[i] for i in states]
        M = sum(q[i, k]*a[i]*a[k] for i, k in pairs)
        weight = M*p[y]/B
        total += weight
        assert M == kernel(y, y, j)
        assert sum(p[i]*a[i] for i in states) == 1
        affinity += weight / M
        nu = [p[i]*a[i]*u[i]/M for i in states]
        square_root = [sqrt(nu[i]/p[i]) for i in states]
        assert abs(sum(nu)-1) == 0
        for i, k in pairs:
            joint = q[i, k]*a[i]*a[k]*p[y]/B
            increment += joint*a[i]/u[i]
            kl += float(joint)*log(a[k]/u[i])
            energy += float(weight*q[i, k])*(square_root[i]-square_root[k])**2
            if kernel(i, k, 1)*K >= 1:
                success += weight*p[i]*nu[k]
                # This wrong test uses the same thermal endpoint twice.
                reuse += weight*nu[k]*(i == k)
    assert total == 1 and affinity == 1/B
    assert increment == (1+r**(j-1))/B
    assert energy <= 4*kl+1e-12 and kl <= log(increment)+1e-12
    expected = sum(p[i]*(p[i]+(1-p[i])*r**j) for i in states)/B
    assert success == (1 if K*(1-r) >= 1 else expected)
    return float(success), float(reuse)


def scalar_entropy(t, step):
    """Trapezoids for a unit-noise sign mixture with a rare endpoint."""
    w, r, j = .18, .81, 5
    p = (w, 1-w)
    q = {(i,k): p[i]*(r*(i == k)+(1-r)*p[k]) for i,k in pairs}
    beta = log(q[0,0]*q[1,1]/q[0,1]**2)/4
    s = (j-1)//2
    a = [1+r**s*((i == 0)/w-1) for i in states]
    M = fsum(q[i,k]*a[i]*a[k] for i,k in pairs)
    rows = [(2*sqrt(beta)*(i+k-1), q[i,k], q[i,k]*a[i]*a[k]/M)
            for i,k in pairs]
    results = []
    for n in range(-round(14/step), round(14/step)+1):
        z = n*step
        mu = nu = mup = nup = 0.
        for d, b, c in rows:
            g = exp(-(z-d)**2/(2*t))/sqrt(2*pi*t)
            dg = (d-z)*g/t
            mu += b*g
            nu += c*g
            mup += b*dg
            nup += c*dg
        results.append((sqrt(mu*nu), nu*log(nu/mu), nu*(nup/nu-mup/mu)**2/4))
    return [fsum(column)*step for column in zip(*results)], 1/sqrt(M)


def run():
    # Independent endpoint probability and its common-draw negative control.
    for w in (Fr(1,2), Fr(1,10**5)):
        for label, r in [('fixed', Fr(63,64)), ('slow', 1-Fr(1,10**9))]:
            success, reused = circle(w,r,65,128)
            assert reused == 1.
            if label == 'slow':
                assert abs(success-.5) < 1e-6
            print(f'w={str(w):8s} {label:5s} independent={success:.9f} reused={reused:.1f}')
    for spacing in (.04, .02):
        (A1, _, _), target = scalar_entropy(1.,spacing)
        t, delta = .79, 1e-4
        (At, _, It), _ = scalar_entropy(t,spacing)
        (_, Dp, _), _ = scalar_entropy(t+delta,spacing)
        (_, Dm, _), _ = scalar_entropy(t-delta,spacing)
        rate = (Dm-Dp)/(2*delta)
        assert abs(A1-target)<1e-10 and At<A1
        assert abs(rate-2*It)<1e-7 and abs(rate-It)>1e-3
        print(f'dz={spacing:.2f} A(1)={A1:.8f} A(.79)={At:.8f} -D\'={rate:.8f} 2I={2*It:.8f}')


if __name__ == '__main__':
    run()
