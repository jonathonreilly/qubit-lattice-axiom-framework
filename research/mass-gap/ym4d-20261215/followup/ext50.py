"""EX50 finite algebra and rounded quadratures. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, pi, sinh, sqrt


def simpson(fn, lo, hi, panels):
    assert panels % 2 == 0
    h = (hi-lo)/panels
    return h/3 * (fn(lo)+fn(hi)+fsum((2 if i%2 == 0 else 4)*fn(lo+i*h)
                                     for i in range(1, panels)))


def phi(x):
    return exp(-x*x/2)/sqrt(2*pi)


def rank_test():
    # H=diag(1,2). At the last admissible step only one eigenvalue vanishes.
    c, s = Q(3,5), Q(4,5)
    step = 1/(c*c+s*s/2)
    def det(d):
        return (1-d*c*c)*(2-d*s*s)-(d*c*s)**2
    assert det(step) == 0 and det(step+Q(1,100)) < 0
    assert 3-step > 0
    print("rank drop: step", step, "remaining eigenvalue", 3-step)


def mesh_loss(step, tilted):
    a = (-1, 0, 1)
    f = a if tilted else (1, -2, 1)
    def integrand(y):
        densities = [phi(y-sqrt(step)*v)/3 for v in a]
        return sum(x*z for x,z in zip(densities, f))**2/sum(densities)
    return simpson(integrand, -12, 12, 1024)


def mesh_test():
    ratios = [mesh_loss(1/64,j)/mesh_loss(1/256,j) for j in (False,True)]
    assert 15 < ratios[0] < 17 and 3.8 < ratios[1] < 4.2
    print("mesh loss ratio for a fourfold step, orthogonal / contaminated:",
          *(f"{r:.9f}" for r in ratios))


def information_test():
    p, a = (0.2, 0.3, 0.5), (0.45, 0.45, 0.1)
    shifts = (-2, 0, 1.5)
    def observation(z):
        return [phi(z-x) for x in shifts]

    def conditional_kl(z):
        chan = observation(z)
        post_p = [v*t for v,t in zip(p,chan)]
        post_a = [v*t for v,t in zip(a,chan)]
        return fsum(aw*log(aw*sum(post_p)/(pw*sum(post_a)))
                    for pw,aw in zip(post_p,post_a))

    def integral(z, broken):
        chan = observation(z)
        def variances(r):
            t = [x*(1-r)+y*r for x,y in zip(p,a)]
            score = [(y-x)/b for x,y,b in zip(p,a,t)]
            joint = [u*v for u,v in zip(t,chan)]
            center = sum(u*v for u,v in zip(joint,score))/sum(joint)
            return (1 if broken else 1-r)*sum(u*(v-center)**2
                                              for u,v in zip(joint,score))
        return simpson(variances, 0, 1, 256)
    direct = simpson(conditional_kl,-13,13,1024)
    estimate = simpson(lambda z:integral(z,False),-13,13,512)
    wrong = simpson(lambda z:integral(z,True),-13,13,256)
    assert abs(estimate-direct) < 1e-8 and abs(wrong-direct) > 0.05
    print("conditional KL direct / score integral / missing weight:",
          *(f"{x:.10f}" for x in (direct, estimate, wrong)))


def sphere_test():
    # Conditional a=1/4, |B|=2, d=4. On S^2 the cosine has uniform law.
    a, norm = 0.25, 2
    ax2 = (a*norm)**2
    r2 = a*(1-a)*norm**2
    angular = simpson(lambda c: exp(ax2+r2*c)/2,-1,1,1024)
    # Integrate (sinh(r |G_perp|)/(r |G_perp|))^2 under the Maxwell radius.
    radial = simpson(lambda x: sqrt(2/pi)*exp(ax2-r2-x*x/2)
                      *sinh(sqrt(r2)*x)**2/r2, 0, 15, 2048)
    assert abs(angular-radial) < 1e-11
    assert angular < exp(ax2+r2*r2/6) < exp(ax2+r2)
    print("mask second moment angular / radial / same direction:",
          *(f"{x:.10f}" for x in (angular,radial,exp(ax2+r2))))


def sign_test():
    k = 4
    # beta=log(2)/2. Enumerate the raw pair with rational weights.
    states = [(s,tuple(v for t in row for v in (t,s*t)))
              for s in (-1,1) for row in product((-1,1),repeat=k)]
    same = diff = Q(0)
    for (s,x),(u,y) in product(states,repeat=2):
        value = sum(a*b for a,b in zip(x,y))
        assert value%2 == 0
        weight = Q(2)**(value//2)
        if s == u:
            same += weight
        else:
            diff += weight
    assert same/diff == Q(5,4)**k
    r = (same-diff)/(same+diff)
    assert r != (Q(5,4)**(k-1)-1)/(Q(5,4)**(k-1)+1)
    print("gauge sign exact r:", r, "terminal loss:", diff/(same+diff))
    # Scalar Gaussian scale V-1 relative to m for two choices of E.
    for length in (32,256):
        m = 128
        ratios = [2/(m*(exp(e/m)-1)) for e in (1, 2*pi/length)]
        assert 1.98 < ratios[0] < 2 and ratios[1] > length/4
        print("Gaussian (V-1)/m gapped / soft at L =", length,
              *(f"{x:.8f}" for x in ratios))


if __name__ == "__main__":
    rank_test()
    mesh_test()
    information_test()
    sphere_test()
    sign_test()
