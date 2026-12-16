"""AL26 finite computational diagnostics (not a gap or continuum proof).

Requires NumPy.  Execute python alpoge26.py.
"""
import itertools
import math
import numpy as np


def cycle_and_bridge():
    # Deterministic positive toy transfer. The algebra requires only positivity.
    w = np.array([.11, .29, .60])
    t = np.array([[1.2,.4,.6],[.3,.7,.9],[.8,.2,1.7]])
    c = np.sqrt(w[:, None]*w[None,:])*t
    n, p = len(w), 4
    cp = [np.linalg.matrix_power(c, k) for k in range(p+1)]
    z = np.trace(cp[p])
    maxerr = 0.
    norm = 0.
    for path in itertools.product(range(n), repeat=p):
        q = math.prod(c[path[i], path[(i+1)%p]] for i in range(p))/z
        q_backward = cp[p][path[0], path[0]]/z
        for k in range(1,p):
            q_backward *= c[path[k-1], path[k]]*cp[p-k][path[k], path[0]]/cp[p-k+1][path[k-1],path[0]]
        maxerr = max(maxerr, abs(q-q_backward))
        norm += q
    assert abs(norm-1)<1e-14 and maxerr<1e-14

    # s=4 crossings with 3 interior slice states.
    b = np.array([.2,.6,.7])
    r = np.array([.3,.5,.8])
    z_bridge = b@cp[2]@r
    err2 = norm2 = 0.
    for x,y,v in itertools.product(range(n), repeat=3):
        q = b[x]*c[x,y]*c[y,v]*r[v]/z_bridge
        q_backward = b[x]*(cp[2]@r)[x]/z_bridge
        q_backward *= c[x,y]*(c@r)[y]/(cp[2]@r)[x]
        q_backward *= c[y,v]*r[v]/(c@r)[y]
        err2 = max(err2,abs(q-q_backward))
        norm2 += q
    assert abs(norm2-1)<1e-14 and err2<1e-14
    # True K mixing with flat-label normalized weights. All entries positive.
    g_weight=np.array([.25,.75])
    k=np.arange(1.,17.).reshape(8,2)
    g_flat_joint=k*g_weight[None,:]/8
    g_flat_joint/=g_flat_joint.sum()
    assert abs(g_flat_joint.sum()-1)<1e-14
    assert not np.allclose(g_flat_joint.sum(axis=1),1/8)
    print(f"cycle max discrepancy {maxerr:.3g}; bridge max discrepancy {err2:.3g}; postweight flat label need not uniform")


def rejection():
    w = np.array([.1,.4,.3,.2])
    beta, alpha = 3., 1.
    hq = np.array([.1,.1,1.4,1.4])
    h = hq + np.array([1,-1,.6,-.2])/beta
    q=w*np.exp(-beta*hq);q/=q.sum()
    target=w*np.exp(-beta*h);target/=target.sum()
    accept=np.exp(-alpha-beta*(h-hq))
    granted=q*accept
    assert accept.min() >= math.exp(-2*alpha)-1e-14
    assert np.max(np.abs(granted/granted.sum()-target))<1e-14

    # Exact real cell Haar weights; finite check of simple angular cells.
    theta=np.linspace(0,np.pi/2,10)
    wt=np.diff(np.sin(theta)**2)
    assert np.max(np.abs(wt))<=1 and abs(wt.sum()-1)<1e-15
    d=.9
    # Deterministic cell pairs with all coordinate displacements <=d/3.
    angles=[(.1,.2,.3),(.4,.7,1.1),(1.0,5.6,4.2)]
    def qcoords(t,p,s):
        return np.array([np.cos(t)*np.cos(p),np.cos(t)*np.sin(p),
                         np.sin(t)*np.cos(s),np.sin(t)*np.sin(s)])
    for t,p,s in angles:
        t2,p2,s2=t+d/3,p+d/3,s+d/3
        assert np.linalg.norm(qcoords(t,p,s)-qcoords(t2,p2,s2)) <= d+1e-14
    print(f"reject min acceptance {accept.min():.9f}; expected attempts {1/granted.sum():.9f}; exact accepted law checked")


def cubic_rule(k):
    r=math.ceil((k+1)/2)
    m=2*(k+1)
    x,w=np.polynomial.legendre.leggauss(r)
    t=(1+x)/2;w=w/2
    angle=2*np.pi*np.arange(m)/m
    z1=np.sqrt(t)[:,None,None]*np.exp(1j*angle)[None,:,None]*np.ones((1,1,m))
    z2=np.sqrt(1-t)[:,None,None]*np.exp(1j*angle)[None,None,:]*np.ones((1,m,1))
    weight=np.broadcast_to(w[:,None,None]/m**2,(r,m,m))
    return z1,z2,weight


def cubature():
    k=8
    z1,z2,w=cubic_rule(k)
    err=0.
    for a in range(k+1):
      for b in range(k+1-a):
        for c in range(k+1-a-b):
          for d in range(k+1-a-b-c):
            want=math.factorial(a)*math.factorial(c)/math.factorial(a+c+1) if a==b and c==d else 0
            got=np.sum(w*z1**a*z1.conj()**b*z2**c*z2.conj()**d)
            err=max(err,abs(got-want))
    assert err<1e-13 and np.all(w>0)
    # SU(2) denormalized one-link factor exp(beta <S,q>), worst |S| <= 6.
    beta=.1
    L=6*beta
    delta=1e-5
    n=math.ceil(max(2*math.e*L,(2*L+math.log(2/delta))/math.log(2)))
    k=n-1
    bound=2*math.exp(2*L+n*(1+math.log(L)-math.log(n)))
    assert bound<=delta
    z1,z2,w=cubic_rule(k)
    vec=np.array([1.0,-2.,.3,1.5]);vec*=L/np.linalg.norm(vec)
    dot=vec[0]*z1.real+vec[1]*z1.imag+vec[2]*z2.real+vec[3]*z2.imag
    got=np.sum(w*np.exp(dot))
    ref=sum((L*L/4)**j/(math.factorial(j)*math.factorial(j+1)) for j in range(30))
    actual=abs(got/ref-1)
    assert actual<=bound+1e-14
    print(f"cubature exact-degree monomial max residual {err:.3g}; {w.size} nodes, factor bound={bound:.3g}, observed={actual:.3g}")


def massless():
    # Single soft oscillator diagnostic: p_m from normalized powers.
    # Holding physical t fixed, rho tends to 1, B diverges.
    m=4; t=1.
    vals=[]
    for omega in (1.,.1,.01):
        rho=math.exp(-omega*t)
        denom=-math.expm1(-omega*t)
        p=denom**m/(-math.expm1(-m*omega*t))
        B=1/denom
        # Artificial growing physical time t=1/omega fixes moment & B
        rr=math.exp(-1.)
        pres=(1-rr)**m/(1-rr**m)
        vals.append((p,B,pres))
    assert vals[0][0]>vals[1][0]>vals[2][0]
    assert vals[0][1]<vals[1][1]<vals[2][1]
    assert vals[0][2]==vals[2][2]
    # Finite positive symmetric slow transfer, strict positivity but tiny gap.
    for eps in (.1,.01,1e-6):
        mat=np.array([[1-eps,eps],[eps,1-eps]])
        eig=np.linalg.eigvalsh(mat)
        assert np.all(mat>0)
        assert abs(-np.log(eig[0]/eig[1])+math.log(1-2*eps))<1e-12
    print("massless oscillator rows (p4,B,p4 at growing time):", vals)


if __name__=="__main__":
    cycle_and_bridge()
    rejection()
    cubature()
    massless()
    print("AL26 diagnostics: PASS")
