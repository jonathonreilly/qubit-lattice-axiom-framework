"""PT118. Reproduce with python3 tensors118.py. No Wilson trajectory input."""
from fractions import Fraction as Q
from math import exp, log, sqrt, isclose
def near(x, y):
    assert isclose(x, y, rel_tol=2e-11, abs_tol=1e-13), (x, y)
def kl(a, b):
    return sum(x * log(x / y) for x, y in zip(a, b))

for lam in [Q(1, 7), Q(2, 3), Q(99, 100)]:
    pi = [Q(1, 32), Q(7, 32), Q(24, 32)]
    z = lambda j: 1 + 2 * lam ** j
    diag = lambda j: [x + (1 - x) * lam ** j for x in pi]
    eta = lambda j: [x / z(j) for x in diag(j)]
    for L in [4, 12, 30]:
        u = [y / (x * z(L)) for x, y in zip(diag(L), diag(2*L))]
        assert sum(a / b for a, b in zip(eta(2*L), u)) == z(L)**2 / z(2*L)
        assert sum(a*b for a,b in zip(eta(L), u)) == z(2*L) / z(L)**2
        assert all(0 < x <= 1/z(L) for x in u)
        for w in [Q(1, 4), Q(1), Q(37)]:
            cv = [w*x/(1+w*x) for x in u]
            m = sum(p*q for p,q in zip(eta(2*L), cv))
            assert 1/(1+z(L)**2/z(2*L)/w) <= m <= 1/(1+z(L)/w)
            assert m*m < sum(p*q*q for p,q in zip(eta(2*L),cv)) < m
        def square(a, b, j):
            if a == b:
                return diag(j)[a]**2
            return (1-lam**j)**2 * pi[a]*pi[b]
        for H in [2*L+1, 3*L, 8*L]:
            uh = [a/(b*z(L)) for a,b in zip(diag(H),diag(H-L))]
            assert max(uh) <= 1/z(L)
            assert sum(p/q for p,q in zip(eta(H),uh)) == z(L)*z(H-L)/z(H)
            assert (z(H-L)/z(H))**(H-2*L) <= z(L)**L
            vote = sum(p*q/(1+q) for p,q in zip(eta(H),uh))
            assert 1/(1+z(L)*z(H-L)/z(H)) <= vote <= 1/(1+z(L))
        raw_i = bridge = 0
        for a, ua in enumerate(u):
            nu = [square(a,b,L)/diag(2*L)[a] for b in range(3)]
            B = [square(a,b,L)/diag(L)[a]/diag(L)[b] for b in range(3)]
            assert max(B) == 1 and sum(nu) == 1
            assert sum(p*q for p,q in zip(eta(L),B)) == ua
            raw_i += eta(2*L)[a]*kl(nu, eta(2*L))
            bridge -= eta(2*L)[a]*sum(p*log(q) for p,q in zip(nu,B))
        near(log(z(L)**2/z(2*L)), raw_i+bridge+2*kl(eta(2*L), eta(L)))
        for n in [2, 3, 100]:
            t = 1/n
            p = [square(a,b,L//2)/z(L) for a in range(3) for b in range(3)]
            q = [a*b for a in eta(L) for b in eta(L)]
            assert sum(p) == 1
            A = sum(x**(1-t)*y**t for x,y in zip(p,q))
            tb = z(L*(1+t))/z(L)**(1+t)
            assert z(L)**(-t)+1e-10 >= A >= tb-1e-10
            for k in [1, L//2]:
                J = L//k
                assert J*L == J*(L-k)+L
                telescoped = Q(1)
                for i in range(1,J+1):
                    old = z((i-1)*k) if i>1 else 1
                    telescoped *= diag(L)[0]*old/(diag(L-k)[0]*z(i*k))
                assert telescoped == (diag(L)[0]/diag(L-k)[0])**J/z(L)
                v = [(x/y)**J /z(L) for x,y in zip(diag(L),diag(L-k))]
                assert tb+1e-10 >= sum(x*y**t for x,y in zip(eta(L),v))
                h = L-2
                upper = log(z(L)) + L/h*(log(z(L-h)/z(L))-kl(eta(L),eta(L-h)))
                assert sum(-x*log(y) for x,y in zip(eta(L),v)) <= upper+1e-10

# Uniform reset, m chosen so that N=m^5 and epsilon=m^{-2}.
# At k=2, c=2/5, z starts at m. Check adverse witness and a uniform upper.
for m in [8, 16, 32, 64]:
    N, eps = m**5, Q(1,m**2)
    r = 1+(N-1)*eps
    assert (N*eps/2)*(r/N) > m/2
    for z0 in [Q(m), N*eps/2, 2*N*eps, Q(N)]:
        phi = lambda y:(y/(z0+y))**2
        hh = r/N*phi(r)+(1-r/N)*phi(1-eps)
        assert z0*hh**2 <= 16*N*eps**3+Q(2,m**3)
# Wrong pin law in section 3. Use N=2^(n^2+n), lambda^L=2^(-n^2).
for n in [6, 9, 12]:
    M=n*n
    N=2**(M+n)
    a=Q(1,2**M)
    p=a*a/N
    Z1,Z2=1+N*a,1+N*a*a
    d1,d2=p+(1-p)*a,p+(1-p)*a*a
    U=d2/(d1*Z1)
    assert N*d1/Z1 > 1-Q(1,2**n) and N*d2/Z2 < Q(1,2**(M-n-1))
    assert U*2**(2*n) < Q(1,2**(M-2*n))
print("PT118 pin law, assignment moments, thermal tilt and shell controls pass")
