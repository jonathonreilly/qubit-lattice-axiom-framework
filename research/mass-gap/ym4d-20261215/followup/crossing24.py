"""AC24 finite diagnostics only; not proof verification or Wilson data."""
import math
import numpy as np


def marked_controls():
    w=np.array([.1,.2,.3,.4]); psi=np.sqrt(w)
    lam=.997
    R=lam*np.eye(4)+(1-lam)*np.outer(psi,psi)
    P=R*psi[None,:]/psi[:,None]
    J=w[:,None]*P
    f=np.array([1+2j, 3-1j, .5, -.2-1j])
    f-=np.sum(w*f)
    f/=np.sqrt(np.sum(w*abs(f)**2))
    e=np.vdot(f,w*(f-P@f)).real
    assert math.isclose(e,1-lam)
    H=np.array([[0.,1.,.3,.9],[1.,.1,.5,.4],[.3,.5,0.,.8],[.9,.4,.8,.2]])
    b=5.; Z=b*H
    for s in np.unique(H):
        C=H>=s
        lhs=np.sum(J*abs(f[:,None])**2*C)
        cross=np.vdot(f,w*((P*C)@f)).real
        diff=.5*np.sum(J*C*abs(f[:,None]-f[None,:])**2)
        assert math.isclose(lhs,cross+diff,rel_tol=1e-12,abs_tol=1e-12)
        p=np.linalg.norm(R*C,2)
        assert lhs<=p+e+1e-12
        # Positive even trace roots also for an indefinite marked kernel.
        assert np.trace(np.linalg.matrix_power(R*C, 16))>=p**16*(1-1e-12)
    q=3
    M=(P*Z**q).sum(1)
    act0=float((w*abs(f)**2)@M)
    for j in (0,1,4,100):
        actj=float(((w*abs(f)**2)@np.linalg.matrix_power(P,j))@M)
        d2=2*np.vdot(f,w*(f-np.linalg.matrix_power(P,j)@f)).real
        assert d2<=2*j*e+1e-12
        assert math.sqrt(actj)<=math.sqrt(act0)+(2*b)**(q/2)*math.sqrt(max(0,d2))+1e-12

    # Energy-addend falsifier in independent stationary resampling.
    p=1e-8
    w=np.array([p,1-p]); psi=np.sqrt(w)
    R=np.outer(psi,psi); P=np.broadcast_to(w,(2,2))
    C=np.array([[True,True],[True,False]])
    f=np.array([1/math.sqrt(p),0.])
    assert np.linalg.norm(R*C,2)<2*math.sqrt(p)
    assert math.isclose(np.sum((w*abs(f)**2)[:,None]*P*C),1)
    assert math.isclose(np.vdot(f,w*(f-P@f)),1-p)
    print("AC24 symmetric crossing norm, exact energy identity/time offsets and energy-term negative control: pass")


def moments_control():
    # Exact integer moments of a shifted rate-1/2 exponential.
    K=3.; z0=2*math.log(K)
    for q in range(1,9):
        exact=sum(math.comb(q,j)*z0**(q-j)*2**j*math.factorial(j) for j in range(q+1))
        upper=(z0+2*math.factorial(q)**(1/q))**q
        assert exact<=upper*(1+1e-13)
        for m in (1,4,27,1000):
            exact_m=sum(math.comb(q,j)*z0**(q-j)*(2/m)**j*math.factorial(j) for j in range(q+1))
            assert exact_m<=upper*(1+1e-13)
    print("AC24 shifted-exponential moment estimate uniform in arbitrary marked-set size: pass")


def gaussian_control():
    # For f=(Z²-1)/sqrt(2), E f^4=15, with standard Gaussian Z.
    assert (105-4*15+6*3-4+1)/4==15
    for n in (8,16,32):
        m=n**-2
        h=4*np.sin(np.pi*np.arange(n)/n)**2
        a=m*m+h[:,None,None]+h[None,:,None]+h[None,None,:]
        E=2*np.arcsinh(np.sqrt(a)/2)
        v=np.mean(2/(1+np.exp(E)))
        assert 0<v<=1
        E0=E[0,0,0]
        assert 2*n*E0<=2/n*(1+1e-12)
        f_e=-math.expm1(-2*E0)
        assert f_e<=2/n**2
    print("AC24 actual Gaussian stationary mixed increments bounded despite even physical excitation tending to zero: pass")


if __name__=="__main__":
    marked_controls()
    moments_control()
    gaussian_control()
