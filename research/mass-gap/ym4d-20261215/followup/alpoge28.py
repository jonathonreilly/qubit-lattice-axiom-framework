"""AL28 finite diagnostics. These tests do not validate continuum hypotheses."""
import numpy as np

rng = np.random.default_rng(281216)
def matrix_checks():
    # Spatial Z_7 acting on sites with four internal labels. A symmetric,
    # strictly positive PSD Markov matrix commuting with the translation.
    n, k = 7, 4
    size = n*k
    a = rng.uniform(.1,1,(size,size))
    a = a@a.T
    a = sum(np.roll(a,(k*j,k*j),(0,1)) for j in range(n))/n
    lap = np.diag(a.sum(axis=1))-a
    r = np.eye(size)-.011*lap/np.linalg.eigvalsh(lap)[-1]
    u = 3
    s = np.linalg.matrix_power(r,u)
    U = np.roll(np.eye(size),-k,axis=0)
    assert np.max(abs(U@s-s@U))<1e-13
    sectors = []
    for i in range(n):
        v = np.exp(2j*np.pi*np.arange(n)*i/n)/np.sqrt(n)
        emb = np.kron(v[:,None],np.eye(k))
        lam, vec = np.linalg.eigh(emb.conj().T@s@emb)
        sectors.append((lam[::-1],np.sqrt(size)*emb@vec[:,::-1]))
    def power(w,j):
        if j==0:
            return (w[:,:,None]*w.conj()[:,None,:]).reshape(size,-1)
        if j<0:
            return power(w.conj(),-j)
        out = w
        for _ in range(j-1):
            out = (out[:,:,None]*w[:,None,:]).reshape(size,-1)
        return out
    for chi,(ev,f) in enumerate(sectors):
        for j in [-2,0,1,2,3]:
            c = j*j if j else 2
            dest = sectors[(chi*j)%n][0]
            assert np.max(np.cumsum(1-dest)-c*np.cumsum(1-ev))<1e-11
            for m in (1,2,5):
                assert np.sum(dest**m)+1e-11 >= (np.maximum(1-c*(1-ev),0)**m).sum()
            for d in [1,2,4]:
                F = f[:,:d]
                A = np.linalg.norm(F,axis=1)
                G = A[:,None]*power(F/A[:,None],j)
                assert np.max(abs(U@G-np.exp(2j*np.pi*chi*j/n)*G))<1e-11
                H = G@G.conj().T/size
                assert np.linalg.eigvalsh(H)[-1] <= 1+1e-11
                assert abs(np.trace(H)-d)<1e-11
                assert d-np.trace(s@H).real <= c*(1-ev[:d]).sum()+1e-11
                if j==0:
                    h = np.linalg.norm(G.mean(axis=0))**2
                    assert sectors[0][0][1:].sum()+1e-11 >= d-h-2*(1-ev[:d]).sum()
    # Omitting row normalization need not yield a contraction.
    bad = power(sectors[1][1][:,:2],2)
    assert np.linalg.eigvalsh(bad@bad.conj().T/size)[-1] > 1.01
    print('Z7 x 4 internal labels, all sector sums and contraction tests passed')

def angle_check():
    # A rank 3 slow subspace with a rare class and perturbation away from atoms.
    k = 9
    p = np.array([.69,.29,.02])
    pi = np.repeat(p/3,3)
    rt = np.sqrt(pi)
    q = np.kron(np.eye(3),np.ones((3,3))/3)
    X = rng.uniform(0,1,(k,k))
    X = X@X.T
    lap = np.diag((X@rt)/rt)-X
    lap /= np.linalg.eigvalsh(lap)[-1]
    for ee in [1e-10, .028]:
        R = .35*np.eye(k)+.65*q-ee*lap
        assert R.min()>0
        u = 4
        ev, vec = np.linalg.eigh(R)
        ev = ev[::-1]
        F = vec[:,::-1][:,:3]/rt[:,None]
        d=3
        A = np.linalg.norm(F,axis=1)
        w = F/A[:,None]
        C = w@w.T
        z = np.log(A[:,None]/A[None,:])
        J = np.linalg.matrix_power(R,u)*np.outer(rt,rt)
        mu = pi*A*A
        D = (1-ev[:d]**u).sum()
        B = D/(1-ev[d]**u)
        b = (C*C*(1-C*np.exp(-z*z/2)))@mu
        assert mu@b <= 2*B+1e-11
        gram = np.outer(A,A)*C*C*np.exp(-z*z/2)
        # Independent evaluation of the Gaussian average by quadrature.
        nodes, weights = np.polynomial.hermite.hermgauss(60)
        G = (w[:,:,None]*w[:,None,:]).reshape(k,-1)*A[:,None]
        H = np.zeros((k,k),complex)
        for t,y in zip(nodes,weights):
            Gt = G*np.exp(1j*np.sqrt(2)*t*np.log(A))[:,None]
            H += y*(Gt@Gt.conj().T)/np.sqrt(np.pi)
        assert np.max(abs(H-gram))<1e-11
        assert d-(gram*J).sum() <= 2*D+1e-11
        P = (F*rt[:,None])@(F*rt[:,None]).T
        assert abs(mu@b-(d-np.trace(P@(gram*np.outer(rt,rt)))))<1e-11
        if ee<1e-7:
            h = 1/16
            dist = np.sqrt(np.maximum(0,2*(1-C)+z*z))
            assert b.max() < h*h/512
            assert np.all((dist<h)==(q>0))
            ex=0.
            for label in range(d):
                i = np.where(np.arange(k)//3==label)[0]
                K = R[np.ix_(i,i)]
                v = rt[i]/np.linalg.norm(rt[i])
                fail = 1-v@np.linalg.matrix_power(K,u)@v
                ex += fail
                assert np.trace(np.linalg.matrix_power(K,3*u))+1e-11 >= (1-fail)**3
            assert ex <= 4*B/(h*h/512)+2112*D/h**2
        print('angle cost %.7g <= %.7g' %(mu@b,2*B))

def controls():
    for d in (2,5,20,1000):
        a = 1e-5
        u = round(1/a)
        lam = np.exp(-a*a)
        D = (d-1)*(1-lam**u)
        e = d*(1-(lam+(1-lam)/d)**u)
        assert abs(e/D-1)<2e-5
        shift = (1-lam**u)/(1+(d-1)*lam**u)
        assert shift < 1e-5
    p = 1e-90
    rare = (lam+(1-lam)*p)**u/(1+lam**u)
    assert abs(rare-.5)<1e-5
    for d in (2,3,8):
        z = np.exp(-1e-6)
        B = np.sum(1-z**np.arange(d))/(1-z**d)
        assert abs(B-(d-1)/2)<1e-5
    print('rare trace %.8f, growing rank, moved-cell and massless controls passed' % rare)

if __name__ == '__main__':
    matrix_checks()
    angle_check()
    controls()
