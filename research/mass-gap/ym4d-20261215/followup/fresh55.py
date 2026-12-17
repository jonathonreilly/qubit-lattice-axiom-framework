"""Deterministic diagnostics only. Run with python3 -B fresh55.py and NumPy."""
import math
import numpy as np

np.set_printoptions(precision=8, suppress=True)
eye = np.eye(4)
fourier = np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
def diag_transform(eig):
    return (fourier * np.array(eig)) @ fourier.T

def near(a,b):
    assert np.allclose(a,b,atol=2e-11,rtol=2e-10),(a,b)

def test(beta):
    # Open two-plaquette Z2 graph with 7 links. Five tree edges include
    # the common edge. Uniform quotient measure absorbed into the matrices.
    r = math.tanh(beta)
    lengths = np.array([0,4,4,6])
    def K(t):
        return diag_transform(r ** (t*lengths))
    S = diag_transform(r ** (np.array([0,3,3,4]) / 2))
    J0 = diag_transform(r ** np.array([0,1,1,2]))
    near(S@J0@S,K(1))
    M = np.exp(beta*np.array([1,0,0,-1]))
    vals,vecs = np.linalg.eigh(M[:,None] * K(1) * M[None,:])
    vals,vecs = vals[::-1],vecs[:,::-1]
    lam = vals[0]
    phi = abs(vecs[:,0])
    pi,h = phi**2,M*phi
    H = S@h
    nu = H*(J0@H)/lam
    C = S*h[None,:]/H[:,None]
    Ct = C.T*nu[None,:]/pi[:,None]
    L = J0*H[None,:]/(J0@H)[:,None]
    P = K(1)*h[None,:]/(K(1)@h)[:,None]
    near(Ct@L@C,P)
    near(Ct.sum(1),np.ones(4))
    assert np.linalg.norm(Ct-S)>1.e-2  # dropping all gauge posterior weights
    rho = .93
    def delay(T):
        return (1-rho)*np.linalg.solve(eye-rho*T,T)
    def cost(T):
        return (T-delay(T))/rho
    Y = eye-delay(C@Ct)
    dL = delay(L)
    assert np.linalg.norm(Y@L-L@Y)>1.e-4
    def dot(a,b):
        return (a*nu)@b
    v = (vecs[:,1:] @ np.array([1.,2.,3.]))/phi
    z = dL @ C @ v
    J = dot(z,Y@z)
    H1 = dot(Y@z,(eye-dL)@Y@z)
    held = dot(C@v,cost(L)@C@v)
    actual = (pi*v)@cost(P)@v
    fixed = held + J*J/(J-rho*H1)
    near(actual,held+dot(z,np.linalg.solve(eye-rho*Y@(eye-dL),Y@z)))
    assert held < fixed <= actual+1.e-11
    # Test the path energy and integrated eigenvalue inequalities separately.
    G = diag_transform(-lengths*math.log(r))
    hm = M*M*(K(1)@(M*M))  # two open steps
    ratio = max(hm/h)/min(hm/h)
    assert ratio > 1+1.e-6
    nodes,weights = np.polynomial.legendre.leggauss(96)
    mu,loss = np.zeros(3),0.
    for u,w in zip((1+nodes)/2,weights/2):
        t,wt = u**3,3*u**2*w
        b,c = K(t)@h,K(1-t)@h
        W = np.sqrt(b*c/lam)
        A = G-np.diag((G@W)/W)
        near(A@W,np.zeros(4))
        near(W@W,1.)
        alpha = np.linalg.eigvalsh(A)[1:]
        mu += wt*alpha
        Wm = np.sqrt((K(t)@hm)*(K(1-t)@hm))
        alpham = np.linalg.eigvalsh(G-np.diag((G@Wm)/Wm))[1:]
        assert np.all(alpha <= (ratio**2)*alpham+1.e-10)
        assert np.all(alpham <= (ratio**2)*alpha+1.e-10)
        f = (K(t)@(h*v))/b
        D = -np.sum(G*c[:,None]*b[None,:]*(f[:,None]-f[None,:])**2)/lam
        assert D >= 2*(f*W)@A@(f*W)-1.e-11
        loss += wt*D
    near(loss,(pi*v)@v-(pi*(P@v))@(P@v))
    energies = -np.log(vals[1:]/lam)
    assert min(np.cumsum(energies-mu)) >= -1.e-11
    assert sum(np.exp(-2*energies)) <= sum(np.exp(-2*mu))+1.e-11
    print(f"beta {beta:.2f}  held {held:.8f}  corrected {fixed:.8f}  actual {actual:.8f}")
    print("  energy partial-sum margins",np.cumsum(energies-mu))

def cycle_and_projection(m):
    a = 1/m
    rho = 1-a
    for E in (1.,a):
        x,r = math.exp(-a*E),math.exp(-a*a*E)
        ell = lambda p:(1-p)/(1-rho*p)
        # Cycle relative correction. Scalar identities only.
        j = ((1-rho)*r/(1-rho*r))**2*(x/r)*ell(x/r)
        h = j*ell(x/r)*ell(r)
        near(ell(x),ell(r)+j*j/((j-rho*h)*x))
        # Independent derivation from the four correlated sign pairs.
        s,t = 2*fourier[:,1],2*fourier[:,2]
        p = (1+math.sqrt(x)*s*t)/4
        def project(b):
            return (1+b[:,None]*b[None,:])*p[None,:]
        U,V = project(s),project(t)
        z = V@s
        Yz = z-U@z
        jj,hh = (p*z)@Yz,(p*Yz)@(eye-V)@Yz
        near(jj,x*(1-x))
        near(hh,x*jj)
        near(ell(x),jj*jj/((jj-rho*hh)*x))
        print(f"m {m:4d} E {E:.7f} cycle-held {ell(r):.7f} signs-first {jj/x:.7f} full {ell(x):.7f}")

def tiny():
    for E in (1.e-4,0.):
        c = lambda w: (1-1.e-12)*math.exp(-2*w)+1.e-12*math.exp(-2*w*E)
        q = lambda w:c(w+1)/c(w)
        assert q(0)<.14 and q(40)>.999
        print(f"E {E:.4f} tiny-return ratios {q(0):.8f} {q(40):.8f}")

def su2_jumps(beta):
    # Compare the restricted jump multiplier with the full log Bessel one.
    # Squared sine is stable at the tiny quadrature angles.
    def log_i(j):
        term = total = 1.
        for k in range(1,100):
            term *= (beta/2)**2/(k*(j+k))
            total += term
        return j*math.log(beta/2)-math.lgamma(j+1)+math.log(total)
    nodes,weights = np.polynomial.legendre.leggauss(96)
    u = (nodes+1)/2
    t = u**3/beta
    dx = 3*u*u*weights/(2*beta)
    charge = dx * (2/math.pi)*np.sin(t)**2*(1-3*np.log(u))/t**4
    ratios = []
    for l in (1,4,16,64,128):
        freqs = np.arange(-l,l+1,2)
        loss = 2*np.mean(np.sin(np.outer(t,freqs)/2)**2,axis=1)
        b = charge@loss
        actual = log_i(1)-log_i(l+1)
        assert 0 < 1.e-5*b < actual
        ratios.append(b/actual)
    print(f"SU2 beta {beta:d} restricted/full multipliers",np.array(ratios))

for beta in (.76,1.27):
    test(beta)
for m in (32,512,2048):
    cycle_and_projection(m)
tiny()
for beta in (2,8):
    su2_jumps(beta)
