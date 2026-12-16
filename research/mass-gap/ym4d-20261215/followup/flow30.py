"""FL30 finite author-side diagnostics. Synthetic links, no Wilson sampling."""
from itertools import combinations, product
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

def mul(x, y):
    s, a = x[..., :1], x[..., 1:]
    t, b = y[..., :1], y[..., 1:]
    return np.concatenate((s*t-(a*b).sum(-1,keepdims=True),
                           s*b+t*a+np.cross(a,b)), axis=-1)

def conj(x):
    return x*np.array([1.,-1.,-1.,-1.])

def pure(x):
    return np.concatenate((np.zeros_like(x[..., :1]), x),axis=-1)

def qexp(x):
    a = np.linalg.norm(x, axis=-1, keepdims=True)
    return np.concatenate((np.cos(a), np.sinc(a/np.pi)*x), axis=-1)

def cells(n, k):
    return [(x, dirs) for dirs in combinations(range(3), k)
            for x in product(*(range(n-int(i in dirs)) for i in range(3)))]

def shifted(x, i):
    return tuple(v+int(i==j) for j,v in enumerate(x))

def incidence(small, large):
    lookup = {v:i for i,v in enumerate(small)}
    out = np.zeros((len(large),len(small)))
    for r,(x,dirs) in enumerate(large):
        for j,i in enumerate(dirs):
            rest=dirs[:j]+dirs[j+1:]
            out[r,lookup[shifted(x,i),rest]]=(-1)**j
            out[r,lookup[x,rest]]=-(-1)**j
    return out

def heatrow(n, t, edge):
    d = np.diff(np.eye(n),axis=0)
    return expm(-t*(d@d.T if edge else d.T@d))

def open_flow():
    rng = np.random.default_rng(30017)
    n=3
    pt, ed, fa, cu = [cells(n,k) for k in range(4)]
    d0,d1,d2 = [incidence(*pair) for pair in [(pt,ed),(ed,fa),(fa,cu)]]
    assert not np.any(d1@d0) and not np.any(d2@d1)
    A1=d1.T@d1+d0@d0.T
    A2=d1@d1.T+d2.T@d2
    t=.37
    H2=expm(-t*A2)
    assert np.max(np.abs(H2@d1-d1@expm(-t*A1)))<2e-14
    D,N = heatrow(n,t,True), heatrow(n,t,False)
    block = np.kron(np.kron(D,D),N)
    assert np.max(np.abs(H2[:len(block),:len(block)]-block))<2e-14
    # A planted periodic transverse boundary gives a different heat row.
    wrong_lap=np.diff(np.eye(n),axis=0)
    wrong_lap=wrong_lap.T@wrong_lap
    wrong_lap += np.outer([1,0,-1],[1,0,-1])
    assert np.max(np.abs(expm(-t*wrong_lap)-N))>.05
    E={e:i for i,e in enumerate(ed)}
    V={x:i for i,(x,_) in enumerate(pt)}
    start=np.array([V[x] for x,_ in ed])
    stop=np.array([V[shifted(x,i)] for x,(i,) in ed])
    word=np.array([[E[x,(i,)],E[shifted(x,i),(j,)],
                    E[shifted(x,j),(i,)],E[x,(j,)]] for x,(i,j) in fa])
    def loops(q):
        w=q[word].copy()
        w[:,2:]=conj(w[:,2:])
        return w
    def cyclic(w,j):
        return mul(mul(w[:,j],w[:,(j+1)%4]),
                   mul(w[:,(j+2)%4],w[:,(j+3)%4]))
    def plaquettes(q):
        return cyclic(loops(q),0)
    def force(q, wrong=False):
        w=loops(q)
        out=np.zeros((len(ed),3))
        for j in range(4):
            idx=j if j<2 or wrong else (j+1)%4
            np.add.at(out,word[:,j],(-1 if j<2 else 1)*cyclic(w,idx)[:,1:])
        return out
    def rhs(_,flat,damp):
        q=flat.reshape(-1,4)
        out=mul(pure(force(q)),q)
        if damp:
            eta=pure(d0.T@q[:,1:])
            out+=mul(eta[start],q)-mul(q,eta[stop])
        return out.ravel()
    def evolve(q,damp):
        sol=solve_ivp(rhs,[0,t],q.ravel(),args=(damp,),method="DOP853",
                      rtol=1e-11,atol=2e-13)
        assert sol.success
        return sol.y[:,-1].reshape(-1,4)
    def mark(q):
        f=plaquettes(q)
        j=fa.index(((0,0,0),(0,1)))
        r=q[E[(0,0,0),(2,)]]
        return np.linalg.norm(f[j,1:]-mul(mul(r,f[j+1]),conj(r))[1:])
    x=rng.normal(size=(len(ed),3))
    u=qexp(.24*x)
    h=rng.normal(size=x.shape)
    def energy(s):
        return (1-plaquettes(mul(qexp(s*h),u))[:,0]).sum()
    der=(energy(1e-6)-energy(-1e-6))/(2e-6)
    assert abs(der+(h*force(u)).sum())<1e-7
    assert abs(der+(h*force(u,True)).sum())>1e-2
    y=evolve(u,False)
    z=evolve(u,True)
    assert np.max(np.abs(plaquettes(y)[:,0]-plaquettes(z)[:,0]))<1e-9
    assert abs(mark(y)-mark(z))<1e-9
    assert np.max(np.abs(y-z))>1e-3
    errors=[]
    for a in [.012,.006,.003]:
        q=qexp(a*x)
        p=evolve(q,True)
        errors.append(np.max(np.abs(plaquettes(p)[:,1:]-H2@plaquettes(q)[:,1:])))
    ratios=np.array(errors[:-1])/errors[1:]
    assert 3.6<ratios.min() and ratios.max()<4.4
    print("open Wilson flow, gauge damping, reversed-edge and boundary controls")
    print("curvature error ratios when halving the input",*(f"{r:.4f}" for r in ratios))

def slices():
    n=8
    t=.012*n*n
    D,N=heatrow(n,t,True),heatrow(n,t,False)
    z=np.array([1,3,4,6])
    w=np.array([1,-1,-1,1])
    row=w@N[z]
    assert abs(row.sum())<1e-13 and abs(row@np.arange(n))<1e-13
    assert abs((np.array([1,-1,1,-1])@N[z])@np.arange(n))>.1
    # Check lattice time Green functions independently by finite tridiagonal inversion.
    for p in [.4,1.3,3.7]:
        d=np.diff(np.eye(181),axis=0)
        lap=d.T@d+p*np.eye(181)
        center=np.linalg.solve(lap,np.eye(181)[:,90])
        for off in [0,1,8,13]:
            exact=np.exp(-off*np.arccosh(1+p/2))/np.sqrt(p*(p+4))
            assert abs(center[90+off]-exact)<5e-14
    size=32
    a=4*np.sin(np.pi*np.fft.fftfreq(size))**2
    B=a[:,None,None]+a[None,:,None]
    p=B+a[None,None,:]
    k=np.divide(B,np.sqrt(p*(p+4)),out=np.zeros_like(p),where=p>0)
    for name,nrow in [("point",N[4]),("difference",row)]:
        field=n*n*np.einsum('i,j,k->ijk',D[3],D[3],nrow)
        spec=abs(np.fft.fftn(field,s=(size,)*3,axes=(0,1,2)))**2
        v=(spec*k).mean()
        c=(spec*k*np.exp(-2*np.arccosh(1+p/2))).mean()
        assert 0<c<v
        # 3-color Gaussian square mark against a full 6D determinant.
        cov=np.kron([[v,c],[c,v]],np.eye(3))
        det=np.linalg.det(np.eye(6)+2*cov)**(-.5)
        centered=((1+2*v)**2-4*c*c)**(-1.5)-(1+2*v)**(-3)
        assert abs(centered-(det-(1+2*v)**(-3)))<2e-15 and centered>0
        assert abs(det-centered)>1e-9
        print(name,"finite spatial grid, gap 2, centered covariance",f"{centered:.8g}")

def spectral():
    # Heat rows computed by matrix exponential. Check their leading Fourier orders.
    n=16
    D,N=heatrow(n,.017*n*n,True),heatrow(n,.017*n*n,False)
    x=np.arange(n)/n
    y=np.arange(n-1)/n
    z=np.array([2,6,9,13])
    diff=np.array([1,-1,-1,1])@N[z]
    assert diff@(x*x)>0
    for row in [N[8],diff]:
        def ray(r):
            # Unit direction (1,1,1)/sqrt(3), a fixed nonaxial cone test.
            p=r/np.sqrt(3)
            val=(D[7]@np.exp(-1j*p*y))**2*(row@np.exp(-1j*p*x))
            return r**3*abs(val)**2
        slope=np.log2(ray(.02)/ray(.01))
        if row is diff:
            assert abs(slope-7)<1e-3
        else:
            assert abs(slope-3)<1e-3
    # Independently evaluate the convolution expansion on a finitely supported law.
    prob=np.array([0.,.09,.12,.07])
    v=prob.sum()
    base=np.convolve(prob,prob)
    packet=np.ones(1)
    coeff=(1+2*v)**(-3)
    times=np.array([0.,.2,1.])
    total=np.zeros_like(times)
    for k in range(1,25):
        packet=np.convolve(packet,base)
        coeff*=4*(k+.5)/(k*(1+2*v)**2)
        total+=coeff*np.exp(-np.outer(times,np.arange(len(packet))))@packet
    cross=np.exp(-np.outer(times,np.arange(len(prob))))@prob
    truth=((1+2*v)**2-4*cross**2)**(-1.5)-(1+2*v)**(-3)
    assert np.max(abs(total-truth))<1e-14
    assert np.max(abs(total-truth-(1+2*v)**(-3)))>.01
    print("point and difference low-frequency powers, centered spectral convolutions")

if __name__=="__main__":
    open_flow()
    slices()
    spectral()
