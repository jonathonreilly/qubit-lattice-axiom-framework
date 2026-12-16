"""Finite controls for CW36. No Wilson sampling or continuum inference."""
from itertools import product
from math import comb, cos, exp, expm1, fsum, log, log1p, pi, sin, sqrt
import numpy as np


def circles():
    # Compare the unordered-eigenpair formula to direct Fourier summation.
    err = 0.
    mutant = False
    for N in [2, 3, 4, 5, 10, 37, 70]:
        for r in [0., .09, .45, .93, .9999, 1.]:
            c = [r**i+r**(N-i) for i in range(N)]
            d = 2*(1-r)*(1-r**(N-1))
            assert abs(2*(c[0]-c[1])-d) < 1e-14
            for j in range(1, N):
                k = 2*pi*j/N
                h = fsum(c[i]*cos(i*k) for i in range(N))
                s2 = sin(k/2)**2
                a = (1-r*r)*(1-r**N)/((1-r)**2+4*r*s2)
                err = max(err, abs(h-a))
                assert -2e-12 < h <= d/(2*s2)+2e-12
                wrong = (1-r*r)*(1-r**N)/((1-r)**2+2*r*s2)
                mutant |= abs(wrong-h) > 0.1
    assert err < 2e-12 and mutant
    # Remove the entire spatially constant line on long cylinders.
    worst = leak = 0.
    for n in [4, 5, 9, 20]:
        x = np.abs(np.fft.fftfreq(n))
        y = np.maximum.outer(x, x).reshape(-1)
        for u in [n, n+1, 10*n, 100*n, 1000*n]:
            t = np.abs(np.fft.fftfreq(u))
            part = sum((1/np.maximum(y[i:i+40,None],t)**2).sum()
                       for i in range(1,len(y),40))/(8*n*n*u)
            line = (1/t[1:]**2).sum()/(8*n*n*u)
            worst = max(worst, part)
            leak = max(leak, line)
    assert worst < 31/8 < leak
    print("pair formula and constants OK, wrong denominator detected")
    print("retained grid maximum %.6f, omitted line can cost %.6f" % (worst,leak))


def constants():
    assert 1/8-3*sqrt(31/(8*9996)) > 1/16 and 512/(1-.0004) < 513
    for n in [4, 17, 128, 512, 10000, 1000000]:
        beta = 10000*n
        A = expm1(n*log1p(4/beta))/4
        assert A <= 1/9996
        assert expm1(3*log1p(A/n**2)) <= 4*A/n**2
        d = 512*A/n**2
        assert d <= 513/(beta*n)
        if n >= 128:
            a = n**(-.5)
            print("n=%d, fixed increment lower ratio %.12f, heat %.10f" %
                  (n, exp(round(1/a)*log1p(-d)), 1+7*exp(round(1/a)*log1p(-d))))
    # Marginals alone cannot prove (5), by a law of disjoint occupations.
    f = np.array([[1.,0,0],[0,1.,0],[0,0,1.]])
    assert min((f*f).mean(0)) >= .25 and (f**2).prod(1).mean() == 0.


def martingale():
    b = 5
    for r in [.1, .8, .95, .999]:
        prob = mse = fail = 0.
        for path in product([-1.,1.],repeat=b+1):
            x = np.array(path)
            y = x[::-1]
            weight = .5*np.prod((1+r*x[:-1]*x[1:])/2)
            m = np.r_[0., np.cumsum(x[1:]-r*x[:-1])]
            mr = np.r_[0., np.cumsum(y[1:]-r*y[:-1])]
            assert np.max(np.abs(2*(x-x[0])-m+mr[-1]-mr[::-1]-(1-r)*(x-x[0]))) < 1e-13
            prob += weight
            fail += weight*(max(abs(x-x[0])) > 0)
            mse += weight*m[-1]**2
        assert abs(prob-1) < 1e-12 and abs(mse-b*(1-r*r)) < 1e-12
        assert abs(fail-(1-((1+r)/2)**b)) < 1e-12
        # Three independent chains with this transition.
        p, q = 7/8, 1-((1+r**b)/2)**3
        full = -1.5*log1p(-r**(2*b))
        binary = p*log(p/q)+(1-p)*log((1-p)/(1-q))
        assert full+1e-12 >= binary >= p*log(1/q)-log(2)-1e-12
        for j in [0, 1, 50, 10000]:
            # Evaluate wait weights after rescaling by the slowest character.
            v = np.array([comb(3,k)*r**((k-1)*j) for k in (1,2,3)])
            rho = np.dot(v, [r**(k*b) for k in (1,2,3)])/sum(v)
            assert rho+1e-13 >= r**(3*b)
    print("forward/reverse, signs, entropy and late-wait checks OK")


def powers():
    # A non-symmetric exponential conjugate can have operator norm >1
    # even when all its unit-vector quadratic forms have modulus <=1.
    R = np.array([[.7,.25,.05],[.25,.6,.15],[.05,.15,.8]])
    marked = False
    assert np.linalg.eigvalsh(R)[0] > 0
    for t in [-2.,-.3,0.,.8, 2.]:
        M = np.diag(np.exp(np.array([-1.,0.,1.])*t))
        T = np.linalg.solve(M, R@M)
        # Nonnegative entries let us compute the numerical radius by symmetrizing.
        T /= np.linalg.eigvalsh((T+T.T)/2)[-1]
        marked |= np.linalg.norm(T, 2) > 1.1
        for m in range(1,100):
            B = np.linalg.matrix_power(T,m)
            assert np.linalg.eigvalsh((B+B.T)/2)[-1] <= 2+1e-11
            for ang in [0.,.3,1.,2.]:
                P = np.linalg.inv(np.eye(3)-.9*np.exp(1j*ang)*T)
                assert np.linalg.eigvalsh((P+P.conj().T)/2)[0] > 0
    assert marked
    # Check the endpoint-kernel identity with a starting density on one point.
    g = np.array([sqrt(3.),0.,0.])
    for b in (1,2,3,5):
        K = np.zeros_like(R)
        for x in product(range(3), repeat=b+1):
            if max(x)-min(x) >= 2:
                K[x[0],x[-1]] += np.prod([R[i,j] for i,j in zip(x,x[1:])])
        assert np.allclose(K,K.T)
        d = 1-g@np.linalg.matrix_power(R,b)@g/3
        assert (g*g)@K@np.ones(3)/3 <= np.linalg.norm(K,2)+d+1e-12
    print("numerical radius, powers, rare starting support OK")


def taps():
    for perm, cycles in [((1,2,0,3),2),((1,0,3,2),2),((1,2,3,0),1)]:
        r=len(perm)
        count = sum(all(x[i]==x[perm[i]] for i in range(r))
                    for x in product(range(8),repeat=r))
        assert count == 8**cycles
    K=4
    for k in range(1,K+1):
        n=sum(comb(x.count(0),k) for x in product(range(8),repeat=K))
        assert n == comb(K,k)*8**(K-k)
        assert 8**(-k) < 1
    print("cycles and all activated degrees OK, false independence detected")


def projection():
    # Use a two-letter alphabet and two taps to exhaust all sign tables,
    # first for the exact law and then for one empirical basis element.
    K=2
    for r in [1,2]:
        q = 2**r
        x = np.array([.31,.02,.11,.06,.06,.11,.02,.31]).reshape(2,2,2)
        X = x if r == 1 else np.kron(x,x)
        Y = np.zeros_like(X)
        Y[np.arange(q),np.arange(q),np.arange(q)]=1.
        h = np.sum(x*np.eye(2)[:,:,None]*np.eye(2)[:,None,:])
        gamma2 = h*h/(2*np.sum(x*x))
        target = Y*(h/2)**r
        mean = np.zeros_like(X)
        error = 0.
        basis = 0.
        t2 = np.sum(target*target)
        for table in product([-1.,1.],repeat=K*q):
            a,b = np.array(table).reshape(K,q)
            sign = np.einsum('i,j,k->ijk',a,b,a*b)
            mean += sign*X
            error += np.sum((sign*X-target)**2)
            basis += np.sum(X*(1+t2-2*sign*target))
        M = 2**(K*q)
        assert np.max(abs(mean/M-target)) < 1e-13
        assert abs(error/M/t2-(gamma2**(-r)-1)) < 1e-10
        assert abs(basis/M/t2-((2/h**2)**r-1)) < 1e-10
    K=18
    p=8**(-K/3)
    h=p+(1-p)*8**(-K)
    gamma2=h*h/(h*h+(1-h)**2/(8**K-1))
    assert h < 1e-5 and gamma2 > .99999
    print("projection variance exact and sampled OK, high cosine %.8f, diagonal %.3g" %
          (gamma2,h))


if __name__ == "__main__":
    circles()
    constants()
    martingale()
    powers()
    taps()
    projection()
