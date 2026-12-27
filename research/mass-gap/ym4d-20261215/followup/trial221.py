"""NP221a: finite root, common-endpoint and sampling controls."""
from itertools import product
from math import exp, log, sqrt


def check(r, n, u, th, scale):
    # Reversible two-state kernel in counting measure, Perron root "scale".
    pi = [.2,.8]
    def t(k, i, j):
        return scale**k*(sqrt(pi[i]*pi[j])*(1-r**k)+r**k*(i == j))

    z = lambda k: sum(t(k,i,i) for i in range(2))
    G = log(z(2*n)/scale**(2*n))
    H = log(z(2*n)**2/z(4*n))
    assert G-1e-12 <= H <= 2*G+1e-12
    h = [sqrt(t(2*n,i,i)/z(2*n)) for i in range(2)]
    A = M = first = second = inverse = 0
    for i,j in product(range(2),repeat=2):
        W = t(u,i,j)/z(2*n)**(u/(2*n))
        w = W/(h[i]*h[j])
        mass = h[i]*W*h[j]
        M += mass
        A += W**(1-th)*(h[i]*h[j])**(1+th)
        first += mass*w**(-th)
        second += mass*w**(-2*th)
        inverse += mass/w
    assert exp(-(1+u/(2*n))*G)-1e-12 <= M <= 1+1e-12
    assert abs(first-A) < 1e-12 and second <= 1+1e-12
    assert abs(inverse-1) < 1e-12
    return A


for r,n,u,th in product((-.1,.7,.99),(2,4),(1,3,7),(.1,.5)):
    # Include a symmetric transfer with a negative non-Perron eigenvalue.
    assert abs(check(r,n,u,th,1)-check(r,n,u,th,.15)) < 1e-12
print("NP221a: trace root, scale cancellation and both sampling moments passed")
