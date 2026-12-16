"""W28 finite diagnostics. numpy, no sampling. Run python3 wedge28.py."""
from itertools import product, combinations
from math import comb, exp, log1p, sqrt
import numpy as np
from numpy.polynomial.hermite_e import hermegauss

D = 18000


def gaussian_grid():
    # Each coordinate degree 7 exact, so cubic Wick norm is integrated.
    v, w = hermegauss(4)
    a = np.array(list(product(range(4), repeat=4)))
    return v[a], np.prod((w / w.sum())[a], axis=1)


def perturbed(x, beta, corrected=True):
    y = np.asarray(x)
    return y * ((3 - np.sum(y*y, axis=-1, keepdims=True)) / 2
                + (3 / beta if corrected else 0))


def wick_norm():
    G, w = gaussian_grid()
    u = np.array([1., 0., 0., 0.])
    for beta in [1., 2.5, 18., 60.]:
        x = u + G/sqrt(beta)
        y = perturbed(x, beta)
        assert np.allclose(w @ y, u, atol=1e-12)
        diag = [6/beta**2 + 3/beta**3] + [1/beta+1/beta**2+3/beta**3]*3
        assert np.allclose((y-u).T @ (w[:,None]*(y-u)), np.diag(diag),
                           atol=1e-12, rtol=1e-11)
        assert np.linalg.norm(w @ perturbed(x, beta, False)-u) > 2.9/beta
    print("cubic Wick radial and transverse moments, missing correction detected")


def right_inverse():
    # Finite positive slices in S^3. Arbitrary diagonal M. This tests W28.1
    # using exact Gaussian mean shifts instead of sampling a tilted Gaussian.
    X = np.array([[1.,0,0,0],[0.,1,0,0],[.8,.6,0,0],[-.6,0,0,.8]])
    mu = np.array([.05,.23,.34,.38])
    beta=2.25
    M = np.array([.41,.94,.28,.85])
    K = np.exp(beta*X@X.T)
    Q = M*np.sqrt(mu)
    T = Q[:,None]*K*Q
    eig, vec = np.linalg.eigh(T)
    r = eig[-1]
    psi = np.abs(vec[:,-1])
    pi = psi**2
    G,w = gaussian_grid()
    # Test all affine marks simultaneously, including constants.
    F = np.c_[np.ones(len(X)),X]
    CstarH = np.zeros_like(F)
    Hgram = np.zeros((5,5))
    Jgram = np.zeros_like(Hgram)
    # C*H contains b_x b_y, H*H contains b_x b_y times two Wick
    # polynomials evaluated with different offsets, same Gaussian.
    for i,x in enumerate(X):
        W_x = np.c_[np.ones(len(G)),perturbed(x+G/sqrt(beta), beta)]
        Jgram += pi[i]*(W_x.T@(w[:,None]*W_x))
        for j,y in enumerate(X):
            W_y = np.c_[np.ones(len(G)),perturbed(y+G/sqrt(beta), beta)]
            CstarH[i] += T[i,j]*psi[j]*(w@W_x)
            Hgram += psi[i]*T[i,j]*psi[j]/r*(W_x.T@(w[:,None]*W_y))
    assert np.allclose(CstarH,(r*psi)[:,None]*F,atol=1e-12)
    inverse = (psi[:,None]*F).T@np.linalg.solve(T/r,psi[:,None]*F)
    for difference in (Jgram-Hgram,Hgram-inverse):
        assert np.linalg.eigvalsh(difference).min() > -1.e-10
    assert np.linalg.norm(CstarH-psi[:,None]*F)>1.e-2
    print("finite full Gram right inverse and Jensen bounds, wrong top detected")


def vmf():
    # S^3 Haar latitude integrated by Chebyshev U quadrature. For a
    # transverse unit vector the conditional second moment is (1-x*x)/3.
    th = np.pi*np.arange(1,1025)/1025
    x = np.cos(th)
    worst=0.
    for beta, u, c in product([1,2,16,17,64,1000],[0,.4,4,6],[0,.5,.9,1]):
        weights = np.exp((x-1)*u*beta)*np.sin(th)**2
        weights /= weights.sum()
        mean = c*(weights@x)
        second = weights@(c*c*x*x+(1-c*c)*(1-x*x)/3)
        B = 1-second
        variance = second-mean**2
        assert B>=.2/beta and variance>=B/(23*beta)
        noise = B*(1/beta+1/beta**2+3/beta**3)+second*(6/beta**2+3/beta**3)
        assert noise<=50*B/beta and noise<=1150*variance
        worst=max(worst,noise/variance)
    print(f"vMF quadrature sampled max noise/variance={worst:.6g} (diagnostic only)")


def packing():
    for n in range(4,10):
        anchors=list(product(range(0,n-1,2),repeat=3))
        assert len(anchors)==(n//2)**3
        def step(x,direction):
            return tuple((v+int(i==direction))%n for i,v in enumerate(x))
        def face(x,a,b):
            return {(x,a),(x,b),(step(x,a),b),(step(x,b),a)}
        assert len(set.union(*(face(x,0,1) for x in anchors)))==4*len(anchors)
        chosen={(x,0) for x in anchors}
        for x in product(range(n),repeat=3):
            for a,b in combinations(range(3),2):
                assert len(chosen & face(x,a,b))<=1
    print("periodic plaquette packing and chosen-edge separation n=4..9")


def reads():
    # Complete homogeneous and elementary recursions with opposite sweeps.
    for k,P,m in product([2,5,9],[4,6,12],range(2,6)):
        ratio=.45
        spec=np.array([ratio**(j*P) for j in range(k+1)
                       for _ in range(comb(k,j))])
        U=(1+ratio**P)**k
        assert abs(sum(spec)-U)<2.e-12
        c=spec/spec.sum()
        h=np.zeros(m+1)
        e=np.zeros(m+1)
        h[0]=e[0]=1.
        for z in c:
            for j in range(1,m+1):
                h[j]+=z*h[j-1]
            for j in range(m,0,-1):
                e[j]+=z*e[j-1]
        g=e[m]/h[m]
        B=comb(m,2)/U
        assert 1+1e-12>=g>=max(0,1-B)*exp(-B)-1e-12
        if m==2:
            assert abs(g-(1-c@c)/(1+c@c))<2.e-12
            assert g >= (U-1)/(U+1)-1.e-12
    # Controls. For P=n, a=1/n the UV-only product purity is near one.
    for n in (16,128,1024):
        P=n
        z=exp(-P/n**2)
        t=D**(-float(P))
        uv=exp((n//2)**3*(log1p(t*t)-2*log1p(t)))
        rare=uv*(1+z*z)/(1+z)**2
        massless=uv*(1-z)/(1+z)
        read=lambda p: (1-p)/(1+p)
        assert read(uv)<1e-9 and read(rare)>.33 and read(massless)>.93
        print(f"P=n={n} UV/rare/massless reads {read(uv):.4g}, "
              f"{read(rare):.6f}, {read(massless):.6f}")


def tridiagonal():
    # Quadrature and QR in orthogonal latitude functions. Direct derivative
    # energy uses the angular eigenvalue j(j+1), not H_j's coefficient formula.
    th=np.pi*np.arange(1,1025)/1025
    x=np.cos(th)
    y=1-x*x
    for j,r in product(range(5),[0.,1.5,15.,80.]):
        b=8
        n=b-j
        w=y**(j+1)*np.exp(r*(x-1))
        A=np.stack([(1-x)**k for k in range(n+1)],axis=1)
        Ap=np.stack([np.zeros_like(x)]+[-k*(1-x)**(k-1)
                                        for k in range(1,n+1)],axis=1)
        Q,R=np.linalg.qr(np.sqrt(w)[:,None]*A)
        grad=(np.sqrt(w*y)[:,None]*(Ap-(j*x/y)[:,None]*A))@np.linalg.inv(R)
        energy=grad.T@grad+Q.T@((j*(j+1)/y)[:,None]*Q)
        X=Q.T@(x[:,None]*Q)
        d=X.diagonal()
        h=np.arange(n+1)
        diag=(h+j)*(h+j+2)+r*(np.cumsum(d)-d+(h+j)*d)
        off=r*(h[:-1]+j)*np.diag(X,1)
        predicted=np.diag(diag)+np.diag(off,1)+np.diag(off,-1)
        assert np.max(abs(predicted-energy))<2.e-5
        assert np.linalg.eigvalsh(energy)[-1]<=b*(b+2+4*r)+2.e-5
        if r==80 and j==1:
            assert np.max(abs(energy-np.diag(diag)))>1
    print("latitude energy tridiagonal identity and deleted-neighbor control")


if __name__=="__main__":
    wick_norm()
    right_inverse()
    vmf()
    packing()
    reads()
    tridiagonal()
