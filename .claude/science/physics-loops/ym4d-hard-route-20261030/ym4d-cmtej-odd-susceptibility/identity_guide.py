# GUIDE only (floating point). Checks the chair identities on random SU(2) slices.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def qmul(p,q):
    a1,b1,c1,d1 = np.moveaxis(p,-1,0); a2,b2,c2,d2 = np.moveaxis(q,-1,0)
    return np.stack([a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2,
                     a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2],-1)
def conj(q): return q*np.array([1,-1,-1,-1])
def dot(p,q): return (p*q).sum(-1)
def run(shape, scale):
    # links near identity with spread 'scale' (scale large = Haar-like)
    U = []
    for d in range(3):
        v = rng.normal(size=shape+(4,)); v[...,0] += 1.0/scale
        U.append(v/np.linalg.norm(v,axis=-1,keepdims=True))
    sh = lambda f,d,k: np.roll(f,-k,axis=d)          # f(a + k e_d)
    def link(x_shift, d, sign):
        # quaternion for step sign*e_d starting at a+x_shift (array over a)
        if sign>0:
            f = U[d]
            for dd,k in enumerate(x_shift): f = sh(f,dd,k)
            return f
        xs = list(x_shift); xs[d]-=1
        f = U[d]
        for dd,k in enumerate(xs): f = sh(f,dd,k)
        return conj(f)
    def path_trace(steps):
        pos=[0,0,0]; prod=None
        for (d,s) in steps:
            q = link(pos,d,s); prod = q if prod is None else qmul(prod,q); pos[d]+=s
        assert pos==[0,0,0]
        return 2*prod[...,0]
    C  = [(1,1),(0,1),(1,-1),(2,1),(0,-1),(2,-1)]
    mC = [(d,-s) for (d,s) in C]
    g = path_trace(C) - path_trace(mC); S_paths = g.sum()
    u = U[0]
    T  = lambda j,v: qmul(qmul(U[j], sh(v,j,1)), conj(sh(U[j],0,1)))
    Ts = lambda j,v: qmul(qmul(conj(sh(U[j],j,-1)), sh(v,j,-1)), sh(sh(U[j],j,-1),0,1))
    ip = lambda v,w: dot(v,w).sum()
    S_op = 2*(ip(T(1,u),T(2,u)) - ip(Ts(1,u),Ts(2,u)))
    S_comm = 2*(ip(u,Ts(1,T(2,u))) - ip(u,T(2,Ts(1,u))))
    D  = lambda j,v: T(j,v)-v
    Dsd= lambda j,v: Ts(j,v)-v
    w = Dsd(2,u)
    S_ibp = 2*ip(D(1,u), D(1,w)-D(2,w))
    # second-order pointwise bound |g_a| <= 4 * sum of deficits of the four faces
    def face(d1,d2,base):  # plaquette quaternion along +d1,+d2,-d1,-d2 from a+base
        return path_trace_shift([(d1,1),(d2,1),(d1,-1),(d2,-1)], base)
    def path_trace_shift(steps, base):
        pos=list(base); prod=None
        for (d,s) in steps:
            q = link(pos,d,s); prod = q if prod is None else qmul(prod,q); pos[d]+=s
        return prod[...,0]
    e = lambda d1,d2,base: 1 - path_trace_shift([(d1,1),(d2,1),(d1,-1),(d2,-1)], base)
    bound = 4*(e(1,0,[0,0,0]) + e(0,2,[0,0,0]) + e(1,0,[-1,-1,0]) + e(0,2,[-1,0,-1]))
    ratio = np.max(np.abs(g)/np.maximum(bound,1e-300))
    return S_paths, S_op, S_comm, S_ibp, ratio
for shape in [(3,4,5),(4,4,4),(5,3,6)]:
    for scale in [0.05,0.3,5.0]:
        r = run(shape,scale)
        print(shape, scale, "S_paths=%.12f S_op-S=%.2e S_comm-S=%.2e S_ibp-S=%.2e max|g|/bound=%.4f"
              % (r[0], r[1]-r[0], r[2]-r[0], r[3]-r[0], r[4]))
