"""PA122. Enumerate two-state, asymmetric stationary weights and every split."""
from itertools import product, permutations
from math import factorial, exp, sqrt, log
import numpy as np

def check(rare, r, b=4):
    # A reversible binary reset in Haar/counting coordinates.
    v = np.sqrt([1-rare, rare])
    K = r**b*np.eye(2)+(1-r**b)*np.outer(v, v)
    z = 1+r**(2*b)
    B = 1+r**b
    P = K**2/z
    mu = P.sum(axis=1)
    J = P / np.outer(mu,mu)
    w = K.diagonal()/(z*mu)
    assert np.all(J <= z*np.outer(w,w) + 1e-8)
    assert np.isclose(mu @ w, B/z)
    assert (P*np.sqrt(J)).sum() <= B/sqrt(z)+1e-12
    D0 = 0.
    for n in range(1,5):
        perms = list(permutations(range(n)))
        D, entropy, mass, herr, comparison = 0., 0., 0., 0., 0.
        cuts = np.array(list(product((0,1),repeat=n)), dtype=bool)
        for tup in product(range(2),repeat=2*n):
            x,y = np.array(tup[:n]),np.array(tup[n:])
            a = np.arange(n)
            Jxy = J[np.ix_(x,y)]
            # Enumerate the joint law directly via P, then condition.
            weights = np.array([P[x,y[list(p)]].prod() for p in perms])
            prob = weights.sum()/factorial(n)
            mass += prob
            A = np.zeros((n,n))
            for p,q in zip(perms,weights):
                A[a,list(p)] += q / weights.sum()
            assert np.allclose(A.sum(0),1) and np.allclose(A.sum(1),1)
            D += prob*log(prob/mu[list(tup)].prod())
            entropy += prob*(A/n * np.log(n*A/Jxy)).sum()
            H = np.sqrt(A/n)
            Hc = np.sqrt(np.minimum(Jxy,n))/n
            herr += prob*((H-Hc)**2).sum()
            M = H @ H.T
            e,V = np.linalg.eigh(M)
            lam = e[-1]
            f = abs(V[:,-1])
            if n==1:
                continue
            q = M*np.outer(f,f)/lam
            assert np.allclose(q.sum(1), f*f)
            T = 2.3
            W = np.zeros_like(M)
            # Integrate each minimum explicitly up to the crossover.
            for i,k in product(range(n), repeat=2):
                h = np.clip(.5*np.log(A[k]/A[i]),-T,T)
                W[i,k] = (A[i] @ (np.exp(h)-exp(-T)) +
                          A[k] @ (np.exp(-h)-exp(-T)))/(2*n)
            assert np.linalg.norm(W-M,2) <= exp(-T)+1e-12
            phi, split = 1.,0.
            for C in cuts[1:-1]:
                p = (f[C]**2).sum()
                if p <= .5+1e-11:
                    phi = min(phi, q[np.ix_(C,~C)].sum()/p)
                split = max(split,min(np.linalg.eigvalsh(W[np.ix_(I,I)])[-1]
                                      for I in (C,~C)))
            gap = lam-e[-2]
            d = np.linalg.eigvalsh(W)[-1]-split
            assert .5*phi**2-1e-10 <= gap/lam <= 2*phi+1e-10
            assert gap/2-2*exp(-T)-1e-10 <= d <= gap+2*exp(-T)+1e-10
            comparison += prob*d
        assert abs(mass-1) < 1e-10
        assert abs(entropy-(D0-D)) < 1e-10
        bracket = np.maximum(np.log(J/n),0)+np.minimum(J,n)/n
        assert herr <= D0-D + (P*bracket).sum()+1e-10
        D0 = D
    print(f"rare={rare:g}, r={r:g}, D4={D:.8f}, mean truncated split gap={comparison:.8f}")

if __name__ == '__main__':
    check(.19,.76)
    check(1e-6,.9998)
    check(.31,0.)
    # Exact diagonal example with positive finite-state perturbations.
    for k in [8,32,128]:
        a=np.diag([1.]+[k**(-.25)]*k) + 1e-12
        a=a/np.linalg.eigvalsh(a)[-1]
        K=np.linalg.matrix_power(a,4)
        P=K**2/(K**2).sum()
        mu=P.sum(1)
        assert np.trace(K)<3 and (P**2/np.outer(mu,mu)).sum()>=k
    print("PA122 finite enumeration passes.")
