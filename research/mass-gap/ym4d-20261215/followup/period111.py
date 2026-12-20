"""Finite self-checks for RP111. Python 3 and NumPy. No continuum inference."""
from itertools import product
from math import exp, log, sqrt, comb
import numpy as np

def transfer_checks():
    # Positive Gram transfer with a varying marginal and nontrivial pin effects.
    rng = np.random.default_rng(110111)
    labels = list(product(range(2), range(3), range(2)))
    features = rng.normal(size=(len(labels), 4))
    coords = features / np.linalg.norm(features, axis=1)[:, None]
    errors = []
    ratios = []
    for gamma in (.02, .45, 1.9, 4., 12.):
        T = np.exp(gamma*(coords @ coords.T - 1))
        for B in (4, 6):
            R = np.linalg.matrix_power(T, B)
            P = R.diagonal()/np.trace(R)
            Q = R**2
            root = Q.sum()/np.trace(R)**2
            L = 1/sqrt(root)
            def ix(pre):
                return [i for i, lab in enumerate(labels) if lab[:len(pre)] == pre]
            def mass(pre):
                return P[ix(pre)].sum()
            def pair(pre, other):
                return Q[np.ix_(ix(pre), ix(other))].sum()
            def c(pre):
                return pair(pre,pre)/(np.trace(R)*mass(pre))**2
            for depth in range(4):
                A = F = E = Dmean = rem = 0.
                for word in sorted(set(v[:depth] for v in labels)):
                    bprod = D = remain = 1.
                    ssum = 0.
                    for j in range(depth):
                        v, a = word[:j], word[:j+1]
                        p = mass(a)/mass(v)
                        q = pair(a,v)/pair(v,v)
                        f = pair(a,a)/pair(a,v)
                        assert f >= q-1e-12
                        den = p+q+f
                        s = ((p-q)/den)**2+(f-q)/den
                        assert -1e-12 <= s <= 1+1e-12
                        assert 1-sqrt(q/f) <= 3*s+1e-11
                        bprod *= sqrt(q/f)
                        D *= q/p
                        errors.append(abs(D-L*sqrt(c(a))*bprod))
                        remain *= 1-s
                        ssum += s
                    wt = mass(word)
                    E += wt*sqrt(c(word))*bprod
                    rem += wt*(1-sqrt(c(word)))
                    A += wt*min(1,ssum)
                    F += wt*(1-remain)
                    Dmean += wt*D
                errors += [abs(E-1/L),abs(Dmean-1)]
                d = 1-1/L
                assert d <= 3*A+rem+1e-11 and A <= 5*d+1e-11
                assert (1-exp(-1))*A-1e-11 <= F <= A+1e-11
                if depth == 3 and d>1e-8:
                    ratios.append(A/d)
    assert max(errors)<1e-11
    print('prefix identities, max residual %.3g, full A/d range %.6g %.6g' %
          (max(errors), min(ratios), max(ratios)))

def replication():
    # A smaller Z2 torus, two spatial axes and one time, 2 sites on each.
    # Enumerate gauge-fixed edge signs, sum over all subsets of a face orientation.
    sites = list(product(range(2), repeat=3))
    def shift(x, i):
        return x[:i]+(1-x[i],)+x[i+1:]
    tree = set()
    for x in sites[1:]:
        i = x.index(1)
        tree.add((shift(x,i),i))
    links = [(x,d) for x in sites for d in range(3) if (x,d) not in tree]
    ids = {edge:j for j,edge in enumerate(links)}
    words = np.arange(1<<len(links))
    def edge(x,i):
        if (x,i) in tree:
            return 0
        return (words>>ids[(x,i)])&1
    def flux(x,i,j):
        return edge(x,i)^edge(shift(x,i),j)^edge(shift(x,j),i)^edge(x,j)
    spatial = np.array([flux(x,0,1) for x in sites])
    total = spatial.sum(axis=0)+sum(flux(x,i,2) for x in sites for i in range(2))
    subset = np.array(list(product(range(2),repeat=8)))
    code = (2**np.arange(8))@spatial
    worst = 0.
    for beta in (.2, .7, 1.1):
        weights = np.bincount(code,weights=np.exp(-2*beta*total),minlength=256)
        ratios = np.exp(beta*(subset@subset[:,::-1].T))@weights/weights.sum()
        residual = np.log(ratios)-np.log(ratios[-1])*subset.sum(axis=1)/8
        assert residual.max()<2e-12
        worst = max(worst,residual.max())
    print('Z2 2x2x2: 3 couplings, 256 face subsets each, largest positive log residual %.3g'%worst)

def races():
    # Direct summation of the two-label law, both power series and first moments.
    errs=[]
    for p,q,f in ((.91,.1,.4),(.001,.4,.6),(.3,.3,.3),(.5,.5,.999)):
        probs=np.array([p,q,f])/(p+q+f)
        xi=[1,-1,0]
        zeta=[0,-1,1]
        mean=sum(probs[i]*probs[j]*(xi[i]*xi[j]+zeta[i])
                 for i,j in product(range(3),repeat=2))
        errs.append(abs(mean-(((p-q)/(p+q+f))**2+(f-q)/(p+q+f))))
        z=q/(q+f)
        a=np.array([comb(2*j,j)/4**j for j in range(300)])
        i=np.arange(len(a))
        u=z*np.sum(a*(1-z)**i)
        v=(1-z)*np.sum(a.cumsum()*z**i)
        errs.append(abs(u*v-sqrt(q/f)))
        assert (1-z)*np.sum(a.cumsum()**2*z**i) <= 6+1e-12
    assert max(errs)<1e-12
    print('race and root series (300 terms), max residual %.3g'%max(errs))

def controls():
    for S in (16.,64.,256.):
        t=4*log(S)
        def signal(rate):
            a=exp(-rate*t)
            rho=2*a/(1+a*a)
            return rho/(3+rho),log(1+rho)
        hidden, dh = signal(S**-2)
        massive, dm = signal(1)
        assert S**3*dm<=2/S
        assert S**3*massive<=2/(3*S)
        print('S=%3d: hidden s=%.8f Delta=%.8f, S^3 massive s=%.8f Delta=%.8f' %
              (S,hidden,dh,S**3*massive,S**3*dm))

if __name__ == '__main__':
    transfer_checks()
    replication()
    races()
    controls()
