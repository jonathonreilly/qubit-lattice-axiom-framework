"""AB24 finite same-lineage diagnostics only (not a proof or Wilson simulation)."""
import itertools
import math
from fractions import Fraction as Q
import numpy as np


def norm(a):
    return float(np.linalg.norm(a, 2))


def matrix_controls():
    rng = np.random.default_rng(2416)
    for _ in range(20):
        A = rng.uniform(0, 1, size=(12, 12))
        R = A @ A.T + np.diag(rng.uniform(.5, 8, 12))
        R /= norm(R)
        e, U = np.linalg.eigh(R)
        Rhalf = (U * np.sqrt(e)) @ U.T
        D = np.diag(rng.uniform(0, 3, 12))
        Dh = np.diag(np.sqrt(np.diag(D)))
        J = Dh @ R @ Dh
        kappa = norm(J)
        for rho, sigma in [(0.04, 0.13), (0.14, 0.6), (.5, .99), (.99, .99)]:
            P = U[:, e >= rho] @ U[:, e >= rho].T
            Q2 = U[:, e >= sigma] @ U[:, e >= sigma].T
            assert norm(P @ D @ P) <= kappa / rho + 1e-10
            phase = np.exp(1j * rng.uniform(-math.pi, math.pi, 12))
            M = np.diag(phase) @ D
            assert norm(P @ M @ Q2) <= kappa / math.sqrt(rho * sigma) + 1e-10
            # The same true normalization is used in conjugated insertion.
            J2 = Rhalf @ D @ Rhalf
            K = D.copy()
            for ell in range(1, 5):
                assert np.allclose(Rhalf @ K @ Rhalf, np.linalg.matrix_power(J2, ell))
                assert norm(P @ K @ Q2) <= norm(J2)**ell / math.sqrt(rho * sigma) + 1e-9
                K = K @ R @ D
        # Actual finite positive marked-loop trace-root bound and compression.
        for u in (4, 8, 16, 32):
            n0 = np.trace(np.linalg.matrix_power(R @ D, u))
            n1 = np.trace(np.linalg.matrix_power(J, u))
            assert math.isclose(n0, n1, rel_tol=2e-12)
            assert n1 >= kappa**u * (1-1e-12)
        G = np.diag([1]*8 + [0]*4)
        RG = G @ R @ G
        rG = norm(RG)
        assert norm(Dh @ RG @ Dh) <= kappa + 1e-10
        assert norm(Dh @ (RG/rG) @ Dh) <= kappa/rG + 1e-10

    # Deliberately insufficient control: rare stationary weight, no
    # simultaneous period power. Low band can place probability exactly one
    # on that rare set, contrary to an attempted vacuum-only proof.
    w = np.array([1-1e-7, 1e-7])
    psi = np.sqrt(w)
    R = .999*np.eye(2) + .001*np.outer(psi, psi)
    B = np.diag([0, 1])
    assert psi @ B @ psi < 1e-6
    assert norm(B) == 1
    assert norm(B @ R @ B) > .99
    print("AB24 positive spectral-band forms, mixed thresholds, true compression and rarity negative control: pass")


def face_control():
    # Every oriented link belongs to four spatial faces, at most 12 other
    # links share a face, a deterministic greedy coloring has <=13 colors.
    for n in (5, 6):
        X = list(itertools.product(range(n), repeat=3))
        edges = [(x,i) for x in X for i in range(3)]
        el = {e:set() for e in edges}
        def shift(x,i):
            y=list(x); y[i]=(y[i]+1)%n
            return tuple(y)
        for x in X:
            for i,j in itertools.combinations(range(3),2):
                f=((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))
                for e in f:
                    el[e].add(f)
        adj={e:set(y for face in el[e] for y in face if y!=e) for e in edges}
        assert all(len(el[e])==4 and len(adj[e])<=12 for e in edges)
        color={}
        for e in edges:
            used={color[y] for y in adj[e] if y in color}
            color[e]=next(k for k in range(13) if k not in used)
        assert all(len({color[e] for e in f})==4 for a in el.values() for f in a)
    # Scalar threshold and KL optimization checks.
    for c in (.51,.6,1,2,3):
        s=min(.1, c-.5)
        assert 0<s<4-math.sqrt(2) and 2/(4-s)<c
    p,q=.12,.4
    h=math.log(q*(1-p)/(p*(1-q)))
    KL=q*math.log(q/p)+(1-q)*math.log((1-q)/(1-p))
    assert math.isclose(h*q-math.log(1+p*math.expm1(h)),KL,rel_tol=1e-12)
    print("AB24 disjoint-face coloring, good-staple threshold and Chernoff algebra: pass")


def toy_controls():
    p=Q(1,10); lam=Q(19,20); w=(Q(3,4),Q(1,4)); qb=(p/4,p)
    def K(c,d):
        return lam*(c==d)+(1-lam)*w[d]
    def q(c,b):
        return qb[c] if b else 1-qb[c]
    states=list(itertools.product(range(2),repeat=2))
    # Direct exact marked-loop law via complete periods, not independent
    # selections of sites. Use transition matrix similar to true symmetric T.
    u=5
    Z=Q(0); allbad=Q(0); single=Q(0)
    Zeta=Q(0); Zeta2=Q(0); Zinv=Q(0); eta=Q(3,5)
    for path in itertools.product(states,repeat=u):
        W=Q(1)
        for j in range(u):
            c,b=path[j]; d,b1=path[(j+1)%u]
            W*=K(c,d)*q(d,b1)
        k=sum(b for c,b in path)
        Z+=W; single+=path[0][1]*W
        if k==u: allbad+=W
        Zeta+=W*eta**k; Zeta2+=W*eta**(2*k); Zinv+=W*eta**(-k)
    assert Z==1+lam**u
    assert allbad<=Z*p**u
    b0=7*p/16; b1=13*p/16
    assert single/Z-b0==(b1-b0)*lam**u/(1+lam**u)
    assert single/Z-b0>p/10  # prevents falsely treating all-band rarity as exact cancellation
    assert 1<=Zeta2*Z/(Zeta**2)<=(1-p*(1-eta))**(-u)
    assert Zinv*Zeta/(Z**2)>=1
    # Symmetric operator realization and full mark compression norm.
    w1=np.sqrt([float(x) for x in w])
    L=np.zeros((4,2))
    for j,(c,b) in enumerate(states): L[j,c]=math.sqrt(float(q(c,b)))
    S=float(lam)*np.eye(2)+float(1-lam)*np.outer(w1,w1)
    T=L@S@L.T
    F=np.diag([b for c,b in states])
    assert np.all(T>0)
    assert np.allclose(np.linalg.eigvalsh(T),[0,0,float(lam),1])
    assert norm(F@T@F)<=float(p)+1e-12
    assert math.isclose(np.trace(np.linalg.matrix_power(T,u)),float(Z),rel_tol=1e-12)
    # Physical edge and the relative connected difference approach exact limits.
    n=10000
    l=1-1/n**2
    assert n*(-math.log(l))<2/n
    assert abs((3/8)*l**n/(1+l**n)-3/16)<1/n
    print("AB24 coupled rare-bit bounded-heat gapless toy, explicit connected difference and normalized replication: pass")


if __name__=="__main__":
    matrix_controls()
    face_control()
    toy_controls()
