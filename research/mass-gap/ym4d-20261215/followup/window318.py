"""Finite floating-point diagnostics for CW318. No physics input."""
from itertools import product
from math import exp, log, prod, sqrt, fsum, isclose


def check(q, lam, u, w):
    b, t = 2*u+4*w, 4*u
    states = range(len(q))
    quadruples = list(product(states, repeat=4))

    def k(j, x, y):
        return 1-lam**j + (lam**j/q[x] if x == y else 0.)

    def heat(j):
        return 1+(len(q)-1)*lam**j

    def cost(j):
        return 2*log(heat(j))-log(heat(2*j))

    def ell(j):
        return fsum(q[x]*q[y]*k(j,x,y)*k(t-j,x,y)*log(k(j,x,y))
                    for x, y in product(states,repeat=2))/heat(t)

    def h(x):
        return sqrt(prod(k(u, x[i-1], x[i]) for i in range(4)))

    def mu(x):
        return prod(q[z] for z in x)

    def bilinear(j):
        return fsum(mu(x)*mu(y)*h(x)*h(y)*prod(
            k(j,x[i],y[i]) for i in range(4))
            for x,y in product(quadruples,repeat=2))

    # Independent enumeration in the order x1-,x1+,y1-,y1+,x2-,x2+,y2-,y2+.
    def term(z):
        def connectors(swap):
            return prod(k(u,z[4*i+1],z[4*(i^swap)+2]) *
                        k(u,z[4*(i^swap)+3],z[4*i]) for i in (0,1))
        return mu(z)*prod(k(2*w,z[i],z[i+1]) for i in range(0,8,2))*sqrt(
            connectors(0)*connectors(1))

    a = fsum(term(z) for z in product(states,repeat=8))
    assert isclose(a,bilinear(2*w),rel_tol=1e-11)
    assert isclose(fsum(mu(x)*h(x)**2 for x in quadruples),heat(t))
    assert all(ell(j)-ell(j+1) >= -1e-11 for j in range(1,t-1))
    assert all(ell(j-1)+ell(j+1)-2*ell(j)>=-1e-11 for j in range(2,t-1))
    delta = ell(u-w)-ell(u)
    # Check both contributions to the bridge entropy separately.
    totals = [0.,0.,0.]
    for x,z in product(quadruples,repeat=2):
        m = mu(x)*mu(z)*prod(k(w,x[i],z[i])*k(u-w,z[i-1],x[i])
                             for i in range(4))/heat(t)
        totals[0] += m
        for i,a0 in enumerate((x,z)):
            totals[1+i] += m*log(prod(k(u-w,z[j-1],x[j]) for j in range(4))
                                  / h(a0)**2)
    assert abs(totals[0]-1)<1e-10
    assert max(abs(v-4*delta) for v in totals[1:]) < 1e-10
    loss = log(heat(2*b)/a)
    assert -1e-11 <= loss <= 8*delta-log(heat(t)/heat(2*b))+1e-11
    for r in range(1,u-w):
        j = b-6*w-2*r
        assert delta <= w/r*log(heat(j)/heat(t))+1e-11
        assert cost(b)+loss <= (1+8*w/r)*cost(j)+1e-11
    return loss, abs(a-bilinear(w))


if __name__ == "__main__":
    tests = [check(q,lam,u,w) for q in ([.5,.5],[.99999,.00001],[.2,.3,.5])
             for lam in (.05,.71,.98,.9999) for u,w in ((5,1),(13,3))]
    # With the wrong window time the two contractions disagree.
    assert max(v for _,v in tests) > 1e-4
    # Discarding the loss altogether fails. Tensor powers multiply the loss.
    assert max(v for v,_ in tests)>1e-4
    assert ((1-exp(-3)) / (1+exp(-3)))**6 < .79
    print(len(tests), "window tests passed, largest observed log loss",
          max(v for v,_ in tests))
