"""TH47 finite matrix controls. No Wilson or continuum inputs."""
from itertools import product
from math import exp, log
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def power(A, k):
    return np.linalg.matrix_power(A, k)


def g(x, b):
    return x + ((1-2*x)**b-1)/2


def G(A, b):
    return g(np.linalg.eigvalsh(A), b).sum()


def dmat(A, b):
    return np.eye(len(A))-b*power(np.eye(len(A))-2*A, b-1)


def rows():
    # Unequal stationary marginals. Conditional projection on the first bit.
    p = np.array([.09, .11, .36, .44])
    u = np.sqrt(p)
    Q = np.outer(u, u)
    P = np.zeros_like(Q)
    for i in [0,2]:
        sl = slice(i, i+2)
        P[sl, sl] = Q[sl, sl]/sum(p[sl])
    R = .34*np.eye(4)+.55*P+.11*Q
    assert np.all(R > 0)
    check(R @ u, u)
    K = power(R, 2)
    H = np.sum(K*K)
    nu = np.sum(K*K, axis=1)/H
    f = K / np.sqrt(H*nu[:,None])
    B = np.einsum('ij,ik->ijk', f, f)
    C = power(R, 4)/H
    check(nu @ B.reshape(4,-1), C.ravel())
    prefix = []
    for i in range(4):
        idx = [2*(i//2),2*(i//2)+1]
        prefix.append(sum(nu[l]*B[l] for l in idx)/sum(nu[idx]))
    for b in [2, 4, 6]:
        value = 0.
        ref = np.eye(4)[None,:,:]-2*B
        for idx in product(range(4), repeat=b):
            U = np.eye(4)
            for h in idx:
                U = U @ ref[h]
            read = 1-.5*np.trace(np.eye(4)-U)
            assert 1-b-1e-12 <= read <= 1+1e-12
            value += np.prod(nu[list(idx)])*read
        check(value, G(C,b))
        check(1-.5*np.trace(np.eye(4)-power(ref[0],b)),1.)
        assert abs(value-1)>1e-2
        costs = np.zeros(2)
        for i in range(4):
            for r,(A,D) in enumerate([(C,prefix[i]),(prefix[i],B[i])]):
                err = G(D,b)-G(A,b)-np.trace(dmat(A,b)@(D-A))
                assert -1e-11 <= err <= b*(b-1)*np.linalg.norm(D-A)**2+1e-11
                costs[r] += nu[i]*err
        check(sum(costs),1-value)
        print('rows b=%d G=%.8f prefix=%.8f last=%.8f reuse=1'%(b,value,*costs))
    return R, P, u


def insertion(R, P, u):
    # Transfer matrix product and explicit time shifts, including both end pads.
    m, J, block = 8, 1, 2
    A = power(R,block) * np.array([[.1,.2,.3,.7],[.5,.1,.4,.8],
                                    [.3,.9,.4,.1],[.2,.5,.5,.6]])
    def mark(l):
        return power(R,l) @ A @ power(R,3*m+J-l)
    D = sum(mark(2*m+i)-mark(3*m+i) for i in range(J+1))/(J+1)
    X = power(R,m)
    B = sum(power(R,i) for i in range(J+1))/(J+1)
    pred = X @ X @ (np.eye(4)-X) @ B @ A
    check(D@u,pred@u)
    assert np.linalg.norm((D-pred)@P)>1e-4  # wrong substitution off the vacuum
    # Bounded real reflected marks and the actual exponential of the mark.
    f = np.array([0.,.6,-.8,.3])
    k,h,v,lam = 4,2,9,.18
    E = np.diag(np.exp(lam*f))
    S = v+2*k*h
    tr = np.trace(power(R,S))
    mgf = np.trace(power(R,v) @ power(power(R,h) @ E @ power(R,h),k))/tr
    direct = 0.
    for a,b,c,d in product(range(4),repeat=4):
        ix = [a,b,c,d]
        direct += exp(lam*sum(f[ix]))*np.prod(
            [power(R,2*h)[p,q] for p,q in zip(ix,ix[1:])])*power(R,2*h+v)[d,a]
    check(mgf,direct/tr)
    assert np.log(mgf)<= log(np.trace(power(R,v)))+k*log(
        np.linalg.norm(power(R,h)@E@power(R,h),2))+1e-12
    assert abs(mgf-(sum(u**2*np.exp(lam*f)))**k)>1e-5
    print('insertion product=%.8f vacuum replacement error off vacuum=%.8f'
          %(mgf,np.linalg.norm((D-pred)@P)))
    # JC46 tangent in the power variable, tested against the uncapped filter.
    T, u0 = 37., .57
    def phi(x):
        return (1-x)**2 * sum(x**(4+(i+j)/m)
                             for i in range(J+1) for j in range(J+1))/(J+1)**2
    slope = sum((4+(i+j)/m)*u0**(4+(i+j)/m) for i in range(J+1)
              for j in range(J+1))*(1-u0)**2/(J+1)**2-2*u0*phi(u0)/(1-u0)
    x = np.linspace(0,1,10001)
    tangent = phi(u0)+slope/T*((x/u0)**T-1)
    assert np.all(tangent>=phi(x)-1e-12)
    assert phi(u0)-slope/T < phi(u0)  # dropping the propagated component fails
    # Replacing the short circumference by a long one loses a low input.
    assert .99**20 > .8 and .99**10000 < 1e-40


def translated_gram():
    # A finite real cyclic model with nontrivial input momentum.
    # Heat weight retained in the ordinary trace is decisive.
    q = 14
    U = np.roll(np.eye(q),1,axis=0)
    P = np.outer((-1.)**np.arange(q),(-1.)**np.arange(q))/q
    Q = np.ones((q,q))/q
    R = .45*np.eye(q)+.54*P+.55*Q
    assert np.min(R)>0
    A = np.diag(np.linspace(-1,1,q)**3)
    K = (A-2*power(U,2)@A@power(U,-2)+power(U,4)@A@power(U,-4))/4
    inp = np.column_stack([np.ones(q),(-1.)**np.arange(q)])/np.sqrt(q)
    check(inp.T@K@inp, np.zeros((2,2)))
    ket = inp@np.array([.6,.8])
    c = np.sin(.63*np.arange(q)) + np.cos(.36*np.arange(q))
    acted = sum(c[i]*power(U,i)@K@ket for i in range(q))
    j = 12
    orbit = [power(U,i)@K@power(U,-i) for i in range(q)]
    gram = np.array([[np.trace(power(R,j)@a.T@b) for b in orbit] for a in orbit])
    bound = np.linalg.eigvalsh(gram).max()*np.dot(c,c)*2/.99**j
    assert np.dot(acted,acted) <= bound
    # Subtracting the scalar cost of one vector would lose this small signal.
    weight = np.trace(power(R,j)@(np.eye(q)-Q-P))
    check(weight,(q-2)*.45**j)
    assert 0<weight<1
    print('Gram translated signal=%.8f bound=%.8f remainder=%.8f'
          %(np.dot(acted,acted),bound,weight))


def spectra():
    for b in [2,4,8,32,128,512]:
        for t in [.05,.7,.99,.99999999]:
            delta = (1-t)/(1+t)
            check(g(np.array([1,t])/(1+t),b).sum(),delta**b)
            for a in [.00001,.03,.1,.6,1.]:
                raw = np.array([1,t,t*a,t*a/2,t*a/3])
                H = raw.sum()
                W = sum(raw[2:])
                G0 = sum(g(raw/H,b))
                charge = min(1,b*t/H)*min(1,b*W/H)/64
                assert G0<=abs(2/H-1)**b-charge+1e-12
                z = min(1,b*W)
                if delta**b <= z*2**-16:
                    assert G0<=-z*2**-14+1e-12
        # Perturb the hidden transfer by a tail with a third eigenvalue.
        hidden = np.array([1,1-1e-6,1e-6])
        v = g(hidden/hidden.sum(),b).sum()
        assert v < 0
        print('spectrum b=%d hidden G=%.9f leading tail=%.9f'%(b,v,-b*1e-6/2))
    # A nearly two-level alternative can pass b=2 but fail b=6 after adding a tail.
    x = np.array([1,.8,.001])
    x /= sum(x)
    assert sum(g(x,2))>0 and sum(g(x,6))<0
    for L in [512,1024,2048]:
        T = 6*log(L)
        b = L
        # Independent massive bits of unit energy versus one hidden sign.
        y = exp(-T)
        volume = L**3
        logH = volume*np.log1p(y)
        assert 1-2*b*np.expm1(logH)>0
        t = exp(-T/L**4)
        W = (1+t)*np.expm1(logH)
        assert ((1-t)/(1+t))**b < 2**-16*min(1,b*W)
        # Keep a subset of nonzero massless momenta with T omega <=1.
        q = int(L/(12*T))
        active = (2*q+1)**3-1
        if active:
            assert 2*(1-exp(-1))**active-1 < 0
        print('L=%d massive logH=%.4g hidden W=%.4g massless subset=%d'
              %(L,logH,W,active))


def common_input():
    # A surviving rare sign gives two diagonal channels, not one.
    p = 1/1000
    u = np.sqrt([p,1-p])
    v = np.array([u[1],-u[0]])
    V = np.column_stack([np.maximum(v,0)/u[1], np.maximum(-v,0)/u[0]])
    check(V.T@V, np.eye(2))
    R = np.outer(u,u)+.99999*np.outer(v,v)
    check(u@R,u)
    X = np.array([[1.,1.],[1.,-1.],[0.,1.]])
    rho = np.array([[.4,.1],[.1,.6]])
    K = [np.diag(row) for row in X]
    gram = np.array([[np.trace(rho@a@b) for b in K] for a in K])
    check(gram,X@np.diag(np.diag(rho))@X.T)
    assert np.linalg.matrix_rank(gram)==2
    assert abs(u@K[1]@u-np.trace(rho@K[1]))>.5
    print('common input rank=%d rare sign probability=%.3f'
          %(np.linalg.matrix_rank(gram),p))


def empirical():
    # An orthogonal row law tests the 1/w rare-row price in (9).
    for k in [4,16,64]:
        p = np.array([.5,.49,.01])
        b = 4
        exact = sum(g(p,b))
        mean = failure = 0.
        from math import comb
        for n in range(k+1):
            for m in range(k+1-n):
                cnt = np.array([n,m,k-n-m])
                mass = comb(k,n)*comb(k-n,m)*np.prod(p**cnt)
                G0 = sum(g(cnt/k,b))
                mean += mass*G0
                if G0>=-1e-13:
                    failure += mass
        assert mean>=exact-1e-12
        assert failure>=(1-p[2])**k-1e-12
        print('empirical k=%d G=%.6f mean=%.6f false sign=%.6f'%(k,exact,mean,failure))


if __name__ == '__main__':
    insertion(*rows())
    translated_gram()
    spectra()
    common_input()
    empirical()
