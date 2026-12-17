"""Two thermal circles. Deterministic floating checks, no Yang--Mills simulation."""
import numpy as np
from scipy.special import ive
from math import exp, acosh, cosh, tanh, ceil, log, sqrt
from scipy.stats import binom

def compare(a, b, eps=3e-9):
    np.testing.assert_allclose(a, b, rtol=eps, atol=2e-13)

def paired(Q, m, k, span):
    # Q includes square roots of reference weights. No Perron vector required.
    assert np.min(Q) > 0 and k >= 1 and k+span < m and span % 2 == 0
    d = len(Q)
    lam = np.linalg.eigvalsh(Q)
    assert lam[0] > -1.e-13
    Q = Q/lam[-1]
    lam = lam/lam[-1]
    heat = sum(lam[:-1]**(2*m))
    heat2 = sum(lam[:-1]**(4*m))
    p = (1+heat2)/(1+heat)**2
    z = np.trace(np.linalg.matrix_power(Q, 2*m))
    compare(z, 1+heat)
    B = np.kron(Q,Q)
    sw = np.arange(d*d).reshape(d,d).T.ravel()
    raw = [np.eye(d*d)]
    for i in range(2*m):
        raw.append(raw[-1]@B)
    H = [a + a[sw] for a in raw]
    mass = H[m]**2
    norm = mass.sum()
    compare(norm, 2*z*z*(1+p))
    F = [None] + [(a-a[sw])/h for a,h in zip(raw[1:],H[1:])]
    v = {}
    for i in range(k, m+1):
        v[i] = (H[i]*H[2*m-i]*F[i]**2).sum()/norm
    # Avoid subtracting nearly equal floating-point partition functions.
    compare(v[m]*((1+heat)**2+1+heat2)/(2*heat+heat**2-heat2),1.,eps=5.e-6)
    A = raw[m]
    r = H[m]/A
    same = A*A/(z*z)
    compare(same.sum(),1.)
    compare((same*r).sum(),1+p)
    compare((same*r*r).sum(),2*(1+p))
    same_mid = (A*A+A[sw]**2)/(2*z*z)
    agree = ((A/H[m])**2+(A[sw]/H[m])**2)
    w = 1./agree
    compare((same_mid*w).sum(),1+p)
    assert np.max(w)<=2+1.e-12 and np.min(w)>=1.-1.e-12
    assert (same_mid*(2*w*w-w)).sum()<=6+1.e-12
    compare((same_mid*w*F[m]**2).sum(),(1+p)*v[m])
    # A repeated sign has square 1. Two fresh draws give the signed product.
    assert abs(v[m]-1) > .1
    ids = np.arange(k,k+span+1)
    C = np.empty((len(ids),len(ids)))
    for r,i in enumerate(ids):
        for s,j in enumerate(ids):
            if j<i: continue
            # Direct joint marginal rather than using the predicted v_max.
            C[r,s] = C[s,r] = (((H[i]*F[i])@raw[j-i])*(H[2*m-j]*F[j])).sum()/norm
            compare(C[r,s], v[j])
    P = np.linalg.inv(C)
    G = P / np.sqrt(np.outer(np.diag(P),np.diag(P)))
    assert np.max(np.abs(np.triu(G,2))) < 1.e-8
    worst = 1.
    for pos in range(1,span,2):
        i = k+pos
        # Direct variance of the middle given the two neighbors. Each is
        # one ordered pair of row values. The two bridges have independent
        # interiors conditional on those rows.
        loss = 0.
        xy = yy = 0.
        for a in range(d*d):
            f = F[i][a]
            if np.all(f==0): continue
            probs = np.outer(H[i-1][a], H[2*m-i-1][a])*raw[2]/norm
            post = ((B*f)@B)/raw[2]
            post2 = ((B*f**2)@B)/raw[2]
            loss += np.sum(probs*(post2-post**2))
            # Use a lazy local redraw as trial. Its scale should cancel.
            lazy = .07
            # Enumerate the lazy displacement, retaining both copies and
            # both outcome probabilities at fixed neighbors in the small cases.
            if d<=4:
                joint = np.einsum('ab,bc,ac->abc',B,B,probs/raw[2])
                mean = (1-lazy)*f[None,:,None]+lazy*post[:,None,:]
                jump = f[None,:,None]-mean
                xy += np.sum(joint*f[None,:,None]*jump)
                yy += np.sum(joint*jump*jump)
        if d<=4:
            compare(xy**2/(yy*loss),1.,eps=2.e-6)
            assert 2*xy-yy < loss/2
        def resid(t):
            js = [p0 for p0 in (pos-t,pos+t) if 0<=p0<=span]
            z0 = C[js,pos]
            return C[pos,pos]-z0@np.linalg.solve(C[np.ix_(js,js)],z0)
        a1,a2 = resid(1),resid(2)
        assert loss <= a1 + 2.e-13
        compare(a1/a2,1-G[pos,pos-1]**2-G[pos,pos+1]**2,eps=3.e-7)
        worst = min(worst,loss/a2)
    if .5 < worst < 1:
        h = acosh(1./np.sqrt(2*(1-worst)))
        assert np.sqrt(v[k+span]/v[k]) <= 1/cosh(h*span)+1.e-9
        assert heat <= 2/(cosh(h*span)**2-1)+1.e-10
    return heat, v[m], worst

def bit(t):
    return np.array([[1+t,1-t],[1-t,1+t]])/2.

def loop(n,b):
    # A square spatial plaquette with four kinetic links. Probability-Haar
    # class quadrature absorbs sin(theta) in each character.
    th = np.arange(1,n+1)*np.pi/(n+1)
    deg = np.arange(1,50)
    A = np.sqrt(2/(n+1))*np.exp(.5*b*np.cos(th))[:,None]*np.sin(np.outer(th,deg))
    return (A*(ive(deg,b)/ive(1,b))**4)@A.T

def report(name,vals):
    print('%-16s excess %.6g  middle %.6g  min ratio %.6g' % ((name,)+vals))

def multilevel():
    # Binomial moments on a truncated 14-standard-deviation window.
    # Nonconstant conditional means and nonconstant agreement weights.
    eps = .25
    mass = np.array([.50,.35,.15])
    weight = np.array([2.,1.6,1.1])
    g = np.array([0.,-.03,.5])
    B = np.sum(weight*mass*g**2)
    def moments(n,h,t):
        r = (1+t)/2.
        rad = 14*sqrt(n*r*(1-r))
        counts = np.arange(max(0,int(n*r-rad)),min(n,ceil(n*r+rad))+1)
        probs = binom.pmf(counts,n,r)
        compare(probs.sum(),1.,eps=1.e-6)
        phi = np.maximum(0.,abs(2*counts/n-1)-h)**2
        return probs@phi,probs@(phi*phi)
    old = np.zeros((len(g),2))
    h = 1.
    price = 0.
    mean = 0.
    while h>eps*sqrt(B)/16:
        h /= 2
        n = ceil(64*log(4/(eps*B))/h**2)
        now = np.array([moments(n,h,t) for t in g])
        mean += (weight*mass)@(now[:,0]-old[:,0])
        g2 = (2*weight**2-weight)*mass
        paid = g2@(now[:,1]+old[:,1]-2*now[:,0]*old[:,0])
        price = max(price,paid/(h*h*B))
        old = now
    assert abs(mean-B)<=eps*B/2 and price<=500
    print('thresholded squares: q %.6g mean %.6g max second/(h^2 B) %.6g'%(B,mean,price))

def colors():
    # Two spins per row, fields from the other spin, arbitrary endpoint tilt.
    # First remove A_0 in radius 1. Then remove B_{-1:1} in radius 2.
    from itertools import product
    J, coupling = .02,.74
    states = np.array(list(product((-1,1),repeat=10))).reshape(-1,5,2)
    A,B = states.transpose(2,0,1)
    E = J*(A[:,:-1]*A[:,1:]+B[:,:-1]*B[:,1:]).sum(axis=1)
    E += coupling*(A*B).sum(axis=1) + 1.4*A[:,0]*A[:,-1]-.8*B[:,0]
    prob = np.exp(E)
    prob /= prob.sum()
    F = (A[:,2]+B[:,2])/2
    def norm(f):
        return np.sqrt(prob@(f*f))
    def cond(f,cols):
        keys = np.ravel_multi_index(tuple(((cols+1)//2).T),[2]*cols.shape[1])
        return (np.bincount(keys,weights=prob*f)/np.bincount(keys,weights=prob))[keys]
    def erase(f,selected):
        mask = np.ones((5,2),dtype=bool)
        mask[selected] = False
        exterior = states[:,mask]
        inner = states[:,~mask]
        vals = np.stack([cond((inner==word).all(axis=1),exterior)
                         for word in np.unique(inner,axis=0)])
        # Conditional integral with the actual endpoints; compare it to
        # the minimum over endpoints at fixed entire complementary line.
        actual = cond(f,exterior)
        comp = B[:,1:4] if selected[1]==0 else A
        minima = np.zeros_like(vals)
        for row in np.unique(comp,axis=0):
            same = (comp==row).all(axis=1)
            minima[:,same]=vals[:,same].min(axis=1,keepdims=True)
        assert np.min(minima/vals) >= exp(-8*J)-1.e-12
        ix = ((inner+1)//2)@(2**np.arange(inner.shape[1]-1,-1,-1))
        g=cond(f*minima[ix,np.arange(len(f))]/vals[ix,np.arange(len(f))],exterior)
        assert norm(g)<=norm(f)+1.e-12
        assert norm(actual-g)<=(1-exp(-8*J))*norm(f)+1.e-12
        return g
    g1 = erase(F,(slice(2,3),0))
    g2 = erase(g1,(slice(1,4),1))
    known = np.column_stack([A[:,0],A[:,-1],B[:,0],B[:,-1]])
    retained = norm(cond(F,known))/norm(F)
    upper = norm(g2)/norm(F)+2*(1-exp(-8*J))
    assert retained<=upper<1.
    assert norm(g2-cond(g2,B))>.05  # A has reappeared
    print('two colors: endpoint %.6g upper %.6g, A reappears'%(retained,upper))

if __name__ == "__main__":
    for Q,name in [(np.array([[5.,2.,1.],[2.,4.,2.],[1.,2.,5.]]),'nonuniform'),
                   (bit(exp(-1.)),'unit bit'),
                   (np.kron(bit(exp(-1.)),bit(exp(-.001))),'hidden slow')]:
        ans=paired(Q,9,2,6)
        report(name,ans)
        if name=='hidden slow': assert ans[2]<.5
        if name=='unit bit': assert ans[2]>.75
    # Rare reset control. All states have positive mass. The transition is
    # conjugated by sqrt(pi), unlike a plain matrix on counting measure.
    pi = np.array([1-1.e-8,1.e-8])
    rare = exp(-6)*np.eye(2)+(1-exp(-6))*np.sqrt(np.outer(pi,pi))
    ans=paired(np.kron(bit(exp(-1.)),rare),9,2,6)
    report('rare fast',ans)
    assert ans[2]>.75
    check=[]
    for n in [8,10,12]:
        ans=paired(loop(n,6.),6,1,4)
        report('SU2 square '+str(n),ans)
        check.append(ans)
    assert abs(check[-1][0]/check[-2][0]-1)<.001
    assert check[-1][2]>.5
    colors()
    multilevel()
    print('independent copies at 0.5 oscillator time: middle values')
    for r in (1,3,20):
        p=tanh(.25)**r
        print(r, '%.10f'%((1-p)/(1+p)))
    compare((1-tanh(.25))/(1+tanh(.25)),exp(-.5))
    # Static countercontrol violates strict positivity. The row drops vanish
    # while two distinct endpoint choices are still perfectly detectable.
    # For static trajectories only the coincident assignments contribute.
    labels=[]
    for x in range(2):
        for y in range(2):
            for s in (1,-1):
                for t in (1,-1):
                    if x==y or s==t:
                        labels.append([s*(x!=y)]*3)
    gram=np.array(labels).T@np.array(labels)/len(labels)
    compare(gram[0,0],1/3)
    assert np.linalg.matrix_rank(gram)==1
    print('static bit: p=1/2, v=1/3, Gram singular')
