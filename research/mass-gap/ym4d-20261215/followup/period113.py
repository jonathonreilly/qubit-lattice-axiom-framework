"""Finite algebra for RP113. Standard library only, no sampling."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product
from math import comb, prod

getcontext().prec = 56
eps = D('1e-48')
one = D(1)


def close(a, b):
    assert abs(a-b) < eps, (a,b)


def sq(A):
    return [[sum(a*b for a,b in zip(r,s)) for s in A] for r in A]


def test(name, T):
    n = len(T)
    d = n.bit_length()-1
    assert 2**d == n
    K = sq(T)
    A = sq(K)
    tr = sum(A[i][i] for i in range(n))
    p = [D(A[i][i])/tr for i in range(n)]
    g = [[D(w*w)/A[i][i] for w in K[i]] for i in range(n)]
    phi = sum(p[i].sqrt()*p[j].sqrt()*A[i][j]/tr
              for i,j in product(range(n), repeat=2))
    loss = naked = proposed = harmonic = D(0)
    for x,y in product(range(n), repeat=2):
        prior = p[x]*p[y]
        # Current block, probability of the sequential proposal, weighted products
        stack = [(0,n,one,one,one)]
        while stack:
            lo,hi,prob,surv,hs = stack.pop()
            L,R = sum(g[x][lo:hi]),sum(g[y][lo:hi])
            close(prob*surv,(L*R).sqrt())
            if hi-lo == 1:
                proposed += prior*prob*surv
                harmonic += prior*prob*hs
                continue
            mid = (lo+hi)//2
            m = (L-R)/(L+R)
            local = one
            for a,b in ((lo,mid),(mid,hi)):
                q = sum(g[x][a:b])/L
                r = sum(g[y][a:b])/R
                theta = (q-r)/(q+r)
                z = (one-theta**2).sqrt()
                local -= (q*r).sqrt()
                stack.append((a,b,prob*(q+r)/2,surv*z,hs*z**2))
            naked += prior*(L+R)/2*local
            loss += prior*(L+R)/2*(one-m*m).sqrt()*local
    close(phi, proposed)
    close(loss,one-phi)
    assert phi**2-eps <= harmonic <= phi+eps
    print(name, 'Phi %.9f, posterior loss %.9f, omitted weight %.9f' %
          (phi,loss,naked))
    return phi, loss, naked


def coins():
    # Exact cap masses, both sample-mean moments and telescoping error.
    for J in [1,2,3,7,20]:
        cs = [F(comb(2*j,j),4**j*(2*j-1)) for j in range(1,J+1)]
        tail = F(comb(2*J,J),4**J)
        assert sum(cs)+tail == 1 and cs[0]==F(1,2)
        for i,k in product(range(-12,13), [2,3,8,24]):
            t = F(i,12)
            w = sum(c*t**(2*j) for j,c in enumerate(cs))+tail
            mu = 1-t*t*w
            prob = (1+t)/2
            law = [(F(2*a-k,k),comb(k,a)*prob**a*(1-prob)**(k-a))
                   for a in range(k+1)]
            second = 1-w+w*sum(pa*pb*(1-a*b)**2 for a,pa in law for b,pb in law)
            assert second == 1-2*t*t*w+w*(t*t+(1-t*t)/k)**2
            assert 0 <= mu <= 1 and mu*mu <= 1-t*t
            assert second <= (1+F(1,k*k))*mu
            assert (mu+tail*t*t)**2 >= 1-t*t
    print('500 rational moment and bias tests passed')


if __name__ == '__main__':
    # A nonconstant diagonal with a strictly positive Gram transfer.
    T = sq([[3+(5*i+7*j+i*j)%11+20*(i==j) for j in range(8)] for i in range(8)])
    phi,loss,naked = test('dense', T)
    assert naked-loss > D('1e-9')
    # Exact 1+1 dimensional center model. Three spatial links, beta via tanh=1/2.
    rows = list(product((-1,1),repeat=3))
    T = [[sum(prod(2+x[i]*y[i]*a[i]*a[(i+1)%3]
               for i in range(3)) for a in rows) for y in rows] for x in rows]
    phi,loss,naked = test('center', T)
    close(phi,one/(1+D(1)/8**4))
    # The sign is latent. Error probability 1/(t^2+1) in each product law.
    rows = list(product((-1,1),repeat=4))
    for t in [2,10]:
        T = [[sum(t**(x.count(d)+y.count(d)) for d in (-1,1))
              for y in rows] for x in rows]
        phi,loss,naked = test('latent, t='+str(t),T)
        assert loss < D('0.5')
        if t == 10:
            assert naked > D('1.2')
    coins()
